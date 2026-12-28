"""Build the developer site using Python's standard library. Run from any directory."""
from pathlib import Path
import json,html,shutil
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'dist'
cfg=json.loads((ROOT/'content.json').read_text())
e=lambda s:html.escape(s,quote=True)
name=cfg['name']; email=cfg['email']; prefix=cfg.get('basePath','').rstrip('/')
def link(path,label,cls=''):
 return f'<a href="{e(prefix+path if path.startswith("/") else path)}"'+(f' class="{cls}"' if cls else '')+f'>{e(label)}</a>'
def page(path,title,description,body,section=''):
 target=OUT/path
 target.parent.mkdir(parents=True,exist_ok=True)
 nav=f'<nav class="site-nav" aria-label="Main">{link("/#apps","Apps")}{link("/#contact","Contact")}</nav>'
 footer=f'<footer class="wrap site-footer"><span>{e(name)}</span><span>{link("/privacy/","Website privacy")}</span></footer>'
 doc=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(description)}"><meta name="theme-color" content="#242321"><title>{e(title)}</title><link rel="icon" href="{prefix}/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}/assets/site.css"></head><body><a class="skip" href="#main">Skip to content</a><header class="wrap site-header">{link("/",name,"brand")}{nav}</header><main id="main" class="wrap">{body}</main>{footer}</body></html>'
 target.write_text(doc)
def crumb(app,suffix=''):
 return f'<p class="breadcrumb">{link("/","Apps")} / {link("/apps/"+app["slug"]+"/",app["name"])}'+(' / '+e(suffix) if suffix else '')+'</p>'
def icon(app):
 return f'<img class="app-icon" src="{prefix}/assets/{e(app["slug"])}.png" alt="{e(app["name"])} app icon" width="1024" height="1024">'
cards=[]
for app in cfg['apps']:
 slug=app['slug']
 assert slug and all(c.islower() or c.isdigit() or c=='-' for c in slug)
 base='/apps/'+slug+'/'
 cards.append(f'<article class="app-feature"><div><p class="status">{e(app["status"])}</p><h2>{e(app["name"])}</h2><p>{e(app["description"])}</p><p class="subtle">{e(app["platforms"])}</p><div class="actions">{link(base,"Explore "+app["name"],"button")}{link(base+"support/","Support")}</div></div>{icon(app)}</article>')
 hero=crumb(app)+f'<section class="app-hero"><div><p class="product-name">{e(app["name"])}</p><h1>{e(app["tagline"])}</h1><p class="lead">{e(app["description"])}</p><p class="status">{e(app["status"])}. For {e(app["platforms"])}.</p><div class="actions">{link(base+"support/","Contact support","button")}{link(base+"privacy/","Privacy policy")}</div></div>{icon(app)}</section>'
 details='<section class="app-details" aria-label="About '+e(app["name"])+'">'+''.join(f'<div><h2>{e(h)}</h2><p>{e(t)}</p></div>' for h,t in app['details'])+'</section>'
 help=f'<aside class="help-strip"><div><h2>Have a question?</h2><p>Get help with {e(app["name"])}.</p></div>{link(base+"support/","Visit support")}</aside>'
 page(Path('apps')/slug/'index.html',app['name']+' | '+name,app['description'],hero+details+help)
 support=crumb(app,'Support')+f'<article class="document"><h1>{e(app["name"])} support</h1><p class="lead">Questions, feedback or something that needs a closer look? Get in touch.</p><div class="contact-panel"><p>{e(name)}</p>{link("mailto:"+email+"?subject="+app["name"]+"%20support",email)}</div><h2>Common questions</h2><div class="faq">'+''.join(f'<details><summary>{e(h)}</summary><p>{e(t)}</p></details>' for h,t in app['faq'])+f'</div><p style="margin-top:32px">{link(base+"privacy/","Read the privacy policy")}</p></article>'
 page(Path('apps')/slug/'support/index.html',app['name']+' Support | '+name,'Contact '+name+' for help with '+app['name']+'.',support)
 privacy=crumb(app,'Privacy')+f'<article class="document"><h1>{e(app["name"])} privacy policy</h1><p class="policy-date">Last updated December 28, 2026</p>'+''.join(f'<section><h2>{e(h)}</h2><p>{e(t)}</p></section>' for h,t in app['privacy'])+'<p>'+link('https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement','GitHub Privacy Statement')+'</p></article>'
 page(Path('apps')/slug/'privacy/index.html',app['name']+' Privacy Policy | '+name,'How '+app['name']+' handles personal data, iCloud, purchases and support.',privacy)
home=f'<section class="home-hero"><h1>Apps by<br>{e(name)}.</h1><p class="lead">Explore my apps, find support and read how each app handles your data.</p></section><section id="apps" aria-label="Apps">' + ''.join(cards)+f'</section><section id="contact" class="contact-section"><div><h2>Let’s talk.</h2><p>For app questions, feedback or privacy requests, send me an email.</p></div>{link("mailto:"+email,email,"contact-link")}</section>'
page(Path('index.html'),name+' | Apps','Apps by '+name+'. Product information, support and privacy policies.',home)
website='<p class="breadcrumb">'+link('/','Home')+' / Privacy</p><article class="document"><h1>Website privacy</h1><p class="policy-date">Last updated December 28, 2026</p><section><h2>A simple website</h2><p>This site introduces apps by '+e(name)+' and provides support and privacy information. It does not have accounts, contact forms, analytics, advertising or tracking scripts. We do not set cookies.</p></section><section><h2>Hosting</h2><p>The site is hosted on GitHub Pages. GitHub logs visitors’ IP addresses for security purposes. See the '+link('https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement','GitHub Privacy Statement')+' for how GitHub handles website requests.</p></section><section><h2>Email</h2><p>If you email '+link('mailto:'+email,email)+', the information you send is used to respond. Email is handled by the email providers involved. Please send only information needed for your request.</p></section><section><h2>App policies</h2><p>Each app has its own privacy policy. You can find it on the app’s page in the '+link('/#apps','app catalogue')+'.</p></section><section><h2>Contact</h2><p>'+e(name)+'<br>'+link('mailto:'+email,email)+'</p></section></article>'
page(Path('privacy/index.html'),'Website Privacy | '+name,'Privacy information for this website.',website)
page(Path('404.html'),'Page not found | '+name,'Page not found.','<section class="not-found"><h1>Page not found.</h1><p class="lead">Find an app or get in touch from the home page.</p>'+link('/','Go to home','button')+'</section>')
(OUT/'.nojekyll').touch()
assets=OUT/'assets';assets.mkdir(exist_ok=True)
shutil.copyfile(ROOT/'site.css',assets/'site.css')
shutil.copyfile(ROOT/'favicon.svg',assets/'favicon.svg')
for app in cfg['apps']:
 shutil.copyfile(ROOT/'assets'/f'{app["slug"]}.png',assets/f'{app["slug"]}.png')
print(f'Built {len(cfg["apps"])} app(s), home, website privacy and 404 in {OUT}')
