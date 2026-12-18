import os
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
def load(p):
    with open(os.path.join(ROOT,p), encoding="utf-8") as f: return f.read()
def save(p,s):
    with open(os.path.join(ROOT,p),"w",encoding="utf-8") as f: f.write(s)
def rep(s, old, new, expect, label):
    n=s.count(old); assert n==expect, f"{label}: expected {expect}, found {n}"
    return s.replace(old,new)
s=load("index.html")
def icon(name, alt):
    return f'<img src="/images/apps/{name}" alt="{alt}" width="62" height="62" style="width:62px;height:62px;border-radius:16px;flex:none;display:block;object-fit:cover" />'
s=rep(s,'<div class="app-icon icon-ace">ACE</div>',icon("ace.png","ACE — Aus Citizenship app icon"),1,"ace icon")
s=rep(s,'<div class="app-icon icon-pharma">Rx</div>',icon("pharmapass.png","PharmaPass AU app icon"),1,"pharma icon")
s=rep(s,'<div class="app-icon icon-forklift">LF</div>',icon("forklift.png","Forklift Licence Test Prep AU app icon"),1,"forklift icon")
s=rep(s,'<div class="app-icon icon-migrate">AU</div>',icon("amg.png","MigrateAU app icon"),1,"amg icon")
s=rep(s,'<span class="status status-soon">Launching soon</span>','<span class="status status-live">Live now</span>',1,"pharma status")
s=rep(s,'<span class="status status-soon">Coming soon</span>','<span class="status status-live">Live on Google Play</span>',1,"forklift status")
s=rep(s,'<span class="status status-dev">In development</span>','<span class="status status-live">Live now</span>',1,"amg status")
s=rep(s,'<span class="price-note">In final preparation for release</span>','<span class="price-note">A$19.99 — live on Google Play · iOS in review</span>',1,"forklift price-note")
s=rep(s,'A practical guide to Australian skilled migration, currently being rebuilt around a comprehensive migration database — with','A practical guide to Australian skilled migration, built around a comprehensive migration database — with',1,"amg desc")
n=s.count("496"); assert n==4, f"index 496 count {n}"
s=s.replace("496","546")
save("index.html",s); print("index.html cards + facts updated")
for rel in ["ace/index.html","digital-products.html"]:
    s=load(rel); n=s.count("496"); assert n>=1, rel
    s=s.replace("496","546"); save(rel,s); print(rel,"496->546 x",n)
print("OK")
