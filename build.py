# Builds index.html from src/essay.md, reusing the design and the scenario model
# from Reading the Signs of the Times. Usage: python3 build.py ../signs-of-the-times/index.html
import re, sys, markdown

SITE = "https://andrewknox18-bears.github.io/of-new-things/"
TITLE = "Of New Things"
SUB = "The last time machines rewrote work, it took a century. This time it won't."
DESC = ("The first job is disappearing, and it's only the first sign. An essay on AI, work and "
        "what follows for money, purpose and politics, with the best case against it "
        "and a model you can run yourself. By Andrew Knox.")

scu = open(sys.argv[1] if len(sys.argv) > 1 else "../signs-of-the-times/index.html").read()

def block(tag_open, s, start=0):
    i = s.find(tag_open, start)
    j = s.find("</" + tag_open[1:].split()[0].rstrip(">") + ">", i)
    return s[i:j + len(tag_open.split()[0]) + 2]

style = block("<style>", scu)
data = block('<script id="signal-data"', scu)

# main script: the large one after model-src
m = re.search(r'<script id="model-src"[^>]*>.*?</script>\s*<script>(.*?)</script>', scu, re.S)
js = m.group(1)
# run only the scenario model: replace init and the redraw hooks that touch other charts
js = re.sub(r'function init\(\)\{.*?\}\ninit\(\);',
            'function init(){umInit();um();}\ninit();', js, flags=re.S)
js = js.replace('{drawStatic();lab()}', '{try{um()}catch(e){}}')
js = js.replace('{if(d.open){try{drawStatic();lab();um()}catch(e){console.error(e)}}}',
                '{if(d.open){try{um()}catch(e){}}}')

# the model block, balanced on <div>
i = scu.find('<div class="um-wide">')
depth, k = 0, i
for t in re.finditer(r'<div\b|</div>', scu[i:]):
    depth += 1 if t.group(0) == '<div' else -1
    if depth == 0:
        k = i + t.end(); break
model = scu[i:k]
model = model.replace('<h3 id="model">The whole argument in one model</h3>',
                      '<h2 id="model">Run it yourself</h2>')
model = model.replace("The answers decide what a Santa Clara degree is worth.",
                      "The answers decide what a degree is worth. The degree step uses Santa Clara's price as its worked example.")

def swap(s, a, c):
    assert a in s, a
    return s.replace(a, c)
model = swap(model, "Everything in this letter turns on", "The first half of this essay turns on")
model = swap(model, "same spread across people as Section VI (", "same spread across people as in Reading the Signs of the Times (")
model = re.sub(r'<p class="bridge">.*?</p>', '<p class="bridge">Whatever the exact date, these are illustrations, not forecasts. Change the settings until they match what you believe, then see what follows.</p>', model, flags=re.S)
js = swap(js, "same as Section VI.", "same as in Reading the Signs of the Times.")
body = markdown.markdown(open("src/essay.md").read(), extensions=["tables", "md_in_html"])
body = body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
body = body.replace("<hr />", "")
# wrap each h2 section in the reading column
parts = re.split(r'(?=<h2>)', body)
body = "\n".join(f'<div class="col essay">{p}</div>' for p in parts if p.strip())

goat = '<script data-goatcounter="https://signs-of-the-times.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Andrew Knox">
<meta property="og:type" content="article">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{SUB}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{SUB}">
<meta name="twitter:image" content="{SITE}og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
{style}
<style>
.essay h2{{font-family:var(--display);font-size:28px;line-height:1.2;margin:44px 0 12px}}
.essay h3{{font-family:var(--display);font-size:21px;margin:30px 0 8px}}
.essay ul,.essay ol{{padding-left:1.2em}}
.essay li{{margin:6px 0}}
.essay table{{width:100%}}
.mast .sub{{font-style:italic}}
.essay{{padding-top:4px}}
.deeper-body p{{font-size:.94em}}
.lay{{margin:14px 0 6px}}
.lay-row{{display:grid;grid-template-columns:172px minmax(0,1fr);gap:12px;align-items:center;padding:7px 0;border-top:1px solid var(--line)}}
.lay-row .who{{font-size:16px;line-height:1.25}}
.lay-row .who span{{display:block;font-family:var(--mono);font-size:11.5px;color:var(--mute)}}
.lay-row .bar{{display:flex;align-items:center;gap:8px;font-family:var(--mono);font-size:12.5px;line-height:1.35}}
.lay-row .bar i{{flex:none;display:block;height:16px;background:var(--red);border-radius:0 3px 3px 0}}
.lay-row .bar em{{font-style:normal;min-width:0}}
.lay-row.part .bar i{{background:none;border:1.5px dashed var(--red)}}
@media (max-width:600px){{.lay-row{{grid-template-columns:112px minmax(0,1fr)}}}}
</style>
</head>
<body>
<div class="wrap">
<header class="mast">
  <h1>{TITLE}</h1>
  <p class="sub">{SUB}</p>
  <div class="byline">
    <span><b>Andrew Knox</b></span>
    <span>Draft · not yet published</span>
    <span>About 13 minutes to read · 18 with the drawers open</span>
  </div>
  <blockquote class="epigraph">
    <p>The elements of the conflict now raging are unmistakable, in the vast expansion of industrial pursuits and the marvellous discoveries of science; in the changed relations between masters and workmen.</p>
    <cite>Leo XIII, <a href="https://www.vatican.va/holy_father/leo_xiii/encyclicals/documents/hf_l-xiii_enc_15051891_rerum-novarum_en.html"><i>Rerum Novarum</i></a> ("Of New Things"), 1891, written as factories remade the world</cite>
  </blockquote>
</header>
{body}
{model}
<footer class="end col">Andrew Knox · Draft 3 · December 2026. Full sources and the longer argument: <a href="https://andrewknox18-bears.github.io/signs-of-the-times/">Reading the Signs of the Times</a>.</footer>
</div>
{data}
<script>{js}</script>
{goat}
</body>
</html>
"""
open("index.html", "w").write(html)
print("built", len(html), "bytes")
