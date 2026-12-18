import os
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
def load(p):
    with open(os.path.join(ROOT,p), encoding="utf-8") as f: return f.read()
def save(p,s):
    with open(os.path.join(ROOT,p),"w",encoding="utf-8") as f: f.write(s)
def rep(s, old, new, expect, label):
    n=s.count(old); assert n==expect, f"{label}: expected {expect}, found {n}"
    return s.replace(old,new)
IMG='<img src="/images/jsm-mark-primary-on-dark-512.png" alt="JSM Global" width="40" height="40" style="width:40px;height:40px;flex:none;display:block" />'
REMAIN={"dentready.html":(1,1),"digital-products.html":(2,2),"ndis-budget-tracker.html":(2,2),"review-replies-waitlist.html":(2,2)}
for rel,(nm,ns) in REMAIN.items():
    s=load(rel)
    s=rep(s,'<span class="brand-mark">JSM</span>',IMG,nm,f"{rel} mark")
    old_sub = '<span class="brand-sub">AUSTRALIAN APP STUDIO</span>' if rel=="dentready.html" else '<span class="brand-sub">APP STUDIO · AUSTRALIA</span>'
    s=rep(s,old_sub,'<span class="brand-sub">APPS. CLOUD. SECURITY.</span>',ns,f"{rel} sub")
    save(rel,s); print(rel,"done")
# verify earlier pages
for rel in ["index.html","bundles.html","contact.html","cyber-security.html"]:
    s=load(rel); assert s.count("jsm-mark-primary-on-dark-512.png")==2, rel; assert s.count("APPS. CLOUD. SECURITY.")==2, rel
    print(rel,"verified already done")
