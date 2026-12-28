"""Compare an exported MCP tools/list to the bbmodel inventory. Does not contact a server."""
import argparse
import json
from pathlib import Path
import sys


def inventory():
    path=Path(__file__).resolve().parents[1]/"references/bbmodel-tools.json"
    return json.loads(path.read_text(encoding="utf-8"))["stages"]


def match(payload):
    stages=inventory()
    names=[name for stage in stages.values() for name in stage]
    if isinstance(payload,dict):
        payload=payload.get("result",payload)
    if isinstance(payload,dict):
        payload=payload.get("tools")
    if not isinstance(payload,list):
        raise ValueError("Supply a tools/list response or an array of tool names")
    found={}
    for tool in payload:
        item=tool if isinstance(tool,dict) else {"name":tool}
        name=item.get("name")
        if not isinstance(name,str):
            raise ValueError("Tool name missing")
        for wanted in names:
            if name==wanted or name.endswith("__"+wanted) or name.endswith("."+wanted):
                found.setdefault(wanted,[]).append(item)
    edit=found.get("bbmodel_edit",[])
    rev="unknown"
    if len(edit)==1 and "inputSchema" in edit[0]:
        props=edit[0]["inputSchema"].get("properties",{})
        rev="advertised" if "expected_revision" in props else "check_schema_before_edit"
    return {"source":"provided list only","matched":len(found),"expected":len(names),
            "bindings":{k:[v["name"] for v in options] for k,options in found.items()},
            "ambiguous":[k for k,v in found.items() if len(v)>1],
            "missing_by_stage":{k:[x for x in v if x not in found] for k,v in stages.items() if set(v)-found.keys()},
            "expected_revision":rev,"live_calls_tested":False}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("listing",type=Path,help="JSON tools/list or a list of names, not a client config")
    try:
        listing=json.loads(parser.parse_args().listing.read_text(encoding="utf-8-sig"))
        print(json.dumps(match(listing),indent=2,ensure_ascii=False))
    except (OSError,ValueError) as e:
        sys.exit(f"ERROR: {e}")
