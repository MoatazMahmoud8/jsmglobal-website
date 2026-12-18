import json, subprocess, base64, os
HELPER=os.path.expanduser("~/workspace/custom-connectors/custom.github/bin/github_api.py")
OUT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
def api(path):
    r=subprocess.run(["python3",HELPER,"GET",path],capture_output=True,text=True)
    return json.loads(r.stdout)
tree=api("/repos/MoatazMahmoud8/jsmglobal-website/git/trees/main?recursive=1")["body"]["tree"]
paths=[t["path"] for t in tree if t["type"]=="blob" and (t["path"].endswith(".html") or t["path"] in ("sitemap.xml","robots.txt","CNAME"))]
print("fetching",len(paths), flush=True)
for p in paths:
    d=api(f"/repos/MoatazMahmoud8/jsmglobal-website/contents/{p}?ref=main")["body"]
    data=base64.b64decode(d["content"])
    dest=os.path.join(OUT,p); os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,"wb").write(data)
    print(p, len(data), d["sha"][:8], flush=True)
