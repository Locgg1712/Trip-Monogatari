"""Resolve advertised tools only. No credentials, network, writes, or runtime assumptions."""
from collections import defaultdict
import re
from check_mcp_tools import inventory

KNOWN = {t for group in inventory().values() for t in group}


def slug(s):
    return re.sub("[^a-z0-9]", "", s.lower())


def listed(data):
    if isinstance(data, dict):
        data = data.get("result", data)
    if isinstance(data, dict):
        if data.get("nextCursor"):
            raise ValueError("Merge all tools/list pages before routing")
        data = data.get("tools")
    if not isinstance(data, list):
        raise ValueError("Expected tools/list or an array of names, not a client config")
    for item in data:
        if isinstance(item,str):
            item = {"name":item}
        if not isinstance(item,dict) or not isinstance(item.get("name"),str) or not item["name"]:
            raise ValueError("Tool name missing")
        name = item["name"]
        parts = re.split(r"__|[./:]",name)
        server = item.get("server") or ".".join(parts[int(parts[0]=="mcp"):-1]) or "unqualified"
        if not isinstance(server,str):
            raise ValueError("Expected a server alias")
        props = (item.get("inputSchema") or {}).get("properties",{})
        if not isinstance(props,dict):
            raise ValueError("Invalid tool schema")
        yield dict(server=server,name=name), parts[-1], props


def image_route(entries, needed, override, known):
    if not needed:
        return dict(status="skip", candidates=[])
    preferred, authorized, other = [], [], []
    for binding, leaf, props in entries:
        stem = slug(leaf)
        if override and override in (binding["name"],binding["server"]+"::"+binding["name"]):
            authorized.append(binding)
        image = any(v in stem for v in ("generateimage","imagegen","createimage","texttoimage",
                                         "editimage","imageedit","generatepicture","imagine"))
        family = slug(binding["server"])
        if not image and stem not in ("nanobanana3","nanobanana3generate","nanobanana3edit") and not (
                stem in ("generate","edit","create") and family=="nanobanana3"):
            continue
        fields = {k:v for k,v in props.items() if k in ("model","model_id","modelId") and isinstance(v,dict)}
        exact = [(k,v) for k,d in fields.items() for v in d.get("enum",[])
                 if isinstance(v,str) and slug(v)=="nanobanana3"]
        if exact:
            k,v = exact[0]
            preferred.append(dict(binding,model_arg={k:v}))
        elif family=="nanobanana3" or stem in ("nanobanana3","nanobanana3generate","nanobanana3edit",
                                               "nanobanana3generateimage","generatenanobanana3image",
                                               "generateimagenanobanana3"):
            preferred.append(binding)
        else:
            other.append(binding)
    choices = authorized if override else preferred
    state = ("verify_schema_and_model" if len(choices)==1 else "select_exact_tool" if choices
             else "override_unavailable" if override else "prepare_prompt_and_uv" if known else "inspect_host")
    return dict(status=state, preferred="Nano Banana 3", candidates=choices, alternatives_not_selected=other,
                explicit=bool(override), selected=choices[0] if len(choices)==1 else None)


def resolve(tools, operations, need_image, server=None, image_tool=None):
    rows = list(listed(tools)) if tools is not None else []
    servers = defaultdict(lambda:defaultdict(list))
    for binding, leaf, props in rows:
        if leaf in KNOWN:
            servers[binding["server"]][leaf].append((binding,props))
    fallback = {"other_headless":set(),"blockbench_gui_or_unknown":set(),"studio":set()}
    for binding, leaf, props in rows:
        if leaf in KNOWN:
            continue
        alias = binding["server"]
        if leaf.startswith("studio_"):
            fallback["studio"].add(alias)
        elif "headless" in slug(alias) and ("blockbench" in slug(alias) or "bbmodel" in slug(alias)):
            fallback["other_headless"].add(alias)
        elif "blockbench" in slug(alias):
            fallback["blockbench_gui_or_unknown"].add(alias)
    options, duplicate = {}, []
    for alias, bindings in servers.items():
        options[alias] = {}
        for op, items in bindings.items():
            if len(items)!=1:
                duplicate.append(dict(server=alias,operation=op))
                continue
            binding, props = items[0]
            if op=="bbmodel_edit":
                binding = dict(binding,revision_field="advertised" if "expected_revision" in props
                               else "inspect_schema_or_branch")
            options[alias][op] = binding

    def rank(alias):
        ops = options[alias]
        normalized = slug(alias)
        preferred = 3 if normalized in ("bbmodel","bbmodelheadless") else 2 if (
            "headless" in normalized or normalized.startswith("bbmodel")) else 1
        # A complete read/edit pair beats a partial writer. Never join writers across aliases.
        pair = int("bbmodel_info" in ops and "bbmodel_edit" in ops) if "bbmodel_edit" in operations else 0
        return pair, int("bbmodel_info" in ops), preferred, len(set(operations)&ops.keys()), int(
            ops.get("bbmodel_edit",{}).get("revision_field")=="advertised")

    eligible = [a for a in options if set(operations)&options[a].keys() and (not server or a==server)]
    best = [k for k in eligible if rank(k)==max(map(rank,eligible))]
    selected = best[0] if len(best)==1 else None
    state = ("skip" if not operations else "inspect_host" if tools is None else "verify_schema" if selected
             else "select_server" if best else "server_unavailable" if server else "check_other_headless_then_gui_then_local")
    mapped = {op:options[selected][op] for op in operations if selected and op in options[selected]}
    # Never plan edits without a coherent read path.
    if "bbmodel_info" not in mapped:
        for op in ("bbmodel_edit","bbmodel_add_texture","bbmodel_create","bbmodel_import_java_block"):
            mapped.pop(op,None)
    return dict(live_calls_tested=False, inventory="unverified_snapshot" if tools is not None else "unknown",
                status=state, server=selected, tied_servers=sorted(best) if len(best)>1 else [],
                operations=mapped, unresolved=[op for op in operations if op not in mapped],
                duplicates=duplicate, fallback_aliases={k: sorted(v) for k,v in fallback.items()},
                images=image_route(rows, need_image, image_tool, tools is not None))
