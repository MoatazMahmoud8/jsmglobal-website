import json, subprocess, base64, os, difflib
HELPER=os.path.expanduser("~/workspace/custom-connectors/custom.github/bin/github_api.py")
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
def api(path):
    r=subprocess.run(["python3",HELPER,"GET",path],capture_output=True,text=True)
    return json.loads(r.stdout)
tree=api("/repos/MoatazMahmoud8/jsmglobal-website/git/trees/main?recursive=1")["body"]["tree"]
sha={t["path"]:t["sha"] for t in tree if t["type"]=="blob"}
import glob
for p in sorted(glob.glob(os.path.join(ROOT,"**","*.html"),recursive=True)):
    rel=os.path.relpath(p,ROOT)
    orig=base64.b64decode(api(f"/repos/MoatazMahmoud8/jsmglobal-website/git/blobs/{sha[rel]}")["body"]["content"]).decode("utf-8")
    new=open(p,encoding="utf-8").read()
    if orig==new: print(rel,"UNCHANGED"); continue
    d=list(difflib.unified_diff(orig.splitlines(), new.splitlines(), lineterm=""))
    adds=sum(1 for l in d if l.startswith("+") and not l.startswith("+++"))
    dels=sum(1 for l in d if l.startswith("-") and not l.startswith("---"))
    print(f"{rel}: +{adds} -{dels}")
