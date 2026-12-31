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
    # BLS 2025, thousands: management, business/finance, computing, engineering, legal, office support
    desks=(13683.4+11368.5+5493.6+2690.0+1445.7+18792.7)/1000
    top=desks/3
    rows=[("The China shock","2.4 million",2.4,"What actually happened, 2001 to 2011",0),
          ("If 1 in 20 desk jobs went","2.7 million",desks/20,"Already bigger",1),
          ("If 1 in 10 went","5.3 million",desks/10,"More than twice as big",1),
          ("If 1 in 3 went","17.8 million",top,"More than seven times as big",1)]
    out="".join(f'<div class="szr{" hot" if h else ""}"><b>{e(l)}</b><i><u style="width:{100*v/top:.1f}%"></u></i><strong>{e(n)}</strong><small>{e(t)}</small></div>' for l,n,v,t,h in rows)
    return f'''<figure class="fig" id="size">
<p class="fig-title">How little it would take to be bigger than the China shock</p>
<p class="fig-sub">There are about 53.5 million desk jobs in America: managers, business and finance, office support, computing, engineering and law.</p>
{out}
<figcaption>The gray bar happened. The red ones are what-ifs, not forecasts. Not every one of the 53.5 million sits at a desk all day. Teachers, nurses and salespeople aren't counted. Sources: <a href="https://news.mit.edu/2021/david-autor-china-shock-persists-1206">MIT</a>, <a href="https://www.bls.gov/emp/tables/emp-by-major-occupational-group.htm">Bureau of Labor Statistics</a>, 2025, added up by me.</figcaption>
</figure>'''

# (label, then, then_when, now, now_when, x, y, note, [(source, url)])
def R(l,a,aw,b,bw,x,y,note,*src): return (l,a,aw,b,bw,x,y,note,src)
_M=("METR","https://metr.org/blog/2026-11-20-q4-2026-capability-update/")
_LL=("LLM.co, from Epoch and ARC Prize data","https://llm.co/statistics/llm-benchmark-rankings")
_GH=("GitHub Octoverse","https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/")
GROUPS=[
("The first job",[
 R("Entry-level share of job ads, in the jobs most exposed to AI","29%","2021","10%","2026",29,10,"Counts only ads that list a yearly salary. AI isn't the only possible reason: companies overhired in 2021, and interest rates went up.",("Indeed Hiring Lab","https://hiringlab.indeed.com/2026/09/17/ai-exposure-isnt-squeezing-advertised-pay-in-the-us-its-boosting-it/")),
]),
("What it can do",[
 R("Longest task it finishes at least half the time","7 minutes","May 2024","40 hours","Nov 2026",7,2400,"It's been doubling about every three and a half months. The error bars at the top end are very wide. The newest point comes from a harder set of tests, because AI outgrew the old one.",_M),
 R("Longest task it finishes 4 times out of 5","1.3 minutes","May 2024","3 hours","Apr 2026",1.3,186,"The stricter version of the same test. METR publishes these as a chart and a data file.",("METR","https://metr.org/time-horizons/"),("The values as a table, Just a Parrot","https://www.justaparrot.com/e/metr-frontier-2026-saturation/")),
 R("Paid projects it does as well as a professional","2.5%","Oct 2025","41%","Nov 2026",2.5,41,"240 real projects that clients paid people to do. The score jumped twice, when new models came out.",("Remote Labor Index","https://labs.scale.com/leaderboard/rli"),("Score history","https://maccus.fr/en/remote-labor-index/")),
 R("Banking, consulting and law tasks it gets right the first time","24%","Jan 2026","69%","Sep 2026",24,68.6,"The test got a new, stricter version in between, so the jump isn't exact. Newer models score higher. The company that runs it also sells training data to AI labs.",("January paper","https://arxiv.org/html/2601.14242v1"),("Mercor, September","https://mercor.com/blog/introducing-apex-agents-1-1/")),
 R("Tasks on a real computer it completes","12%","Early 2025","66%","Early 2026",12,66.3,"People score about 72% on the same test.",("Stanford AI Index 2026","https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf")),
 R("Research-level math problems the best AI solves","Over 30%","Early 2026","98%","Sep 2026",30,97.6,"The newer score is OpenAI's own. The test was corrected in June 2026. OpenAI also paid for the test and can see part of it.",("IEEE Spectrum","https://spectrum.ieee.org/ai-math-benchmarks?type=AI"),("36Kr on the September score","https://eu.36kr.com/en/p/3978639480617733"),("Epoch AI, on the test","https://epoch.ai/benchmarks/frontiermath-tier-4/")),
 R("Puzzles built to stump AI, best score in the yearly contest","24%","2025","91%","2026",24.03,91.25,"Hidden puzzles, with a limit on computing power and no internet.",("ARC Prize 2025 report","https://arxiv.org/html/2601.10904"),("ARC Prize 2026 results","https://arcprize.org/competitions/2026")),
 R("Cost to get a PhD-level science question, at the same score","30 cents","Jan 2025","0.04 cents","2026",.30,.0004,"About 725 times cheaper in under 18 months.",("Epoch AI","https://epoch.ai/publications/the-plunging-price-of-thought")),
]),
("Who's using it",[
 R("People using ChatGPT every week","100 million","Nov 2023","1.2 billion","Sep 2026",100,1200,"OpenAI's own counts, announced over time.",("OpenAI's report, via Siasat","https://www.siasat.com/india-chatgpts-largest-market-by-weekly-users-openai-3605761/amp/"),("TechCrunch, 900 million","https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users"),("Business Insider, the dates through 2025","https://www.aol.com/articles/sam-altman-touts-chatgpts-800-091502060.html"),("TNW, one billion","https://thenextweb.com/news/chatgpt-1-billion-weekly-active-users-openai-target")),
 R("Words Google's AI handles a month (tokens)","9.7 trillion","May 2024","3.2 quadrillion","May 2026",9.7,3200,"A token is a piece of a word. About 330 times more in two years. Longer AI answers push this up, not just more use.",("Google","https://blog.google/innovation-and-ai/sundar-pichai-io-2026/"),("Google, the 2025 numbers","https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/")),
 R("European companies using AI","8%","2021","33%","2026",7.7,33,"Germany is at 37% and Spain at 33%.",("Eurostat","https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2"),("Euronews","https://euronews.com/2026/12/19/ai-use-by-european-businesses-is-growing-fast-which-countries-lead-and-what-do-firms-use-i")),
 R("Times programmers pushed code to GitHub in a year","5.2 billion","2024","17.9 billion","2026",5.2,17.9,"GitHub says AI agents now start over 40% of proposed changes.",_GH),
 R("Robot taxi rides per week, Waymo","50,000","May 2024","500,000","Mar 2026",50,500,"Paid rides with no driver.",("TechCrunch, 2026","https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/"),("TechCrunch, 2025","https://techcrunch.com/2025/02/27/waymo-has-doubled-its-weekly-robotaxi-rides-in-less-than-a-year/"),("All the dates, FutureSearch","https://futuresearch.ai/fact-sheets/waymo/")),
]),
("The money",[
 R("Anthropic's sales, yearly pace","$1 billion","Start of 2025","$81 billion","Oct 2026",1,81,"A run rate is a recent month stretched over a year, not money already collected.",("Anthropic, February 2026","https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation"),("247 Wall St, from the SEC filing","https://247wallst.com/investing/2026/11/11/anthropic-says-its-revenue-run-rate-jumped-to-an-81-billion-run-rate/"),("Dates in between","https://valueaddvc.com/blog/anthropic-revenue-run-rate-how-it-passed-openai")),
 R("OpenAI's sales, yearly pace","$13 billion","Aug 2025","$50 billion","Nov 2026",13,50,"It has been stuck around $50 billion for two months.",("Epoch AI, $13 billion","https://epoch.ai/data-insights/openai-revenue"),("Reuters, $20 billion","https://finance.yahoo.com/news/openai-cfo-says-annualized-revenue-173519097.html"),("RTE, $25 billion","https://rte.ie/news/business/2026/0305/1561832-openai-tops-25-billion-in-annualised-revenue-report/"),("Semafor, $40 billion","https://semafor.com/article/08/14/2026/openai-revenue-set-to-top-40-billion"),("Reuters, via Yahoo","https://finance.yahoo.com/news/exclusive-anthropic-aims-nearly-triple-170234463.html"),("Yahoo Finance","https://finance.yahoo.com/markets/stocks/articles/openai-stalled-near-50-billion-123812026.html")),
 R("What five tech giants spend building, per quarter","$38 billion","Spring 2022","$230 billion","Fall 2026",38.4,230.4,"Amazon, Alphabet, Microsoft, Meta and Oracle, from their cash flow statements. Not all of it is for AI.",("DataHub, four of the five, from filings","https://datahub.io/core/bigtech-capex"),("All five by quarter, FourWeekMBA","https://fourweekmba.com/ai-capex-tracker/")),
 R("Share of startup investment going to AI","30%","2022","61%","2025",30,61,"Worldwide venture money.",("OECD","https://www.oecd.org/en/about/news/announcements/2026/02/ai-firms-capture-61-percent-of-global-venture-capital-in-2025.html")),
 R("Largest single funding round","","","$122 billion","Early 2026",0,0,"Raised by OpenAI.",("Crunchbase","https://news.crunchbase.com/venture/capital-concentrated-ai-global-q1-2026/")),
]),
("Chips, power and machines",[
 R("Nvidia's data center sales, per quarter","$3.8 billion","Fall 2022","$108 billion","Fall 2026",3.8,107.6,"The chips AI runs on. The first number is from right before ChatGPT came out.",("Nvidia, by quarter","https://s201.q4cdn.com/141608511/files/doc_financials/2027/Q327/Rev-by-Mkt-Qtrly-Trend-Q327.pdf"),("Nvidia, 2022","https://nvidianews.nvidia.com/_gallery/download_pdf/6375547aed6ae56472b6805c/"),("Jon Peddie, 2026","https://www.jonpeddie.com/news/nvidia-third-quarter-revenue-doubles-to-115-8-billion/")),
 R("Nvidia's sales per employee","","","$5.1 million","Fiscal 2026",0,0,"$215.9 billion in sales, divided by about 42,000 people.",("Nvidia's annual report","https://fortune.com/company-assets/1936/quartr/annual-report-10-k-4ccfc-2026-02-25-09-13-43.pdf"),("Nvidia results","https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026")),
 R("Computer chips sold worldwide, per month","$73 billion","Oct 2025","$183 billion","Oct 2026",73.1,182.7,"Part of this is higher prices, mostly for memory.",("Semiconductor Industry Association","https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/")),
 R("Sales at TSMC, which makes most AI chips, per quarter","$34 billion","End of 2025","$47 billion","Fall 2026",33.7,46.7,"Based in Taiwan.",("TSMC, 2025","https://www.sec.gov/Archives/edgar/data/1046179/000104617926000008/a4q25e_withguidancexfinal.htm"),("TSMC, 2026","https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm")),
 R("US data center construction, yearly pace","$9.7 billion","Oct 2021","$105 billion","Oct 2026",9.7,105.2,"Census Bureau figures. October 2022 is missing.",("Census data, via Bloomberg","https://news.bgov.com/esg/us-construction-spending-on-data-centers-eclipses-100-billion"),("Census data, via Anadolu","https://aa.com.tr/en/economy/explainer-why-us-data-center-spending-has-surged-nearly-11-fold-in-5-years/4166976"),("October 2024","https://fourweekmba.com/ai-us-data-center-construction-hits-a-record-105-2b-pace/")),
 R("Electricity used by all data centers, per year","415 TWh","2024","485 TWh","2025",415,485,"All data centers, not only AI.",("IEA, 2024","https://www.iea.org/reports/energy-and-ai/energy-demand-from-aI"),("IEA, 2025","https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary")),
 R("Power capacity at the big AI data centers tracked","","","16.5 GW","Dec 2026",0,0,"101 sites.",("Epoch AI","https://epoch.ai/data/ai-data-centers")),
 R("AI computing power sold each quarter, growth","","","2.5x a year","Since 2024",0,0,"",("Epoch AI","https://epoch.ai/topics/chips")),
 R("Computing power used to train the biggest language models, growth","","","5x a year","Since 2020",0,0,"",("Epoch AI","https://epoch.ai/trends")),
 R("Robots working in factories","Under 2.5 million","2018","5.1 million","2025",2.5,5.08,"Not all of this is AI.",("International Federation of Robotics","https://ifr.org/ifr-press-releases/news/robotics-market-value")),
]),
("Everything else that's moving",[
 R("Research papers posted to arXiv in a month","9,900","Sep 2016","42,000","Oct 2026",9869,42152,"The site started limiting how many one person can submit.",("arXiv's own counts","https://arxiv.org/show_monthly_submissions"),("DataHub, from arXiv","https://datahub.io/core/arxiv-submissions")),
 R("Papers sent to NeurIPS, a top AI conference","9,100","2021","30,700","2026",9122,30709,"",("arXiv paper","https://arxiv.org/pdf/2611.01076")),
 R("Notable AI models from China in a year","15","2023","35","2025",15,35,"The US had 59 in 2025.",("AI Index 2024","https://hai.stanford.edu/assets/files/hai_ai-index-report-2024_chapter1.pdf"),("AI Index 2026","https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf")),
 R("AI medical devices the FDA cleared in a year","","","258","2025",0,0,"",("Stanford AI Index 2026","https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf")),
]),
]
SERIES={'Longest task it finishes at least half the time': [(2024.37, 7), (2024.7, 20), (2024.93, 39), (2025.29, 120), (2025.6, 203), (2025.9, 293), (2026.1, 719), (2026.27, 1020), (2026.88, 2400)], 'Longest task it finishes 4 times out of 5': [(2024.37, 1.3), (2024.7, 4.4), (2024.93, 7.1), (2025.29, 30), (2025.6, 38), (2025.9, 49), (2026.1, 70), (2026.27, 186)], 'Paid projects it does as well as a professional': [(2025.82, 2.5), (2025.9, 3.8), (2026.53, 16.1), (2026.79, 21.25), (2026.86, 41.25)], 'People using ChatGPT every week': [(2023.85, 100), (2024.66, 200), (2024.93, 300), (2025.13, 400), (2025.6, 700), (2025.77, 800), (2026.16, 900), (2026.66, 1000), (2026.75, 1200)], "Words Google's AI handles a month (tokens)": [(2024.3, 9.7), (2025.38, 480), (2025.55, 980), (2025.8, 1300), (2026.38, 3200)], 'European companies using AI': [(2021, 7.7), (2023, 8.1), (2024, 13.5), (2025, 20), (2026, 33)], 'Robot taxi rides per week, Waymo': [(2024.36, 50), (2024.64, 100), (2024.83, 150), (2025.16, 200), (2025.31, 250), (2026.09, 400), (2026.23, 500)], "Anthropic's sales, yearly pace": [(2025, 1), (2025.62, 5), (2026, 9), (2026.12, 14), (2026.27, 30), (2026.41, 47), (2026.58, 65), (2026.83, 81)], "OpenAI's sales, yearly pace": [(2025.6, 13), (2026, 20), (2026.12, 25), (2026.58, 40), (2026.87, 50)], 'What five tech giants spend building, per quarter': [(2022.5, 38.4), (2022.75, 41.0), (2023.0, 41.7), (2023.25, 36.6), (2023.5, 35.3), (2023.75, 38.3), (2024.0, 44.0), (2024.25, 46.0), (2024.5, 55.6), (2024.75, 61.2), (2025.0, 76.3), (2025.25, 77.8), (2025.5, 97.3), (2025.75, 105.8), (2026.0, 130.7), (2026.25, 148.4), (2026.5, 181.5), (2026.75, 230.4)], "Nvidia's data center sales, per quarter": [(2022.82, 3.8), (2024.32, 22.563), (2024.57, 26.272), (2024.82, 30.771), (2025.07, 35.58), (2025.32, 39.112), (2025.57, 41.096), (2025.82, 51.215), (2026.07, 62.314), (2026.32, 75.246), (2026.57, 89.023), (2026.82, 107.61)], 'US data center construction, yearly pace': [(2021.8, 9.7), (2023.8, 23.7), (2024.8, 40.0), (2025.8, 54.3), (2026.8, 105.2)]}
def mult(x,y):
    k=y/x
    return (f"{k:.1f}".rstrip("0").rstrip(".") if k<10 else f"{round(k,-1) if k>=100 else round(k):.0f}")+"x"
def tile(row, red=False):
    l,a,aw,b,bw,x,y,note,src=row
    s=SERIES.get(l) or ([(0,x),(1,y)] if red else None)
    svg=""
    if s:
        t0,t1,m=s[0][0],s[-1][0],max(v for _,v in s)
        P=[(5+230*(t-t0)/(t1-t0),104-96*v/m) for t,v in s]
        L="L".join(f"{p:.1f} {q:.1f}" for p,q in P)
        svg=(f'<svg viewBox="0 0 240 108"{' preserveAspectRatio="none"' if red else ""} aria-hidden="true"><path class="ar" d="M{L}L235 104L5 104Z"/><path class="ln" d="M{L}"/>'
             +"".join(f'<circle cx="{p:.1f}" cy="{q:.1f}" r="{3.4 if len(P)<12 else 2.4}"/>' for p,q in ([] if red else P))+'</svg>')
    chip="down 65%" if red else "725x cheaper" if l.startswith("Cost") else mult(x,y) if x and y else ""
    then=f'<span><b>{e(a)}</b><small>{e(aw)}</small></span>' if a else ''
    now=f'<span class="nw"><strong>{e(b)}</strong><small>{e(bw)}</small></span>'
    links=" · ".join(link(n,u) for n,u in src)
    hov=f'<span class="sgh" aria-hidden="true">{e(note)}</span>' if note else ''
    k="dn" if red else "cv" if s else "pl"
    return (f'<details class="wt {k}"><summary><span class="wl">{e(l)}</span>'+(f'<em class="ch">{chip}</em>' if chip else '')+
            (f'<span class="wc">{svg}</span>' if svg else '')+f'<span class="wv">{then}{now}</span>{hov}</summary>'
            f'<p>{e(note)+" " if note else ""}<em>Source: {links}</em></p></details>')
def once():
    rows=[x for _,g in GROUPS for x in g]; first=GROUPS[0][1][0]
    cv=[x for x in rows if x[0] in SERIES]; pl=[x for x in rows if x[0] not in SERIES and x is not first]
    assert len(cv)==len(SERIES)==12 and len(cv)+len(pl)+1==len(rows)
    return (f'<div class="fig um-once"><h3>{len(rows)} things that are moving, on one page</h3>'
            '<p class="wh">Every dot is a real reported number, and nothing is smoothed. The bottom of every chart is zero. Hover for the catch. Click for the source.</p>'
            '<p class="wh stp4">These aren\'t one big curve. Being <b>able</b> to do a task, being <b>used</b> for it, <b>replacing</b> somebody, and that person <b>staying</b> out of work are four different steps. The first two are the ones moving this fast.</p>'
            '<h4>Look at the shape of these.</h4><div class="wg w3">'+"".join(map(tile,cv))+'</div>'
            '<h4>And everywhere else you look.</h4><div class="wg">'+"".join(map(tile,pl))+'</div>'
            '<h4>And one thing is shrinking.</h4><div class="wg">'+tile(first,True)+'</div>'
            '<p class="note">The red chart has two points, 2021 and 2026. The boxes without charts are ones where I couldn\'t find enough history to draw one honestly. Charts like these get picked because they\'re moving. They show how fast something moved, not how far it will go.</p></div>')

CSS = '''
.um-once{width:min(1060px,calc(100vw - 48px));margin-left:50%;transform:translateX(-50%)}
.wh{font-family:var(--mono);font-size:13px;color:var(--mute);margin:6px 0 0}
.wh.stp4{font-family:var(--body);font-size:17px;line-height:1.45;color:var(--soft);max-width:720px;margin-top:14px}
.um-once h4{font-family:var(--display);font-weight:800;font-size:24px;line-height:1.2;margin:34px 0 12px}
.wg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;align-items:start}
.wg.w3{grid-template-columns:repeat(3,minmax(0,1fr))}
.um-once .wt{margin:0;border:1px solid var(--line);border-radius:6px;min-width:0}
.wt>summary{position:relative;list-style:none;cursor:pointer;display:flex;flex-direction:column;min-height:186px;box-sizing:border-box;padding:12px;color:var(--ink);font-family:inherit;font-size:inherit}
.wt>summary::-webkit-details-marker{display:none} .wt>summary::before{content:none!important}
.wt>summary:hover{background:rgba(128,110,90,.12)} .wt>summary:focus-visible{outline:2px solid var(--s1)}
.wl{font-size:15px;line-height:1.25;min-height:57px}
.wc{display:block;margin:4px 0 8px} .wc svg{display:block;width:100%;height:auto}
.wc .ar{fill:var(--ink);opacity:.12} .wc .ln{fill:none;stroke:var(--ink);stroke-width:2.6;stroke-linejoin:round} .wc circle{fill:var(--ink)}
.ch{display:block;font-family:var(--display);font-style:normal;font-size:24px;font-weight:800;line-height:1.1;color:var(--ink)}
.wv{display:flex;justify-content:space-between;align-items:flex-end;gap:8px;margin-top:auto}
.wv b,.wv strong,.wv small{display:block}
.wv b{font-family:var(--mono);font-weight:400;font-size:12px;line-height:1.2;color:var(--soft)}
.wv strong{font-family:var(--display);font-weight:800;font-size:18px;line-height:1.05}
.wv small{font-family:var(--mono);font-size:10.5px;color:var(--mute);margin-top:3px} .nw{text-align:right}
.wt.cv .wl{min-height:0;font-size:16px;margin-bottom:6px}
.wt.pl>summary{min-height:142px} .wt.pl .wl{font-size:14.5px;min-height:40px;margin-bottom:6px} .wt.pl .ch{font-size:20px} .wt.pl .nw:only-child{text-align:left} .wt.pl .nw:only-child strong{font-size:23px}
.um-once .wt.dn{grid-column:1/-1;border:2px solid var(--s3)} .wt.dn .wl{font-size:20px;min-height:0;font-weight:600} .wt.dn .wc svg{height:150px} .wt.dn svg{overflow:visible}
.wt.dn .ar,.wt.dn circle{fill:var(--s3)} .wt.dn .ln{stroke:var(--s3);stroke-width:5;vector-effect:non-scaling-stroke} .wt.dn strong,.wt.dn .ch{color:var(--s3)} .wt.dn strong{font-size:38px} .wt.dn b{font-size:20px} .wt.dn .ch{font-size:34px}
.wt>p{margin:0;padding:0 12px 12px;font-size:14px;line-height:1.4} .wt>p em{display:block;font-style:normal;font-family:var(--mono);font-size:11.5px;color:var(--mute);margin-top:4px;overflow-wrap:anywhere}
@media (hover:hover){.wt:not([open])>summary:hover .sgh{display:block}}
@media (max-width:900px){.wg{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.wt>summary{padding:10px}.pl .wv{flex-direction:column;align-items:flex-start;gap:4px}.pl .nw{text-align:left}.wt.pl .wl{min-height:54px}}
@media (max-width:640px){.wg.w3{grid-template-columns:1fr}}
@media (max-width:640px){.um-once{width:calc(100vw - 32px)}}
.szr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;align-items:center;margin-top:18px}
.szr>b{grid-column:1/-1;font-size:17px;line-height:1.25;font-weight:600}
.szr i{display:block} .szr u{display:block;height:30px;background:var(--mute);border-radius:0 3px 3px 0}
.szr.hot u{background:var(--s3)}
.szr strong{font-family:var(--display);font-weight:800;font-size:21px;min-width:104px;text-align:right}
.szr small{grid-column:1/-1;font-family:var(--mono);font-size:12.5px;color:var(--mute)}
.um-once .note{margin-top:18px}
.sghead,.sg>summary{display:grid;grid-template-columns:minmax(0,1fr) 132px 148px 110px;gap:14px;align-items:center}
.sghead{font-family:var(--mono);font-size:12px;color:var(--mute);margin-top:14px}
.sgg{margin-top:14px}
.sgg>summary{cursor:pointer;font-family:var(--display);font-weight:800;font-size:19px;padding:8px 0;border-bottom:2px solid var(--ink)}
.sgg>summary small{font-family:var(--mono);font-weight:400;font-size:12px;color:var(--mute)}
.sg{border-bottom:1px solid var(--line)}
.sg>summary{position:relative;cursor:pointer;list-style:none;padding:9px 4px}
.sg>summary::-webkit-details-marker{display:none}
.sg>summary:hover{background:rgba(128,110,90,.12)}
.sg>summary:focus-visible{outline:2px solid var(--s1)}
.sg>summary{color:var(--ink);font-family:inherit;font-size:inherit}
.sgl{font-family:var(--display);font-size:15.5px;line-height:1.25;color:var(--ink)}
.sga b,.sgb b,.sga small,.sgb small{display:block;line-height:1.2}
.sga b{font-family:var(--mono);font-weight:400;font-size:13px;color:var(--soft)}
.sgb b{font-family:var(--display);font-weight:800;font-size:19px}
.sga small,.sgb small{font-family:var(--mono);font-size:11px;color:var(--mute)}
.sg .ob{margin-top:3px} .ob{display:block;width:100%} .ob u{display:block;height:6px;background:var(--mute);border-radius:0 2px 2px 0} .ob.on u{height:9px;background:var(--ink)}
.sg.dn .sgb b{color:var(--s3)} .sg.dn .ob.on u{background:var(--s3)}
.sgh{display:none;position:absolute;left:0;top:100%;z-index:30;max-width:320px;background:var(--box);color:var(--box-ink);font-size:14px;line-height:1.4;padding:10px 12px;border-radius:6px;box-shadow:0 6px 24px rgba(0,0,0,.28);pointer-events:none}
@media (hover:hover){.sg:not([open])>summary:hover .sgh{display:block}}
.sgx{margin:0;padding:0 4px 12px;font-size:14.5px;line-height:1.45}
.sgx em{font-style:normal;font-family:var(--mono);font-size:12px;color:var(--mute);overflow-wrap:anywhere}
@media (max-width:640px){
.sghead{display:none}
.sg>summary{grid-template-columns:1fr 1fr;gap:4px 12px}
.sgl,.sgv{grid-column:1/-1}
}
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
