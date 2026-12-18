import json, base64, os, urllib.request, urllib.error, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_response_body

API = "https://api.github.com"
REPO = "/repos/MoatazMahmoud8/jsmglobal-website"
ROOT = os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/header-cta-fix-2026-12-16/work")
FILES = ["index.html", "contact.html", "cyber-security.html", "bundles.html",
         "digital-products.html", "ndis-budget-tracker.html"]

def api(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    class NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            raise RuntimeError("redirect refused")
    opener = urllib.request.build_opener(NoRedir())
    try:
        with opener.open(req, timeout=120) as r:
            status = r.status; raw = read_response_body(r)
    except urllib.error.HTTPError as e:
        status = e.code; raw = e.read()
    body = json.loads(raw.decode("utf-8"))
    if status not in (200, 201):
        raise SystemExit(f"FAIL {method} {path}: {status} {str(body)[:300]}")
    return body

base = api("GET", f"{REPO}/branches/main")["commit"]["sha"]
print("base:", base, flush=True)
entries = []
for rel in FILES:
    data = open(os.path.join(ROOT, rel), "rb").read()
    blob = api("POST", f"{REPO}/git/blobs", {"content": base64.b64encode(data).decode(), "encoding": "base64"})
    entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("blob", rel, blob["sha"][:8], len(data), flush=True)
tree = api("POST", f"{REPO}/git/trees", {"base_tree": base, "tree": entries})
print("tree:", tree["sha"], flush=True)
msg = ("Header CTA: replace global 'Get ACE' with 'Get a Quote' -> contact page\n\n"
       "The sticky header is JSM Global umbrella chrome (apps + cloud + security), so its CTA "
       "now points to the contact/quotation route (contact.html) on all branded pages that "
       "carried 'Get ACE': index, contact, cyber-security, bundles, digital-products, "
       "ndis-budget-tracker. ACE-specific CTAs inside ACE content (homepage CTA band, ACE "
       "cards, /ace/ smart page) are unchanged. DentReady header keeps its own waitlist CTA; "
       "review-replies header has no CTA. Mobile overflow re-scan at 360/390/412/430: clean.")
commit = api("POST", f"{REPO}/git/commits", {"message": msg, "tree": tree["sha"], "parents": [base]})
print("commit:", commit["sha"], flush=True)
ref = api("PATCH", f"{REPO}/git/refs/heads/main", {"sha": commit["sha"]})
print("main now:", ref["object"]["sha"], flush=True)
