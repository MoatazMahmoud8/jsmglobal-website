import json, subprocess, base64, os, glob
HELPER=os.path.expanduser("~/workspace/custom-connectors/custom.github/bin/github_api.py")
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
ASSETS=os.path.expanduser("~/workspace/jsm-website/tmpwork/assets")
REPO="/repos/MoatazMahmoud8/jsmglobal-website"
def api(method, path, payload=None):
    args=["python3",HELPER,method,path]
    if payload is not None:
        args += ["--json", json.dumps(payload)]
    r=subprocess.run(args,capture_output=True,text=True)
    d=json.loads(r.stdout)
    if d["status"] not in (200,201):
        raise SystemExit(f"FAIL {method} {path}: {d['status']} {str(d['body'])[:300]}")
    return d["body"]
base=api("GET", f"{REPO}/branches/main")["commit"]["sha"]
print("base main:", base)
entries=[]
for p in sorted(glob.glob(os.path.join(ROOT,"**","*.html"),recursive=True)):
    rel=os.path.relpath(p,ROOT)
    data=open(p,"rb").read()
    blob=api("POST", f"{REPO}/git/blobs", {"content": base64.b64encode(data).decode(), "encoding":"base64"})
    entries.append({"path": rel, "mode":"100644", "type":"blob", "sha": blob["sha"]})
    print("blob", rel, blob["sha"][:8])
for p in sorted(glob.glob(os.path.join(ASSETS,"**","*"),recursive=True)):
    if os.path.isdir(p): continue
    rel=os.path.relpath(p,ASSETS)
    data=open(p,"rb").read()
    blob=api("POST", f"{REPO}/git/blobs", {"content": base64.b64encode(data).decode(), "encoding":"base64"})
    entries.append({"path": rel, "mode":"100644", "type":"blob", "sha": blob["sha"]})
    print("blob", rel, blob["sha"][:8], len(data))
tree=api("POST", f"{REPO}/git/trees", {"base_tree": base, "tree": entries})
print("tree:", tree["sha"])
commit=api("POST", f"{REPO}/git/commits", {"message":"Add JSM Global logo (Concept A) + favicon sitewide, real app icons, live product statuses\n\n- Header/footer brand mark replaced with the approved Concept A logo mark on all branded pages; slogan 'Apps. Cloud. Security.' in the brand lockup\n- Favicon set added to every page\n- Homepage: real app icons for ACE, PharmaPass, AMG, Forklift (replacing CSS letter tiles)\n- Homepage facts: PharmaPass and AMG now Live now, Forklift live on Google Play (A$19.99, iOS in review), ACE question count 496 -> 546 (also on /ace and digital-products)", "tree": tree["sha"], "parents":[base]})
print("commit:", commit["sha"])
ref=api("PATCH", f"{REPO}/git/refs/heads/main", {"sha": commit["sha"]})
print("main now:", ref["object"]["sha"])
