import json, base64, os, glob, urllib.request, urllib.error, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_response_body
API="https://api.github.com"; REPO="/repos/MoatazMahmoud8/jsmglobal-website"
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
ASSETS=os.path.expanduser("~/workspace/jsm-website/tmpwork/assets")
def api(method, path, payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request(API+path, data=data, method=method)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    class NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a): raise RuntimeError("redirect refused")
    opener=urllib.request.build_opener(NoRedir())
    try:
        with opener.open(req, timeout=120) as r: status=r.status; raw=read_response_body(r)
    except urllib.error.HTTPError as e: status=e.code; raw=e.read()
    body=json.loads(raw.decode("utf-8"))
    if status not in (200,201): raise SystemExit(f"FAIL {method} {path}: {status} {str(body)[:300]}")
    return body
base=api("GET", f"{REPO}/branches/main")["commit"]["sha"]; print("base:", base, flush=True)
entries=[]
files=[]
for p in sorted(glob.glob(os.path.join(ROOT,"**","*.html"),recursive=True)):
    files.append((os.path.relpath(p,ROOT), p))
for p in sorted(glob.glob(os.path.join(ASSETS,"**","*"),recursive=True)):
    if not os.path.isdir(p): files.append((os.path.relpath(p,ASSETS), p))
for rel,p in files:
    data=open(p,"rb").read()
    blob=api("POST", f"{REPO}/git/blobs", {"content": base64.b64encode(data).decode(), "encoding":"base64"})
    entries.append({"path":rel,"mode":"100644","type":"blob","sha":blob["sha"]})
    print("blob", rel, blob["sha"][:8], len(data), flush=True)
tree=api("POST", f"{REPO}/git/trees", {"base_tree": base, "tree": entries}); print("tree:", tree["sha"], flush=True)
msg=("Add JSM Global logo (Concept A) + favicon sitewide, real app icons, live product statuses\n\n"
"- Header/footer brand mark replaced with the approved Concept A logo mark on all branded pages; slogan 'Apps. Cloud. Security.' in the brand lockup\n"
"- Favicon set added to every page\n"
"- Homepage: real app icons for ACE, PharmaPass, AMG, Forklift (replacing CSS letter tiles)\n"
"- Homepage facts: PharmaPass and AMG now Live now, Forklift live on Google Play (A$19.99, iOS in review), ACE question count 496 -> 546 (also on /ace and digital-products)")
commit=api("POST", f"{REPO}/git/commits", {"message": msg, "tree": tree["sha"], "parents":[base]})
print("commit:", commit["sha"], flush=True)
ref=api("PATCH", f"{REPO}/git/refs/heads/main", {"sha": commit["sha"]})
print("main now:", ref["object"]["sha"], flush=True)
