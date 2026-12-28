#!/usr/bin/env bash
set -euo pipefail

# Strip non-interactive early-return guard so BASH_ENV shells load exported tool paths.
sed -i '/case \$- in/,/esac/d' "$HOME/.bashrc" 2>/dev/null || true

# Install required OS packages only when missing.
missing_pkgs=()
[ -x /usr/lib/jvm/java-25-openjdk-amd64/bin/javac ] || missing_pkgs+=(openjdk-25-jdk)
[ -x /usr/lib/jvm/java-17-openjdk-amd64/bin/javac ] || missing_pkgs+=(openjdk-17-jdk)
command -v ffmpeg >/dev/null 2>&1 || missing_pkgs+=(ffmpeg)
command -v unzip >/dev/null 2>&1 || missing_pkgs+=(unzip)
command -v scrot >/dev/null 2>&1 || missing_pkgs+=(scrot)
command -v openbox >/dev/null 2>&1 || missing_pkgs+=(openbox)
command -v wmctrl >/dev/null 2>&1 || missing_pkgs+=(wmctrl)
command -v glxinfo >/dev/null 2>&1 || missing_pkgs+=(mesa-utils)

if [ "${#missing_pkgs[@]}" -gt 0 ]; then
  sudo apt-get update
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y "${missing_pkgs[@]}"
fi

# Install Blockbench 5.2.4 Linux desktop (.deb) with SHA-512 verification when missing.
if ! command -v blockbench >/dev/null 2>&1; then
  tmp_deb="$(mktemp /tmp/Blockbench_5.2.4-XXXXXX.deb)"
  trap 'rm -f "$tmp_deb"' EXIT
  curl -fsSL "https://github.com/JannisX11/blockbench/releases/download/v5.2.4/Blockbench_5.2.4.deb" -o "$tmp_deb"
  python3 - "$tmp_deb" <<'PY'
import base64, hashlib, sys
expected = "TA5c97DKdd9xAvVcSzPD1QC5mmI/MdrUIhuFgdrTVlt1eR3CBEEp4HsEo0aLhU3W4sxjWYHBb6elvuD4g03jcg=="
actual = base64.b64encode(hashlib.sha512(open(sys.argv[1], "rb").read()).digest()).decode()
assert actual == expected, f"SHA-512 mismatch: {actual}"
PY
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y "$tmp_deb"
  rm -f "$tmp_deb"
  trap - EXIT
fi

# Ensure ~/.Xauthority exists so python-xlib / PyAutoGUI work against headless Xvfb (-ac).
[ -f "$HOME/.Xauthority" ] || touch "$HOME/.Xauthority"

# Install Gradle 9.9.3 with SHA-256 verification.
GRADLE_VERSION="9.9.3"
GRADLE_SHA256="4f2135b741f272acc88c168a52202a0a63fceee0cd61ee753da79694cd2b1e4b"
GRADLE_INSTALL_DIR="$HOME/.local/gradle/gradle-${GRADLE_VERSION}"

mkdir -p "$HOME/.local/gradle" "$HOME/.local/bin"
if [ ! -x "${GRADLE_INSTALL_DIR}/bin/gradle" ]; then
  tmp_zip="$(mktemp /tmp/gradle-${GRADLE_VERSION}-XXXXXX.zip)"
  trap 'rm -f "$tmp_zip"' EXIT
  curl -fsSL "https://services.gradle.org/distributions/gradle-${GRADLE_VERSION}-bin.zip" -o "$tmp_zip"
  echo "${GRADLE_SHA256}  ${tmp_zip}" | sha256sum -c -
  unzip -q -o "$tmp_zip" -d "$HOME/.local/gradle"
  rm -f "$tmp_zip"
  trap - EXIT
fi

# Persist JAVA_HOME (JDK 25 default), JAVA_17_HOME, GRADLE_HOME, and prepended PATH
# (ahead of system Gradle 8.8 / JDK 21) including ~/.local/bin.
export JAVA_HOME="/usr/lib/jvm/java-25-openjdk-amd64"
export JAVA_17_HOME="/usr/lib/jvm/java-17-openjdk-amd64"
export GRADLE_HOME="$GRADLE_INSTALL_DIR"
export PATH="$GRADLE_HOME/bin:$JAVA_HOME/bin:$HOME/.local/bin:$PATH"

for line in \
  'export JAVA_HOME="/usr/lib/jvm/java-25-openjdk-amd64"' \
  'export JAVA_17_HOME="/usr/lib/jvm/java-17-openjdk-amd64"' \
  'export GRADLE_HOME="$HOME/.local/gradle/gradle-9.9.3"' \
  'export PATH="$HOME/.local/bin:$PATH"' \
  'export PATH="$GRADLE_HOME/bin:$JAVA_HOME/bin:$PATH"'
do
  grep -qxF "$line" "$HOME/.bashrc" 2>/dev/null || printf '%s\n' "$line" >> "$HOME/.bashrc"
done

# Use Google's Maven Central mirror to avoid HTTP 429 rate limits on shared cloud IPs;
# PaperMC artifacts fall through cleanly to repo.papermc.io.
mkdir -p "$HOME/.gradle/init.d"
cat <<'EOF' > "$HOME/.gradle/init.d/maven-central-mirror.gradle"
gradle.beforeProject { proj ->
    proj.repositories.configureEach { repo ->
        if (repo instanceof org.gradle.api.artifacts.repositories.MavenArtifactRepository) {
            def urlStr = repo.url?.toString()
            if (urlStr != null && (urlStr.startsWith("https://repo.maven.apache.org/maven2") || urlStr.startsWith("https://repo1.maven.org/maven2"))) {
                repo.setUrl("https://maven-central.storage-download.googleapis.com/maven2/")
            }
        }
    }
    proj.buildscript.repositories.configureEach { repo ->
        if (repo instanceof org.gradle.api.artifacts.repositories.MavenArtifactRepository) {
            def urlStr = repo.url?.toString()
            if (urlStr != null && (urlStr.startsWith("https://repo.maven.apache.org/maven2") || urlStr.startsWith("https://repo1.maven.org/maven2"))) {
                repo.setUrl("https://maven-central.storage-download.googleapis.com/maven2/")
            }
        }
    }
}
EOF

# Install Python libraries (graphics, SFTP, HTTP, YAML, Graphify CLI, GUI automation).
EXTRA_PY_PKGS=(PyYAML scipy matplotlib opencv-python-headless paramiko requests graphifyy pyautogui mss)
if [ -f boss_studio/requirements.txt ]; then
  python3 -m pip install --no-input -q -r boss_studio/requirements.txt "${EXTRA_PY_PKGS[@]}"
else
  python3 -m pip install --no-input -q Pillow numpy "${EXTRA_PY_PKGS[@]}"
fi
# Install local art-modeling skill MCP dependency when present (or fallback spec).
if [ -f .agents/skills/minecraft-rpg-3d-modeling/requirements-mcp.txt ]; then
  python3 -m pip install --no-input -q -r .agents/skills/minecraft-rpg-3d-modeling/requirements-mcp.txt
else
  python3 -m pip install --no-input -q 'mcp>=1.29,<2'
fi
command -v uv >/dev/null 2>&1 || python3 -m pip install --no-input -q uv

# Install Superpowers (obra/superpowers) as an Antigravity plugin and symlink its skills.
SUPERPOWERS_DIR="$HOME/.gemini/config/plugins/superpowers"
mkdir -p "$HOME/.gemini/config/plugins" "$HOME/.agents/skills"
if [ ! -d "$SUPERPOWERS_DIR/.git" ]; then
  git clone --depth 1 https://github.com/obra/superpowers.git "$SUPERPOWERS_DIR"
fi
for skill_dir in "$SUPERPOWERS_DIR"/skills/*; do
  [ -f "$skill_dir/SKILL.md" ] || continue
  ln -sfn "$skill_dir" "$HOME/.agents/skills/$(basename "$skill_dir")"
done

# Install headless bbmodel stdio MCP (jasonjgardner/blockbench-mcp-plugin) and register it.
BBMCP_DIR="$HOME/.local/blockbench-mcp-plugin"
mkdir -p "$HOME/.local" "$HOME/.local/bin"
if [ ! -d "$BBMCP_DIR/.git" ]; then
  git clone --depth 1 https://github.com/jasonjgardner/blockbench-mcp-plugin.git "$BBMCP_DIR"
fi
bun install --cwd "$BBMCP_DIR"

cat <<'EOF' > "$HOME/.local/bin/bbmodel-mcp"
#!/usr/bin/env bash
set -euo pipefail
exec node "$HOME/.local/blockbench-mcp-plugin/bin/blockbench-mcp-headless.mjs" "$@"
EOF
chmod +x "$HOME/.local/bin/bbmodel-mcp"

MODELS_ROOT="$(pwd)/models"
python3 - "$MODELS_ROOT" <<'PY'
import json, pathlib, sys
cfg_path = pathlib.Path.home() / ".gemini" / "config" / "mcp_config.json"
cfg_path.parent.mkdir(parents=True, exist_ok=True)
data = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {}
servers = data.setdefault("mcpServers", {})
servers["bbmodel"] = {
    "command": str(pathlib.Path.home() / ".local" / "bin" / "bbmodel-mcp"),
    "args": ["--root", sys.argv[1]],
}
cfg_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY

# Install Wiki Node dependencies.
if [ -f wiki/package-lock.json ]; then
  npm --prefix wiki ci --no-audit --no-fund
fi

# Pre-warm Gradle caches for both plugins.
gradle -p plugin-source/TripMonogatariCore testClasses --no-daemon
gradle -p plugin-source/TripMonogatariTestSuite testClasses --no-daemon
