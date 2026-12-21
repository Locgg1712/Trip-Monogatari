"""Apply the small notification font only to the generated V4 pack."""

import re

# Match a literal text root (also the first component in a list). Avoid
# reserializing SNBT, macro placeholders or nested hover/click components.
NOTICE = re.compile(
    r'(?:^|run )\$?(?:tellraw @[asprn](?:\[[^\n]*?\])?|'
    r'title @[asprn](?:\[[^\n]*?\])? (?:title|subtitle|actionbar)) '
    r'\[?\{(?="text"\s*:)', re.MULTILINE
)


def compact_notices(functions):
    for path in functions.rglob("*.mcfunction"):
        source = path.read_text(encoding="utf-8")
        if "tellraw " not in source and "title " not in source:
            continue
        lines = source.splitlines(keepends=True)
        for i, line in enumerate(lines):
            # Preserve custom icons, permanent HUD values and their alignment.
            if '"font"' in line or path.name == "render_actionbar.mcfunction":
                continue
            lines[i] = NOTICE.sub(r'\g<0>"font":"trip_monogatari:notice",', line, count=1)
        result = "".join(lines)
        if result != source:
            path.write_text(result, encoding="utf-8")
