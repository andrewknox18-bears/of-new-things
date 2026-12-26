# Builds index.html from src/essay.md, reusing the design and the scenario model
# from Reading the Signs of the Times. Usage: python3 build.py ../signs-of-the-times/index.html
import re, sys, markdown
sys.path.insert(0, "src")
import charts, street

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
                      '<h3>The full model</h3>')
model = model.replace("The answers decide what a Santa Clara degree is worth.",
                      "The answers decide what a degree is worth. The degree step uses Santa Clara's price as its worked example.")

def swap(s, a, c):
    assert a in s, a
    return s.replace(a, c)
model = swap(model, "Everything in this letter turns on", "Much of this essay turns on")
model = swap(model, "same spread across people as Section VI (", "same spread across people as in Reading the Signs of the Times (")
model = re.sub(r'<p class="bridge">.*?</p>', '<p class="bridge">Whatever the exact date, these are illustrations, not forecasts. Change the settings until they match what you believe, then see what follows.</p>', model, flags=re.S)
js = swap(js, "same as Section VI.", "same as in Reading the Signs of the Times.")
body = markdown.markdown(open("src/essay.md").read(), extensions=["tables", "md_in_html"])
body = body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
body = body.replace("<hr />", "")
# --- of-new-things model updates (METR Nov 2026 speed, clearer definitions)
model = swap(model, 'id="um-dbl" min="4" max="16" step="1" value="7"', 'id="um-dbl" min="2" max="14" step="0.2" value="3.6"')
model = swap(model, "Months for the task length AI can finish to double. METR's measured trend: 7.", "Months for the task length AI can finish to double. METR's November 2026 estimate: 3.6. Since 2019 as a whole it was about 7, so the pace itself has sped up.")
model = swap(model, "45% ≈ 2023 task-exposure scores. 70%+ = agents take most desk work.", "45% ≈ 2023 scores, which only measured chatbots. 70%+ = agents take most desk work. The best AI went from 1 in 40 freelance projects to 2 in 5 in thirteen months.")
model = swap(model, "finds that length has doubled about every 7 months since 2019.", 'found that length doubled about every 7 months from 2019 on. Its <a href="https://metr.org/blog/2026-11-20-q4-2026-capability-update/">latest estimate</a> is every 3.6 months, with a plausible range of about 2 to 5. Anthropic\'s CEO, Dario Amodei, says that since this summer AI has been <a href="https://uk.finance.yahoo.com/news/anthropic-ai-improving-itself-could-103607733.html">"advancing drastically faster,"</a> because AI is now helping build the next AI. If he\'s right, the number keeps shrinking. He also runs a company that sells it.')
model = swap(model, "About a quarter did in Oct. 2026 (Census). 2028½ = today's pace.", '"Use" is a low bar here: the business used AI for anything in the past two weeks (Census). It doesn\'t mean agents, and it doesn\'t mean layoffs. 24.6% said yes in late November 2026. 2028½ = today\'s pace.')
model = swap(model, "and the Layoff Trap is the argument that competition closes it fast.</p>", "and the Layoff Trap is the argument that competition closes it fast.</p><p>Most firms that say yes are barely started: <a href=\"https://www.nber.org/system/files/working_papers/w35141/w35141.pdf\">57% use it</a> in three or fewer parts of the business. The tipping point comes when enough rivals have cut their costs that holding out means losing customers. Turn on the switch above to see it. In this model, once AI can reliably do the work, everyone else follows within about a year and a half.</p>")
model = swap(model, "The degree step uses Santa Clara's price as its worked example.", 'The degree step uses Santa Clara\'s price as its worked example, and that\'s close to a best case: Forbes ranked it <a href="https://news.scu.edu/santa-clara-university-rises-in-national-rankings/">12th in the country</a> for highest-earning graduates.')
js = swap(js, "measures about 7 since 2019.", "estimated 3.6 in November 2026, and about 7 since 2019.")
js = swap(js, '{dbl:9,adopt:2029,', '{dbl:5,adopt:2029,')
js = swap(js, '{dbl:7,adopt:2028.5,', '{dbl:3.6,adopt:2028.5,')
js = swap(js, '{dbl:5,adopt:2027.5,', '{dbl:2.4,adopt:2027.5,')
js = swap(js, '"How fast AI improves (1)",4,16', '"How fast AI improves (1)",2,14')
model = street.html(model)
body = swap(body, '<div id="chart-cuts"></div>', charts.cuts())
body = swap(body, '<div id="chart-next"></div>', charts.nxt())
body = swap(body, '<div id="chart-size"></div>', charts.size())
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
<meta name="robots" content="noindex">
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
.wrap>.col,.wrap>.mast,#street>h2,#street>.um-intro,#street>.bridge,#fullmodel:not([open]){{max-width:750px;margin-left:auto;margin-right:auto}}
.deeper-body p{{font-size:.94em}}
{charts.CSS}
{street.CSS}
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
    <span>About 20 minutes to read · 27 with the drawers open</span>
  </div>
  <blockquote class="epigraph">
    <p>The elements of the conflict now raging are unmistakable, in the vast expansion of industrial pursuits and the marvellous discoveries of science; in the changed relations between masters and workmen.</p>
    <cite>Leo XIII, <a href="https://www.vatican.va/holy_father/leo_xiii/encyclicals/documents/hf_l-xiii_enc_15051891_rerum-novarum_en.html"><i>Rerum Novarum</i></a> ("Of New Things"), 1891, written as factories remade the world</cite>
  </blockquote>
</header>
{body}
{model}
<footer class="end col">Andrew Knox · Draft 12 · December 2026. Full sources and the longer argument: <a href="https://andrewknox18-bears.github.io/signs-of-the-times/">Reading the Signs of the Times</a>.</footer>
</div>
{data}
<script>{js}</script>
<script>{street.JS}</script>
<script>{charts.JS}</script>
{goat}
</body>
</html>
"""
open("index.html", "w").write(html)
print("built", len(html), "bytes")
