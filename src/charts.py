# Builds the two interactive figures as static HTML. Every fact shown on hover is also in the table under the chart.
from html import escape as e

TC = "https://techcrunch.com/2026/07/25/the-running-list-major-tech-layoffs-in-2026-where-employers-cited-ai/"
QZ = "https://qz.com/companies-cutting-most-jobs"
# name, meta, dots out of 100, label, jobs, detail, source
CUTS = [
 ("Block","Payments · Feb",40,"40","~4,000 jobs","Went from over 10,000 people to under 6,000, after a $1.3 billion profit. Jack Dorsey said a “significantly smaller team” using its AI tools can do more.","https://www.wsbradio.com/news/business/layoffs-linked/PMZHUQWOU44UHBEQLFBDTNCYSM/"),
 ("WiseTech","Logistics software · Feb",30,"30","~2,000 jobs","Spread over two years. The company said AI ends the era of “manually writing code.”","https://www.abc.net.au/news/2026-02-25/wisetech-job-losses-losing-2000-over-next-two-years-coding-era/106387486"),
 ("Cloudflare","Tech · May",20,"20","~1,100 jobs","Cut in the same week it reported record revenue, up 34%. The CEO said it was not a cost-cutting exercise but a redesign for the AI era.",TC),
 ("PayPal","Finance · May",20,"20","~4,500 jobs","Spread over two to three years, as part of a turnaround. The CEO told investors PayPal would “aggressively adopt AI.”",TC),
 ("Snap","Tech · Apr",16,"16","~1,000 jobs","Also closed more than 300 open roles. The CEO's memo pointed to advances in AI.",QZ),
 ("Coinbase","Crypto · May",14,"14","~700 jobs","Partly AI. The CEO said engineers now ship in days “what used to take a team weeks.”","https://ny1.com/nyc/all-boroughs/ap-top-news/2026/10/23/layoffs-linked-to-changes-in-corporate-ai-spending"),
 ("Oracle","Tech · year to June",13,"13","~21,000 jobs","The biggest number here. Its annual filing says AI has reduced its workforce and “may continue to.”",TC),
 ("Meta","Tech · May",10,"10","~8,000 jobs","Moved about 7,000 other employees into AI roles at the same time.",TC),
 ("Commerzbank","Banking · May",8,"8","~3,000 jobs","Runs to 2030, next to a €600 million AI investment plan. AI was one reason among several.","https://www.computerweekly.com/news/366642998/Commerzbank-to-cut-3000-jobs-as-it-leverages-AI-even-more"),
 ("Visa","Finance · Jul",7,"7","~2,600 jobs","Called an efficiency push as AI changes the work. AI was one reason among several.","https://www.cnbc.com/2026/07/28/visa-is-cutting-7percent-of-employees-in-efficiency-push-as-ai-reshapes-work.html"),
 ("Barclays","Banking · Oct",5,"5","~5,000 jobs","The CEO played AI down. He called it “the icing on the cake, not the cake.”","https://www.bbc.com/news/articles/cm4g1p347qgxo"),
 ("American Express","Finance · Oct",5,"5","~3,500 jobs","Cutting layers of management first, before automating more of the internal work.","https://qz.com/american-express-job-cuts-ai-restructuring-workforce-102326"),
]
PART = [
 ("Kroger","Grocery · Oct",37,"37","~3,000 of 8,200 corporate jobs","Head office only, over three years. Store workers aren't part of it. The CEO wrote that “technology is reshaping what's possible.”","https://fortune.com/2026/10/14/kroger-ai-3000-corporate-job-cuts-grocery-prices/"),
 ("Standard Chartered","Banking · May",15,"15+","7,000+ back-office jobs","Back-office roles only, by 2030.","https://thenextweb.com/news/standard-chartered-ai-7800-back-office-jobs-2030"),
 ("Baker McKenzie","Law · Feb",10,"under 10","~600 jobs (press estimate)","Business staff only, not lawyers.","https://www.legalcheek.com/2026/02/baker-mckenzie-to-cut-business-services-roles-as-ai-use-grows/"),
]

X = ' class="x"'
def dots(n):
    s = []
    for i in range(100):
        x, y = (i % 10) * 10 + 5, (i // 10) * 10 + 5
        s.append(f'<circle cx="{x}" cy="{y}" r="3.6"{X if i < n else ""}/>')
    return '<svg viewBox="0 0 100 100" aria-hidden="true">' + "".join(s) + '</svg>'

def tipattrs(head, sub, body):
    return f'data-h="{e(head)}" data-s="{e(sub)}" data-b="{e(body)}"'

def card(c):
    n, meta, k, lab, jobs, d, _ = c
    return (f'<button type="button" class="hc tipon" {tipattrs(n, lab + " of every 100 · " + jobs, d)}>'
            f'{dots(k)}<b>{e(n)}</b><span><strong>{lab}</strong> of 100</span></button>')

def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<details class="deeper"><summary>All of it as a table, with sources</summary><div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div></details>'

def link(n, u): return f'<a href="{e(u)}">{e(n)}</a>'

def cuts():
    rows = [(link(c[0], c[6]), e(c[1]), c[3] + "%" + (" of that group" if c in PART else ""), e(c[4]), e(c[5])) for c in CUTS + PART]
    return f'''<figure class="fig" id="layoffs">
<p class="fig-title">If the company were 100 people</p>
<p class="fig-sub">Red dots are the jobs cut. Cuts announced in 2026 that the company itself linked to AI. <span class="hint">Hover or tap any company for the story.</span></p>
<div class="hcs">{"".join(map(card, CUTS))}</div>
<p class="fig-part">These three cut one part of the company, so the 100 people are that part only</p>
<div class="hcs">{"".join(map(card, PART))}</div>
<figcaption>A selection, not a full count. Most of these companies gave AI as one reason among several, and some may be using it as cover for cuts they wanted anyway. Total announced U.S. job cuts, for all reasons, are actually down 41% this year.</figcaption>
{table(["Company","When","Share","Jobs","What happened"], rows)}
</figure>'''

YA = "https://finance.yahoo.com/economy/policy/articles/wells-fargo-citi-flag-severance-152458257.html"
F27 = "https://fortune.com/2026/12/16/ai-rewriting-rules-of-work-hr-leaders-preparing-for-2027/"
LANES = [
 ("down", "Expecting fewer people", [
  ("JPMorgan","Jamie Dimon","“I think it will reduce our jobs down the road.”","Said in May 2026. In July he said AI had already cut some teams by 30% to 40%, with most of those people offered other jobs at the bank. No total or date for the whole bank.","https://www.aol.com/articles/jamie-dimon-bad-news-jpmorgan-080300000.html"),
  ("Wells Fargo","Charlie Scharf","275,000 people in 2019. 194,000 now. Still falling.","Said in December 2026. Much of that drop came before today's AI and had other causes. He expects the number to keep going down.",YA),
  ("Bank of America","Brian Moynihan","People retire. The job isn't refilled.","Said in December 2026. Down from 213,000 to 210,000 this year, even after 13,000 outside hires. It plans to double its AI budget next year.",YA),
 ]),
 ("flat", "Growing without adding people", [
  ("Walmart","Doug McMillon, then CEO","2.1 million people. Same number in three years.","Said in September 2025. Walmart plans to keep growing sales while headcount stays flat. Some jobs go and others get added.","https://www.cnbc.com/make-it/2025/09/29/walmart-ceo-ai-is-literally-going-to-change-every-job.html"),
  ("Accenture","Julie Sweet","Slower hiring overall, but more beginners.","Reported in October 2026, for its 2027 fiscal year. AI is part of why it needs to hire more slowly.","https://www.sightsinplus.com/artificial-intelligence/accenture-to-slow-hiring-in-fy27-despite-plans-to-recruit-more-freshers/"),
 ]),
 ("up", "Hiring more beginners", [
  ("Cognizant","Kathy Diaz, head of people","“We're actually hiring more entry-level graduates.”","Said in December 2026. She says AI makes new graduates useful faster, because they skip the repetitive work.",F27),
  ("Nokia","Its HR leadership","More early-career hiring in 2027.","Said in December 2026, looking ahead to next year.",F27),
  ("IBM","Company announcement","Tripling entry-level hiring.","Announced in February 2026. The jobs were rewritten first: less routine coding, more time with clients and building new products. IBM didn't give exact numbers.","https://fortune.com/2026/04/27/salesforce-ceo-marc-benioff-hiring-1000-new-grads-ai-jobs/"),
 ]),
]
# name, start, end (years), jobs, text
SCHED = [
 ("Standard Chartered",2026.38,2031,"7,000+","By 2030. Back-office roles."),
 ("PayPal",2026.35,2029.35,"4,500","Over two to three years from May 2026. The bar shows three."),
 ("Kroger",2026.78,2029.78,"3,000","Over three years from October 2026. Head office."),
 ("Commerzbank",2026.35,2031,"3,000","By 2030."),
 ("WiseTech",2026.15,2028.15,"2,000","Over two years from February 2026."),
]

def nxt():
    lanes = ""
    for k, t, ps in LANES:
        cs = "".join(f'<button type="button" class="say tipon" {tipattrs(c, who, d)}><b>{e(c)}</b><span>{e(q)}</span></button>' for c, who, q, d, _ in ps)
        lanes += f'<div class="lane {k}"><p>{t}</p>{cs}</div>'
    def seg(k, n, lab, d):
        return f'<button type="button" class="tipon {k}" style="flex:{n}" {tipattrs(str(n)+"% of CEOs", lab, d)}><b>{n}%</b><span>{lab}</span></button>'
    d1 = "Conference Board survey of 131 CEOs of large U.S. companies, September 21 to October 5, 2026. Not only about AI."
    stack = seg("up",33,"add people",d1) + seg("flat",36,"no change",d1) + seg("down",31,"cut people",d1 + " Up from 28% the quarter before.")
    def bar(lab, n, d, cl=""):
        return f'<button type="button" class="tbar tipon {cl}" {tipattrs(str(n)+"%", lab, d)}><span>{lab}</span><i><u style="width:{n}%"></u></i><b>{n}%</b></button>'
    tb = (bar("All CEOs, last year",67,"Teneo survey of more than 350 public-company CEOs, published in late 2025.")
        + bar("All CEOs, now",55,"Teneo survey of more than 400 public-company CEOs worldwide, November 2026. In the same survey, 42% expected AI to cut entry-level jobs.")
        + bar("Companies over $10B",13,"The biggest companies in the same November 2026 survey: at least $10 billion a year in revenue.","hot"))
    lo, hi = 2026, 2031
    g = "".join(f'<span style="left:{(y-lo)/(hi-lo)*100}%">{y}</span>' for y in range(2026,2031))
    sch = ""
    for n,a,b,j,d in SCHED:
        l,w = (a-lo)/(hi-lo)*100,(b-a)/(hi-lo)*100
        sch += f'<button type="button" class="sch tipon" {tipattrs(n, j+" jobs", d)}><span>{n}</span><i><u style="left:{l:.1f}%;width:{w:.1f}%">{j}</u></i></button>'
    rows = [(link(c,u), e(w), e(q), e(d)) for _,_,ps in LANES for c,w,q,d,u in ps]
    return f'''<figure class="fig" id="next">
<p class="fig-title">What the bosses say comes next</p>
<p class="fig-sub">In their own plans and words. <span class="hint">Hover or tap anything for the detail.</span></p>
<div class="lanes">{lanes}</div>
<div class="two">
<div><p class="fig-part">Over the next 12 months, big-company CEOs plan to…</p><div class="stack">{stack}</div></div>
<div><p class="fig-part">CEOs who say AI is adding entry-level jobs</p>{tb}</div>
</div>
<p class="fig-part">Already on the calendar: about 19,500 announced job cuts that run past 2026</p>
<div class="sched">{sch}<div class="yrs"><span></span><i>{g}</i></div></div>
<figcaption>Plans and statements, not a forecast. Company sources: {", ".join(link(c,u) for _,_,ps in LANES for c,w,q,d,u in ps)}. The 19,500 adds up the five companies shown, all from the chart above, and some of those jobs may already be gone. Companies change plans. Surveys: <a href="https://www.conference-board.org/topics/ceo-confidence/index.cfm">Conference Board</a>, <a href="https://www.prnewswire.com/news-releases/the-great-ai-expectation-gap-95-of-ceos-expect-transformation-7-have-achieved-it-302972461.html">Teneo 2026</a>, <a href="https://www.teneo.com/vision2026/ai-a-workforce-multiplier/">Teneo 2025</a>, <a href="https://www.theedgesingapore.com/digitaledge/artificial-intelligence/companies-seeing-cost-savings-ai-more-likely-raise-spending">the 42% figure</a>.</figcaption>
{table(["Company","Who","The short version","The detail"], rows)}
</figure>'''

def size():
    def grid(n, red, cols):
        rows = -(-n // cols)
        d = "".join(f'<circle cx="{(i%cols)*10+5}" cy="{(i//cols)*10+5}" r="3.6"{X if i < red else ""}/>' for i in range(n))
        return f'<svg viewBox="0 0 {cols*10} {rows*10}" aria-hidden="true">{d}</svg>'
    a = tipattrs("The China shock", "about 2.4 million jobs, roughly 2001 to 2011", "About 1 million were factory jobs. The rest were jobs that depended on them: suppliers, shops, services.")
    b = tipattrs("Two kinds of desk work", "about 30.2 million jobs in 2025", "18.8 million in office and administrative support, 11.4 million in business and financial operations. Lawyers, programmers, managers and salespeople aren't counted here.")
    return f'''<figure class="fig" id="size">
<p class="fig-title">What we lived through, and what's exposed</p>
<p class="fig-sub">Each dot is 100,000 American jobs. <span class="hint">Hover or tap either one.</span></p>
<button type="button" class="szb tipon" {a}><b>Jobs lost in the China shock</b><span>2.4 million</span>{grid(24,24,30)}</button>
<button type="button" class="szb tipon" {b}><b>Jobs in just two kinds of desk work</b><span>30.2 million. The red dots are one in ten, about 3 million.</span>{grid(302,30,30)}</button>
<figcaption>Exposed doesn't mean lost. This compares sizes, and it isn't a forecast. Sources: <a href="https://news.mit.edu/2021/david-autor-china-shock-persists-1206">MIT</a> for the China shock, <a href="https://www.bls.gov/emp/tables/emp-by-major-occupational-group.htm">Bureau of Labor Statistics</a> for jobs in 2025 and the 2035 forecast.</figcaption>
</figure>'''

# (title, then label, then when, now label, now when, then value, now value, tip, source name, url)
ONCE = [
 ("Longest task it finishes alone","7 minutes","May 2024","40 hours","Nov 2026",7,2400,"At least half the time. It's been doubling about every three and a half months.","METR","https://metr.org/blog/2026-11-20-q4-2026-capability-update/"),
 ("Paid projects it does as well as a professional","2.5%","Oct 2025","41%","Nov 2026",2.5,41.3,"240 real projects that clients paid people to do.","Remote Labor Index","https://labs.scale.com/leaderboard/rli"),
 ("Banking, consulting and law tasks it gets right the first time","24%*","Jan 2026","84%","Oct 2026",24,84.2,"Tasks written by people who do these jobs, about two hours of work each. *January used an earlier version of the test, so don't read this as an exact before-and-after.","Mercor APEX-Agents","https://benchlm.ai/benchmarks/apex-agents"),
 ("People using ChatGPT every week","100 million","Nov 2023","1.2 billion","Dec 2026",100,1200,"OpenAI's own count. About one in seven people on Earth.","OpenAI, via Vidern","https://vidern.com/blog/chatgpt-usage-statistics"),
 ("Anthropic's sales, yearly pace","$9 billion","End of 2025","$81 billion","Oct 2026",9,81,"One AI company, in ten months. OpenAI's stalled near $50 billion this fall.","Company filing, via Yahoo Finance","https://finance.yahoo.com/markets/stocks/articles/openai-stalled-near-50-billion-123812026.html"),
 ("What four tech giants spend building, per quarter","$97 billion","Fall 2025","$202 billion","Fall 2026",97.3,201.9,"Amazon, Alphabet, Microsoft and Meta. Mostly data centers and chips.","Company filings, via Movertape","https://movertape.com/news/big-tech-capex-free-cash-flow-q3-2026"),
 ("Nvidia's data center sales, per quarter","$3.8 billion","Fall 2022","$108 billion","Fall 2026",3.8,107.6,"The chips AI runs on. The first number is from right before ChatGPT came out.","Nvidia results","https://www.jonpeddie.com/news/nvidia-third-quarter-revenue-doubles-to-115-8-billion/"),
 ("Entry-level share of postings, in the jobs most exposed to AI","29%","2021","10%","2026",29,10,"This one goes down. AI isn't the only possible reason: companies overhired in 2021, and interest rates went up.","Indeed data, via KEYT","https://keyt.com/stacker-jobs/2026/11/18/employers-are-posting-more-professional-jobs-but-hiring-fewer-people/"),
]
ALSO = {
 "Mercor APEX-Agents":("the January paper","https://arxiv.org/html/2601.14242v1"),
 "Company filing, via Yahoo Finance":("Bloomberg","https://www.bloomberg.com/news/articles/2026-04-06/broadcom-confirms-deal-to-ship-google-tpu-chips-to-anthropic"),
 "Nvidia results":("Nvidia, 2022","https://nvidianews.nvidia.com/_gallery/download_pdf/6375547aed6ae56472b6805c/"),
}
def once():
    t=""
    for n,a,aw,b,bw,x,y,tip,src,u in ONCE:
        m=100 if b.endswith('%') else max(x,y); dn=y<x
        t+=(f'<button type="button" class="oc tipon{" dn" if dn else ""}" {tipattrs(n, f"{a.rstrip("*")} ({aw}) to {b} ({bw})", tip)}><b>{e(n)}</b>'
            f'<span class="ow">{e(aw)}: {e(a)}</span><i class="ob"><u style="width:{max(.6,100*x/m):.2f}%"></u></i>'
            f'<strong>{e(b)}</strong><i class="ob on"><u style="width:{100*y/m:.2f}%"></u></i></button>')
    rows=[(e(n),f"{e(a)}, {e(aw)}",f"{e(b)}, {e(bw)}",link(src,u)+(' and '+link(*ALSO[src]) if src in ALSO else '')) for n,a,aw,b,bw,x,y,tip,src,u in ONCE]
    return ('<div class="fig um-once"><h3>Everything at once</h3><p class="hint">Gray is then, black is now. Percentages are drawn out of 100. Hover or tap for the details.</p>'
        f'<div class="ocs">{t}</div>'
        '<p class="note">*January\'s score is from an earlier version of that test, so the jump isn\'t exact.</p>'
        '<details class="deeper"><summary>Go deeper: where these come from, and what the video got wrong</summary><div class="deeper-body">'
        + table(["What","Then","Now","Source"],rows) +
        '<p><b>What to watch out for.</b> The video stretched every line to fill its own chart, so everything looked equally steep. It started the banking and law score at 4.4%, which I couldn\'t confirm, so I used the best score published in January. And charts like these get picked because they go up. Robots, website names and video game releases were in there too.</p>'
        '<p>Some of these can\'t keep climbing. A test score stops at 100%. Spending stops when the money does. A steep line tells you how fast something moved, not how far it will go.</p></div></details></div>')

CSS = '''
.um-once .note{margin-top:18px}
.ocs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px 22px;margin-top:18px}
.fig .oc{display:flex;flex-direction:column;border-top:1px solid var(--strong);padding-top:10px}
.oc b{font-size:16px;line-height:1.25;font-weight:600;min-height:5em}
.oc .ow{font-family:var(--mono);font-size:12px;color:var(--mute);margin-top:auto}
.oc strong{font-family:var(--display);font-weight:800;font-size:32px;line-height:1.05;margin-top:10px;white-space:nowrap}
.ob{display:block;width:100%;margin-top:5px} .ob u{display:block;height:9px;background:var(--mute);border-radius:0 2px 2px 0} .ob.on u{height:14px;background:var(--ink)}
.oc.dn{border-top:3px solid var(--s3);padding-top:8px} .oc.dn strong{color:var(--s3)} .oc.dn .ob.on u{background:var(--s3)}
@media (max-width:760px){.ocs{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 18px} .oc strong{font-size:26px} .oc b{font-size:15px;overflow-wrap:break-word}}
.szb{display:block;width:100%;margin-top:20px!important}
.szb b{display:block;font-size:17px;line-height:1.25;font-weight:600}
.szb span{display:block;font-family:var(--mono);font-size:12.5px;color:var(--mute);margin:2px 0 8px}
.szb svg{display:block;width:100%}
.szb circle{fill:var(--strong)} .szb circle.x{fill:var(--s3)}
:where(.fig button){font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;text-align:left;cursor:pointer}
.fig .tipon:focus-visible{outline:2px solid var(--s1);outline-offset:3px}
.fig-part{font-family:var(--mono);font-size:12.5px;color:var(--soft);margin:22px 0 10px;line-height:1.45}
.fig .hint{color:var(--ink)}
.fig details.deeper{margin-top:14px}
.fig table{font-size:14px}
.hcs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px 26px;margin-top:16px;align-items:start}
.hc{display:block;transition:opacity .15s}
.hc svg{display:block;width:100%;margin-bottom:8px}
.hc circle{fill:var(--strong)}
.hc circle.x{fill:var(--s3)}
.hc b{display:block;font-size:16px;line-height:1.2;font-weight:600}
.hc span{font-family:var(--mono);font-size:12px;color:var(--mute)}
.hc strong{color:var(--ink);font-weight:500}
@media (hover:hover){.hcs:hover .hc:not(:hover){opacity:.4}}
.lanes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:14px}
.lane>p{font-family:var(--mono);font-size:12px;line-height:1.35;margin:0;padding-top:8px;border-top:4px solid var(--mute);min-height:44px}
.lane.down>p{border-color:var(--s3)} .lane.up>p{border-color:var(--s1)}
.say{display:block;width:100%;padding:10px 0;border-top:1px solid var(--line)}
.say b{display:block;font-size:16px;font-weight:600}
.say span{display:block;font-size:15px;line-height:1.35;color:var(--soft)}
.say:hover b,.tbar:hover span,.sch:hover>span{text-decoration:underline;text-underline-offset:3px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.stack{display:flex;gap:2px}
.stack button{min-width:0;border-top:18px solid var(--strong);padding-top:6px}
.stack .up{border-color:var(--s1)} .stack .down{border-color:var(--s3)}
.stack b,.stack span{display:block;font-family:var(--mono);font-size:12px;line-height:1.35}
.stack b{font-size:15px;font-weight:500}
.stack span{color:var(--mute)}
.tbar{display:grid!important;grid-template-columns:118px 1fr 36px;gap:8px;align-items:center;width:100%;padding:4px 0!important;font-family:var(--mono);font-size:12px;line-height:1.3}
.tbar i,.sch i{display:block;position:relative}
.tbar u{display:block;height:14px;background:var(--mute);border-radius:0 3px 3px 0}
.tbar.hot u{background:var(--s3)}
.tbar b{font-weight:500}
.sch,.yrs{display:grid!important;grid-template-columns:138px 1fr;gap:10px;align-items:center;width:100%;font-family:var(--mono);font-size:12px}
.sch{padding:3px 0!important}
.sch i{height:22px}
.sch u{font-style:normal;position:absolute;top:0;height:22px;line-height:22px;padding-left:8px;box-sizing:border-box;background:var(--s3);color:#fff;text-decoration:none;border-radius:3px}
.yrs i{position:relative;height:20px;border-top:1px solid var(--strong);font-style:normal}
.yrs i span{position:absolute;top:3px;color:var(--mute);border-left:1px solid var(--strong);padding-left:4px}
#tip{position:fixed;z-index:50;width:290px;max-width:calc(100vw - 24px);box-sizing:border-box;background:var(--box);color:var(--box-ink);padding:12px 14px;border-radius:6px;pointer-events:none;box-shadow:0 6px 24px rgba(0,0,0,.28)}
#tip[hidden]{display:none}
#tip b{display:block;font-family:var(--display);font-size:17px;line-height:1.2}
#tip em{display:block;font-style:normal;font-family:var(--mono);font-size:12px;margin:3px 0 7px}
#tip span{display:block;font-size:15px;line-height:1.4}
@media (max-width:640px){
.hcs{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 16px}
.hc b{font-size:14.5px;overflow-wrap:anywhere} .hc span{font-size:11px}
.lanes,.two{grid-template-columns:1fr;gap:14px}
.lane>p{min-height:0;padding-bottom:8px}
.two{gap:0}
.sch,.yrs{grid-template-columns:96px 1fr}
#tip{left:12px!important;right:12px;top:auto!important;bottom:12px;width:auto}
}
'''
JS = '''
(function(){
var t=document.createElement('div');t.id='tip';t.setAttribute('role','tooltip');t.hidden=true;
var h=document.createElement('b'),s=document.createElement('em'),b=document.createElement('span');
t.append(h,s,b);document.body.appendChild(t);
var cur=null,all=document.querySelectorAll('.tipon');
function show(el,x,y){
 h.textContent=el.dataset.h;s.textContent=el.dataset.s;b.textContent=el.dataset.b;t.hidden=false;
 if(cur&&cur!==el)cur.removeAttribute('aria-describedby');
 cur=el;el.setAttribute('aria-describedby','tip');
 if(x==null){var r=el.getBoundingClientRect();x=r.left+r.width/2;y=r.bottom}
 var w=t.offsetWidth,H=t.offsetHeight,L=x+16,T=y+16;
 if(L+w>innerWidth-12)L=Math.max(12,x-w-16);
 if(T+H>innerHeight-12)T=Math.max(12,y-H-16);
 t.style.left=L+'px';t.style.top=T+'px';
}
function hide(){t.hidden=true;if(cur)cur.removeAttribute('aria-describedby');cur=null}
all.forEach(function(el){
 el.addEventListener('pointermove',function(e){if(e.pointerType==='mouse')show(el,e.clientX,e.clientY)});
 el.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse')hide()});
 el.addEventListener('focus',function(){if(el.matches(':focus-visible'))show(el)});
 el.addEventListener('blur',hide);
 el.addEventListener('click',function(e){show(el,e.clientX||null,e.clientY)});
});
document.addEventListener('click',function(e){if(!e.target.closest('.tipon'))hide()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')hide()});
})();
'''
