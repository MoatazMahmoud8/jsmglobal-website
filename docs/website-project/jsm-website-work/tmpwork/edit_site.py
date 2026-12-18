import os, glob, sys
ROOT=os.path.expanduser("~/workspace/jsm-website/logo-swap-work")
def load(p):
    with open(os.path.join(ROOT,p), encoding="utf-8") as f: return f.read()
def save(p,s):
    with open(os.path.join(ROOT,p),"w",encoding="utf-8") as f: f.write(s)
def rep(s, old, new, expect, label):
    n=s.count(old)
    assert n==expect, f"{label}: expected {expect} of {old[:60]!r}, found {n}"
    return s.replace(old,new)

FAV = ('  <link rel="icon" href="/favicon.ico" sizes="any" />\n'
       '  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />\n'
       '  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png" />\n'
       '  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />\n')
html_files=[]
for p in glob.glob(os.path.join(ROOT,"**","*.html"), recursive=True):
    html_files.append(os.path.relpath(p,ROOT))
print("html files:", len(html_files))
for rel in sorted(html_files):
    s=load(rel)
    assert "favicon" not in s, f"{rel} already has favicon"
    # insert before </head>
    assert s.count("</head>")==1, f"{rel}: </head> count {s.count('</head>')}"
    s=s.replace("</head>", FAV+"</head>",1)
    save(rel,s)
print("favicon links added to all pages")

BRAND_PAGES=["index.html","bundles.html","contact.html","cyber-security.html","dentready.html","digital-products.html","ndis-budget-tracker.html","review-replies-waitlist.html"]
IMG='<img src="/images/jsm-mark-primary-on-dark-512.png" alt="JSM Global" width="40" height="40" style="width:40px;height:40px;flex:none;display:block" />'
for rel in BRAND_PAGES:
    s=load(rel)
    s=rep(s,'<span class="brand-mark">JSM</span>',IMG,2,f"{rel} brand-mark")
    if rel=="dentready.html":
        s=rep(s,'<span class="brand-sub">AUSTRALIAN APP STUDIO</span>','<span class="brand-sub">APPS. CLOUD. SECURITY.</span>',1,f"{rel} brand-sub")
    else:
        s=rep(s,'<span class="brand-sub">APP STUDIO · AUSTRALIA</span>','<span class="brand-sub">APPS. CLOUD. SECURITY.</span>',2,f"{rel} brand-sub")
    save(rel,s)
print("brand logo + slogan swapped on", len(BRAND_PAGES), "pages")

# Homepage product cards + facts
s=load("index.html")
assert "app-icon icon-ace" in s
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
save("index.html",s)
print("index.html cards + facts updated")

for rel in ["ace/index.html","digital-products.html"]:
    s=load(rel); n=s.count("496"); assert n>=1, rel
    s=s.replace("496","546"); save(rel,s); print(rel,"496->546 x",n)
print("ALL EDITS OK")
