# Sito di Love to Play (privacy e supporto), in 5 lingue.
# Testi in tools/testi.md (sezioni "## Privacy policy" e "## Pagina di
# supporto", una "### <lingua>" per lingua). Uscita: index.html,
# privacy.html, support.html nella cartella del sito.
#     python tools/genera.py
import html
import os
import re

QUI = os.path.dirname(os.path.abspath(__file__))
SITO = os.path.dirname(QUI)
EMAIL = "federico.dingeo@gmail.com"
LINGUE = ["it", "en", "es", "fr", "de"]
DATA = {
    "it": "28 novembre 2026",
    "en": "28 November 2026",
    "es": "28 de noviembre de 2026",
    "fr": "28 novembre 2026",
    "de": "28. November 2026",
}
NOMI = {"it": "Italiano", "en": "English", "es": "Español", "fr": "Français", "de": "Deutsch"}
UI = {
    "privacy": {"it": "Privacy", "en": "Privacy", "es": "Privacidad", "fr": "Confidentialité", "de": "Datenschutz"},
    "support": {"it": "Assistenza", "en": "Support", "es": "Soporte", "fr": "Assistance", "de": "Support"},
    "tag": {
        "it": "Tanti giochi da fare insieme, in una sola app.",
        "en": "Lots of games to play together, in one app.",
        "es": "Muchos juegos para jugar juntos, en una sola app.",
        "fr": "Plein de jeux à partager, dans une seule app.",
        "de": "Viele Spiele zum gemeinsamen Spielen, in einer App.",
    },
}


def sezioni(testo, titolo):
    blocco = testo.split(f"## {titolo}", 1)[1].split("\n---", 1)[0]
    blocco = re.split(r"\n## ", blocco)[0]
    out = {}
    for parte in re.split(r"\n### ", blocco)[1:]:
        lang, corpo = parte.split("\n", 1)
        out[lang.strip()] = corpo.strip()
    return out


def inline(s, lang):
    s = re.sub(r"\[[^\]]*(e-?mail|correo|E-Mail)[^\]]*\]", EMAIL, s, flags=re.S)
    s = re.sub(r"\[[^\]]*(data|date|fecha|Veröffentlichungsdatum)[^\]]*\]", DATA[lang], s)
    assert "[" not in s, s
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s, flags=re.S)
    s = re.sub(r"(https://[^\s<]+)", r'<a href="\1">\1</a>', s)
    s = s.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return s


def corpo_html(md, lang):
    righe = md.split("\n")
    out, para, lista = [], [], []

    def chiudi():
        if para:
            out.append("<p>" + inline(" ".join(para), lang) + "</p>")
            para.clear()
        if lista:
            out.append("<ul>" + "".join(f"<li>{inline(x, lang)}</li>" for x in lista) + "</ul>")
            lista.clear()

    for r in righe:
        if not r.strip():
            chiudi()
        elif r.startswith("- "):
            if para:
                chiudi()
            lista.append(r[2:].strip())
        elif r.startswith("  ") and lista:
            lista[-1] += " " + r.strip()
        else:
            if lista:
                chiudi()
            para.append(r.strip())
    chiudi()
    # Il primo paragrafo comincia col titolo in grassetto: diventa un h1.
    first = out[0]
    m = re.match(r"<p><strong>(.+?)</strong>\.?\s*(.*)</p>$", first, re.S)
    if m:
        out[0] = f"<h1>{m.group(1)}</h1>" + (f"<p class=\"meta\">{m.group(2)}</p>" if m.group(2) else "")
    return "\n".join(out)


CSS = """
:root{--bg:#0f0d1f;--card:#1a1730;--line:#2c2850;--text:#ece9f7;--muted:#a59fc4;--accent:#ff4fa3;--accent2:#39d98a}
@media (prefers-color-scheme: light){:root{--bg:#f6f4fb;--card:#ffffff;--line:#e3dff0;--text:#1c1930;--muted:#5e5878;--accent:#d6247a;--accent2:#14945a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:28px 16px 64px}
header{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
header a.brand{display:flex;align-items:center;gap:12px;color:var(--text);text-decoration:none}
header img{width:44px;height:44px;border-radius:11px}
.brand b{font-family:'Press Start 2P',monospace;font-size:13px;letter-spacing:.5px;font-weight:400}
nav{margin-left:auto;display:flex;gap:6px}
nav a{color:var(--muted);text-decoration:none;padding:6px 12px;border-radius:999px;font-size:14px}
nav a.on,nav a:hover{color:var(--text);background:var(--card)}
.langs{display:flex;gap:6px;flex-wrap:wrap;margin:22px 0 10px}
.langs button{font:inherit;font-size:13px;color:var(--muted);background:transparent;border:1px solid var(--line);border-radius:999px;padding:4px 12px;cursor:pointer}
.langs button.on{color:var(--text);border-color:var(--accent)}
main{overflow-wrap:anywhere;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px 26px 18px}
h1{font-size:26px;line-height:1.25;margin:0 0 6px}
.meta{color:var(--muted);font-size:14px;margin-top:0}
ul{padding-left:20px}li{margin:8px 0}
a{color:var(--accent)}
.hero{text-align:center;padding:40px 0 10px}
.hero img{width:120px;height:120px;border-radius:28px;box-shadow:0 12px 40px rgba(0,0,0,.35)}
.hero h1{font-family:'Press Start 2P',monospace;font-weight:400;font-size:22px;margin:26px 0 12px;letter-spacing:1px}
.hero p{color:var(--muted);margin:0 0 26px}
.links{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.links a{text-decoration:none;color:var(--text);background:var(--card);border:1px solid var(--line);padding:10px 20px;border-radius:999px}
footer{color:var(--muted);font-size:13px;text-align:center;margin-top:28px}
[data-l]:not(.on){display:none}
html,body{overflow-x:hidden}
"""

JS = """
<script>
(function(){
  var L=%s, saved=null;
  try{saved=localStorage.getItem('lang')}catch(e){}
  var nav=(navigator.languages||[navigator.language||'en']).map(function(x){return x.slice(0,2)});
  var pick=saved&&L.indexOf(saved)>=0?saved:(nav.filter(function(x){return L.indexOf(x)>=0})[0]||'en');
  var q=new URLSearchParams(location.search).get('lang'); if(q&&L.indexOf(q)>=0)pick=q;
  function show(l){
    document.documentElement.lang=l;
    document.querySelectorAll('[data-l]').forEach(function(e){e.classList.toggle('on',e.getAttribute('data-l')===l)});
    document.querySelectorAll('.langs button').forEach(function(b){b.classList.toggle('on',b.value===l)});
    try{localStorage.setItem('lang',l)}catch(e){}
  }
  document.querySelectorAll('.langs button').forEach(function(b){b.onclick=function(){show(b.value)}});
  show(pick);
})();
</script>
"""


def pagina(nome, titolo, contenuti, on):
    langs = "".join(f'<button value="{l}">{NOMI[l]}</button>' for l in LINGUE)
    navs = "".join(
        f'<a href="{p}.html" class="{"on" if p == on else ""}">'
        + "".join(f'<span data-l="{l}">{UI[p][l]}</span>' for l in LINGUE)
        + "</a>"
        for p in ("privacy", "support")
    )
    blocchi = "\n".join(f'<div data-l="{l}">{contenuti[l]}</div>' for l in LINGUE)
    inner = blocchi if on == "index" else f"<main>{blocchi}</main>"
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo}</title>
<link rel="icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Press+Start+2P&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a class="brand" href="index.html"><img src="icon.png" alt=""><b>LOVE TO PLAY</b></a><nav>{navs}</nav></header>
<div class="langs">{langs}</div>
{inner}
<footer>© 2026 Federico Dingeo · CIX Studio · <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</div>
{JS % LINGUE}
</body>
</html>
"""
    with open(os.path.join(SITO, nome), "w", encoding="utf-8") as f:
        f.write(doc)


testo = open(os.path.join(QUI, "testi.md"), encoding="utf-8").read()
priv = sezioni(testo, "Privacy policy")
supp = sezioni(testo, "Pagina di supporto")
assert sorted(priv) == sorted(LINGUE) == sorted(supp)
pagina("privacy.html", "Love to Play · Privacy", {l: corpo_html(priv[l], l) for l in LINGUE}, "privacy")
pagina("support.html", "Love to Play · Support", {l: corpo_html(supp[l], l) for l in LINGUE}, "support")
home = {
    l: f"""<section class="hero"><img src="icon.png" alt="Love to Play"><h1>LOVE TO PLAY</h1>
<p>{UI['tag'][l]}</p><div class="links"><a href="privacy.html">{UI['privacy'][l]}</a><a href="support.html">{UI['support'][l]}</a></div></section>"""
    for l in LINGUE
}
pagina("index.html", "Love to Play", home, "index")
print("ok")
