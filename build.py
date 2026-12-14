"""Build the eight static, independently linkable editions."""
from pathlib import Path
from html import escape
from urllib.parse import urlparse
import argparse
import json

ROOT = Path(__file__).resolve().parent
LANGS = {"en":"English","tr":"Türkçe","de":"Deutsch","ar":"العربية","ku":"Kurmancî","es":"Español","ja":"日本語","zh-Hans":"简体中文"}
BASE = "https://human-centered-computing.github.io/open-ai-installation-guide/"
GUIDES = ("https://github.com/ggml-org/llama.cpp/blob/master/docs/docker.md",
          "https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md",
          "https://docs.vllm.ai/en/latest/deployment/docker/")
TARGETS = ("cpu","mac","server")
def path(lang):
    return "" if lang=="en" else "lang/"+lang+"/"

def write(rel, body, check):
    file = ROOT / rel
    if check:
        assert file.read_text(encoding="utf-8") == body, f"Outdated: {rel}"
    else:
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(body, encoding="utf-8")

def build(check):
    rows = json.loads((ROOT/"catalog-source.json").read_text(encoding="utf-8"))
    assert rows and len({x[0] for x in rows})==len(rows)
    for name,target,license,url in rows:
        assert name and target in TARGETS and (license is None or isinstance(license,str))
        assert urlparse(url).scheme=="https" and urlparse(url).netloc=="huggingface.co"
    assert set(f.stem for f in (ROOT/"locales").glob("*.txt")) == set(LANGS)
    for lang,name in LANGS.items():
        block=(ROOT/"locales"/(lang+".txt")).read_text(encoding="utf-8").strip().splitlines()
        ui,notes=(s.split("|") for s in block)
        assert len(ui)==23 and len(notes)==len(rows) and all(ui+notes),lang
        (title,lead,where,cpu,mac,server,tip1,tip2,tip3,guide,catalog,scope,environment,search,
         all_label,found,empty,card,see_license,license_note,machine,languages,updated)=map(escape,ui)
        pre="" if lang=="en" else "../../"
        nav=" ".join(f'<a href="{pre}{path(k) or "./"}" lang="{k}" hreflang="{k}" dir="auto"'+
                     (' aria-current="page"' if k==lang else '')+f'>{escape(n)}</a>' for k,n in LANGS.items())
        alternate="".join(f'<link rel="alternate" hreflang="{k}" href="{BASE+path(k)}">' for k in LANGS)
        alternate+=f'<link rel="alternate" hreflang="x-default" href="{BASE}">'
        labels=dict(zip(TARGETS,(cpu,mac,server)))
        instructions="".join(f'<article><h3>{h}</h3><p>{text}</p><a href="{url}">{guide}</a></article>'
                             for h,text,url in zip(labels.values(),(tip1,tip2,tip3),GUIDES))
        options="".join(f'<option value="{k}">{v}</option>' for k,v in labels.items())
        cards="".join(f'<article data-profile="{target}"><h3 dir="auto">{escape(model)}</h3><p class="tag">{labels[target]} · {escape(license) if license else see_license}</p><p>{escape(note)}</p><a href="{escape(url)}">{card}</a></article>'
                      for (model,target,license,url),note in zip(rows,notes))
        direction="rtl" if lang=="ar" else "ltr"
        html=f'''<!doctype html>
<html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><link rel="canonical" href="{BASE+path(lang)}">{alternate}
<link rel="stylesheet" href="{pre}style.css"><script src="{pre}site.js" defer></script></head>
<body><main><nav aria-label="{languages}">{nav}</nav>
<header><p class="brand"><a href="https://github.com/human-centered-computing">Human-Centered Computing</a> · <a href="https://huggingface.co/human-centered-computing">Hugging Face</a></p><h1>{title}</h1><p class="lead">{lead}</p></header>
<section aria-labelledby="start"><h2 id="start">{where}</h2><div class="grid">{instructions}</div></section>
<section aria-labelledby="catalog"><h2 id="catalog">{catalog}</h2><p>{scope}</p>
<div class="tools" hidden><label>{environment} <select id="profile"><option value="">{all_label}</option>{options}</select></label>
<label>{search} <input id="query" type="search"></label></div>
<p role="status" id="count" data-found="{found}" data-empty="{empty}">{len(rows)} · {found}</p><div class="grid" id="cards">{cards}</div></section>
<footer><p>{license_note} <a href="https://opensource.org/ai/open-source-ai-definition">OSI Open Source AI Definition</a>.</p><p>{updated} · <a href="models.json">{machine}</a></p></footer>
</main></body></html>
'''
        write(path(lang)+"index.html",html,check)
        manifest=[[a,b,c or ui[18],note,e] for (a,b,c,e),note in zip(rows,notes)]
        write(path(lang)+"models.json",json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",check)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true")
    build(p.parse_args().check)
