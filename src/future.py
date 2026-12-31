# "Run it forward": four answers about AI -> a company, a street, a check against the past, and a short film.
# One engine (F_run) feeds everything. Fixed rules, no randomness. Assumptions are listed in the rules drawer.
from street import house, KIDS

SL = [  # key, question, min, max, step, default, today, tag, help
 ("can","How many paid projects will AI be able to do as well as a person?",40,95,5,70,41,"Today: 41%","It was <a href='https://labs.scale.com/leaderboard/rli'>2.5% in October 2025</a>. Your number is where it ends up around 2030."),
 ("use","How many businesses will be using AI by the end of 2030?",25,95,5,70,24.6,"Today: 24.6%","That's <a href='https://www.census.gov/data/experimental-data-products/business-trends-and-outlook-survey.html'>the Census count</a>, and it means any use at all in the past two weeks. Most of that is before companies roll out their own in-house systems, where teams of AI agents do the work."),
 ("dep","When a company cuts with AI, how much of the job does it really hand over?",20,100,5,60,None,"Nobody tracks this","Doing a task isn't the same as doing a job. Last winter the Census asked businesses where AI had taken over work from employees how much it took. Only <a href='https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-25R.pdf'>7% said a large number of tasks</a>."),
 ("cut","How many of them will use it to cut junior jobs, not to help juniors?",0,100,5,60,43,"Survey: 43%","That's the share of CEOs who <a href='https://www.oliverwyman.com/content/dam/ow/en/documents/2026/owf-ceo-agenda-report.pdf'>plan to cut junior roles</a>. A year earlier it was 17%. Plans aren't cuts, though: last winter, only <a href='https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-25R.pdf'>about 1 in 10</a> businesses using AI had it doing work an employee used to do."),
 ("new","For every 10 junior jobs AI takes, how many new ones will it create?",0,10,1,3,None,"Nobody knows","This is the real argument between optimists and pessimists. There's no good number for it yet."),
]

KIND={"can":"Starts from real data","use":"Starts from real data","cut":"Based on a survey","dep":"A guess","new":"A guess"}

def html():
    def row(k,q,a,b,st,d,now,t,h):
        tick = f'<u style="left:calc(8px + (100% - 16px) * {(max(now,a)-a)/(b-a):.3f})"></u>' if now is not None else ""
        return f'''<div class="fs"><label for="f-{k}">{q}</label><div class="fsr"><span class="trk"><input type="range" id="f-{k}" min="{a}" max="{b}" step="{st}" value="{d}">{tick}</span><output id="fo-{k}" for="f-{k}"></output></div><p><i class="{'g' if k in ('dep','new') else ''}">{KIND[k]}</i><i class="{'g' if now is None else ''}">{t}</i>{h}</p></div>'''
    s = "".join(row(*x) for x in SL)
    desks = ""
    for i in range(100):
        lv = "A manager's desk" if i<15 else "An experienced person's desk" if i<75 else "A first job"
        desks += f'<button type="button" tabindex="-1" class="dk tipon" id="dk{i}" data-h="{lv}" data-s="" data-b=""></button>' 
    dk = lambda a,b,l: f'<div class="dkl">{l}</div><div class="dks">{desks_slice(desks,a,b)}</div>'
    return f'''<div class="um-wide" id="street">
<h2 id="model">What if? Run the scenarios yourself</h2>
<p class="um-intro">Now you try it. Decide where these numbers go next, then watch what happens to one company and one street. <b>This is a scenario tool, not a forecast.</b> It can't tell you what 2030 looks like. It can show you how different 2030 looks when people make different choices with the same AI.</p>
<p class="um-intro runs"><span><b>2</b> things in it are measured.</span> <span><b>4</b> come from surveys and studies.</span> <span class="g"><b>6</b> are my own guesses.</span> They're all listed at the bottom.</p>
<div class="lab-panel">
<div class="how"><button type="button" id="f-tour">Show me how this works</button></div>
<div id="t-pick"><h3 class="fstp"><b>1</b>Pick a starting point</h3>
<div class="picks" id="f-picks">
<button type="button" data-p="70,70,60,20,8,0"><b>The hopeful one</b><span>AI gets much better, but most companies use it to help juniors instead of cutting them. New jobs show up.</span></button>
<button type="button" data-p="70,70,60,60,3,0"><b>The middle one</b><span>The exact same AI. But most companies use it to cut junior jobs, and only some new ones show up.</span></button>
<button type="button" data-p="90,90,80,70,1,1"><b>The one in this essay</b><span>Better AI, in almost every business. Seven in ten of them use it to cut junior jobs, very few new ones show up, and laid-off people spend less.</span></button>
<button type="button" data-p="95,95,95,85,0,1"><b>If nothing slows down</b><span>AI can do almost everything, almost every business uses it, most use it to cut, no new jobs show up, and spending drops too.</span></button>
</div>
<p class="pickn" id="f-pickn"></p></div>
<div class="fgrid">
<div class="fsl" id="t-sl"><h3 class="fstp"><b>2</b>Change any answer</h3>{s}<div class="fs" id="fs-sp"><label class="swl"><input type="checkbox" id="f-sp" role="switch"><span>And what if laid-off people spend less?</span></label><p><i>From research</i>Off, the losses stop at the office. On, they reach the deli, then come back around to the company. People cut spending by <a href="https://economics.sas.upenn.edu/system/files/2020-10/Draft-Patterson_0.pdf">about half</a> of the pay they lose, and each job holds up <a href="https://works.bepress.com/timothy_bartik/251">about half of another one</a> nearby.</p></div>
<p class="fixed">The small line on a slider is where that number is today.</p></div>
<div class="fch"><div id="t-ch"><h3 class="fstp"><b>3</b>See where it goes</h3><h4>The AI: what it can do, and who's using it</h4><div id="f-ai"></div><p class="fit" id="f-ain"></p><h4>First jobs, compared with a world without AI</h4><div id="f-line"></div>
<p class="fit" id="f-fit"></p></div></div>
</div>
<div class="film" id="t-film"><h3 class="fstp"><b>4</b>Watch what it does</h3><button type="button" id="f-watch">Watch it happen</button><span>A 70-second film of the future you just set</span></div>
<div id="t-yr"><h3 class="fstp"><b>5</b>Go through it six months at a time</h3>
<div class="sty"><button type="button" id="f-play">Play</button><input type="range" id="f-t" min="2026.5" max="2030.5" step="0.5" value="2030.5" aria-label="Year"><span id="f-yr">2026</span></div>
<div class="f3">
<section><h3>The AI</h3><p class="fsub" id="f-mo"></p><div class="mb" id="f-bars"></div></section>
<section><h3>The company</h3><p class="fsub" id="f-co"></p><div id="f-soon" aria-live="polite"></div>{dk(0,15,"Managers")}{dk(15,75,"Experienced")}{dk(75,100,"First jobs")}</section>
<section><h3>The street</h3><p class="fsub" id="f-st"></p><div class="scene"><div class="hss">{"".join(house(i) for i in range(20))}</div>
<div class="stkey"><span><i class="k1"></i>Upstairs: a graduate is back home</span><span><i class="k2"></i>Downstairs: paychecks coming in</span></div></div></section>
</div>
</div>
<div id="t-two"><h3 class="fstp"><b>6</b>The same AI, used differently</h3>
<p class="fsub tw">Both streets are at the end of 2030. The AI is exactly as good, and just as many businesses use it. On the right, only 2 in 10 of them use it to cut junior jobs, and 8 new ones show up for every 10 lost.</p>
<div class="twos"><section class="scene"><h4>Your street</h4><div class="hss" id="two-a"></div><p id="two-at"></p></section><section class="scene"><h4>The hopeful street</h4><div class="hss" id="two-b"></div><p id="two-bt"></p></section></div>
<p class="fit tw">The hopeful street would take a change of plans: 43% of CEOs say they plan to cut junior roles. <b>But that part is a decision.</b></p></div>
<p class="note">Hover or tap any desk or house to see why it changed. The company, the street and the people are made up.</p>
<details class="um-why"><summary>The rules, and which ones are guesses</summary>
<p>Nothing here is random, and AI doesn't decide any of it. Every number comes from fixed rules. These are the twelve things those rules stand on.</p>
<h5>Measured</h5><ul>
<li><b>What AI can do,</b> through November 2026: the share of paid projects it does as well as a person (Remote Labor Index).</li>
<li><b>How many businesses use it,</b> through late 2026 (Census, which reworded its question in late 2025).</li></ul>
<h5>From surveys and studies</h5><ul>
<li><b>How many companies cut junior jobs.</b> It starts from what CEOs say they plan. Plans aren't the same as cuts.</li>
<li><b>The early hiring freeze.</b> Hiring of young workers fell before AI could do much of the work, so companies here start holding back early. I set how much using the two studies below. That means a match with the past shows your answers are possible, not that they're right.</li>
<li><b>Finding new work.</b> About 3 in 10 people who lose an office job find one that pays the same. In the <a href="https://www.bls.gov/news.release/archives/disp_08272026.htm">latest government count</a>, 66% of long-time workers who'd been laid off were working again, and 49% of the ones back in full-time jobs earned as much as before. I multiplied the two.</li>
<li><b>Spending,</b> when the switch is on. A year after a paycheck stops, its spending falls by half. The company's customers live on streets like this one, so it loses that much business and cuts to match. Half as many local paychecks stop as office ones.</li></ul>
<h5>My own guesses</h5><ul>
<li><b>How much of a job gets handed over.</b> It starts at 20% today and climbs to your answer by the end of 2030. This is what keeps the model from treating "AI can do the task" as "the job is gone."</li>
<li><b>New jobs:</b> how many show up. They come a year after the old ones go, at the same level.</li>
<li><b>How it adds up:</b> first jobs shrink by what AI can do, times how many businesses use it, times how many use it to cut, times how much of the job they hand over.</li>
<li><b>Experienced jobs</b> follow about a year later, slowly at first and faster as AI gets better.</li>
<li><b>Managers</b> follow their teams.</li>
<li><b>Houses:</b> if one was bought recently on two salaries and one stops, it goes up for sale the next year.</li></ul>
<p><b>The range</b> (like "6 to 25 desks") comes from nudging the shakiest guesses both ways. At the low end, 15 points fewer companies cut, they hand over 10 points less of the job, two more new jobs show up for every ten lost, and experienced people are hit half as hard. At the high end, 15 points more companies cut, they hand over 10 points more, two fewer new jobs show up, and experienced people are hit a quarter harder. It isn't a margin of error. The real answer could land outside it.</p>
<p><b>Work within reach (red)</b> is the share of paid projects AI can do, times the share of businesses using it. It's a rough ceiling, not a count of lost jobs: a business that uses AI may use it for very little, and the test projects aren't every kind of job.</p>
<p><b>The setup:</b> the company has 100 office desks: 25 first jobs, 60 experienced people, 15 managers. The street has 24 office paychecks in 12 of its houses, and eight recent graduates. One is back home even in a normal year.</p>
<p><b>What the studies found:</b> in <a href="https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/">Stanford's payroll study</a>, young workers in the most AI-exposed jobs were about <a href="https://digitaleconomy.stanford.edu/news/canariesaug26/">15% behind by mid-2025 and 19% by mid-2026</a>. A <a href="https://arxiv.org/pdf/2612.08082">second study</a> found about half that. Neither proves AI is the cause. Overhiring in 2021 and higher interest rates could explain part of it.</p>
<p><b>What it leaves out:</b> new kinds of companies, people who start something, retraining and government help, which would all make it better. Pay falling for the people who keep their jobs, which would make it worse. And cheaper prices and bigger profits, which also get spent somewhere and would soften the spending switch.</p></details>
</div>

</div>
<div id="tour" role="dialog" aria-label="How this works" hidden><em id="tn"></em><b id="th"></b><p id="tb"></p><div><button type="button" id="tback">Back</button><button type="button" id="tnext">Next</button><button type="button" id="tend">Close</button></div></div>
<dialog id="film" aria-label="The future you set"><canvas id="fc"></canvas><div id="fcap" aria-live="polite"></div><div id="fend" hidden><button type="button" id="fagain">Watch again</button><button type="button" id="fchange">Change my answers</button></div>
<div class="fctl"><button type="button" id="fpp">Pause</button><button type="button" id="fx">Close</button><input type="range" id="fscr" min="0" max="70" step="0.1" value="0" aria-label="Position in the film"></div></dialog>'''

def desks_slice(d,a,b):
    p = d.split("</button>")
    return "</button>".join(p[a:b])+"</button>"

CSS = r'''
.fs label.swl{display:flex;align-items:center;gap:12px;cursor:pointer;margin-bottom:7px} .swl input{appearance:none;-webkit-appearance:none;flex:none;width:46px;height:26px;margin:0;border:1px solid var(--ink);border-radius:13px;background:none;position:relative;cursor:pointer;transition:background .2s} .swl input::after{content:'';position:absolute;left:3px;top:3px;width:18px;height:18px;border-radius:50%;background:var(--ink);transition:transform .2s,background .2s} .swl input:checked{background:var(--red);border-color:var(--red)} .swl input:checked::after{transform:translateX(20px);background:var(--paper)} .swl input:focus-visible{outline:2px solid var(--red);outline-offset:3px}
#model{margin-top:64px} .runs{font-size:17px} .runs span{white-space:nowrap;margin-right:10px} .runs b{font-family:var(--mono)} .runs .g{color:var(--red)}
.um-why h5{font-family:var(--mono);font-size:13px;font-weight:500;margin:18px 0 4px;color:var(--mute)}
.fsub.tw,.fit.tw{min-height:0;max-width:720px} #t-two{margin-top:36px;padding-top:26px;border-top:1px solid var(--strong)}
.twos{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-bottom:16px} .twos .scene{margin:0} #street .twos h4{color:#ece6d8;font-family:var(--display);font-size:20px} .twos .scene p{margin:0;font-size:16px;line-height:1.4;color:#ece6d8} .twos svg{display:block;width:100%;overflow:visible}
@media (max-width:860px){.twos{grid-template-columns:1fr}}
#f-soon p{font-family:var(--mono);font-size:12px;color:var(--mute);margin:14px 0 6px}
#f-soon div{display:grid;grid-template-columns:repeat(9,1fr);gap:3px;align-items:end;margin-bottom:12px}
#f-soon button{all:unset;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:3px}
#f-soon button:focus-visible{outline:2px solid var(--red)}
#f-soon b{font-family:var(--mono);font-size:12px;color:var(--red)}
#f-soon i{display:flex;flex-direction:column;justify-content:flex-end;width:100%;background:var(--red);opacity:.6} #f-soon button.on i{opacity:1}
#f-soon u{display:block;box-sizing:border-box;background:var(--paper,#fff);border:1px solid var(--ink);text-decoration:none} #f-soon em{font-family:var(--mono);font-style:normal;font-size:9.5px;letter-spacing:-.06em;white-space:nowrap;color:var(--ink)}
#f-soon .kr{color:var(--red)} #f-soon .ke{color:var(--ink)}
.dk.reach{background:var(--red);border-color:var(--red)}
#f-soon small{font-family:var(--mono);font-size:10px;line-height:1.3;text-align:center;color:var(--mute)}
#street .lab-panel h3{font-family:var(--display);font-size:19px;line-height:1.25;margin:0 0 6px}
.fgrid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:40px}
.fs{padding:12px 0 10px;border-top:1px solid var(--line)} .fs:first-child{border-top:0;padding-top:0}
.fs label{display:block;font-size:17.5px;line-height:1.3;font-weight:600}
.fsr{display:flex;align-items:center;gap:14px;margin:7px 0 3px} .trk{position:relative;flex:1;min-width:0;display:block} .trk input{width:100%;margin:0;display:block;accent-color:var(--red)} .trk u{position:absolute;top:-3px;bottom:-3px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none} .fsr output{font-family:var(--mono);font-size:15px;min-width:52px;text-align:right}
.fs p,.fixed{font-size:14.5px;line-height:1.4;color:var(--mute);margin:0}
.fs i,.fixed i{display:inline-block;white-space:nowrap;font-style:normal;font-family:var(--mono);font-size:11.5px;border:1px solid var(--strong);border-radius:3px;padding:1px 6px;margin-right:8px;color:var(--soft)} .fs i.g{border-color:var(--red);color:var(--red)}
.fixed{border-top:1px solid var(--line);padding-top:12px}
.fch svg{display:block;width:100%;height:auto;overflow:visible} .fch text{font-family:var(--mono);font-size:12.5px;fill:var(--mute)} .fch h3+div{margin-bottom:4px}
.fit{font-size:16.5px;line-height:1.4;margin:4px 0 22px;color:var(--soft);min-height:2.8em} #f-range{margin-bottom:0}
.film{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin:26px 0 22px;padding:20px 0;border-top:1px solid var(--strong);border-bottom:1px solid var(--strong)}
.film button{font-family:var(--display);font-weight:600;font-size:23px;padding:13px 28px;background:var(--red);color:var(--paper);border:0;border-radius:4px;cursor:pointer} .film span{color:var(--soft);font-size:17px}
.film button:focus-visible,.sty button:focus-visible,#film button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.how{margin:0 0 20px} .how button{font-family:var(--mono);font-size:14px;padding:9px 16px;border:1px solid var(--ink);border-radius:4px;background:none;color:var(--ink);cursor:pointer}
#street .fstp{display:flex;align-items:center;gap:10px;font-size:20px;margin:0 0 14px} .fstp b{flex:none;display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--paper);font-family:var(--mono);font-size:14px;font-weight:500}
#street h4{font-family:var(--body);font-size:17px;font-weight:600;line-height:1.3;margin:0 0 6px}
.picks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
@media (max-width:1040px){.picks{grid-template-columns:repeat(2,minmax(0,1fr))}}
.picks button{text-align:left;font-family:var(--body);color:var(--ink);background:var(--paper);border:1px solid var(--strong);border-radius:5px;padding:14px 16px;cursor:pointer;display:flex;flex-direction:column;gap:5px}
.picks button b{font-size:18px;line-height:1.25} .picks button span{font-size:15.5px;line-height:1.4;color:var(--soft)}
.picks button[aria-pressed=true]{border-color:var(--red);box-shadow:inset 0 0 0 1px var(--red)} .picks button[aria-pressed=true] b{color:var(--red)}
.pickn{font-size:16px;line-height:1.4;color:var(--soft);margin:10px 0 0;min-height:1.4em} #t-pick{margin-bottom:28px}
.fs.chg label{color:var(--red)}
.film .fstp{flex-basis:100%;margin-bottom:0!important}
.ton{outline:3px solid var(--red);outline-offset:10px;border-radius:3px}
#tour{position:fixed;z-index:60;left:50%;transform:translateX(-50%);bottom:22px;width:min(520px,calc(100vw - 24px));box-sizing:border-box;background:var(--ink);color:var(--paper);border-radius:6px;padding:16px 20px 14px;box-shadow:0 8px 34px rgba(0,0,0,.35)} #tour[hidden]{display:none}
#tour em{font-style:normal;font-family:var(--mono);font-size:12.5px;opacity:.75} #tour b{display:block;font-family:var(--display);font-size:20px;line-height:1.25;margin:3px 0 5px} #tour p{margin:0 0 12px;font-size:16.5px;line-height:1.42}
#tour button{font-family:var(--mono);font-size:14px;padding:8px 15px;margin-right:8px;border-radius:4px;border:1px solid var(--paper);background:none;color:var(--paper);cursor:pointer} #tour #tnext{background:var(--paper);color:var(--ink)} #tour button:disabled{opacity:.4}
.how button:focus-visible,.picks button:focus-visible{outline:2px solid var(--red);outline-offset:3px} #tour button:focus-visible{outline:2px solid var(--paper);outline-offset:3px}
.sty{display:flex;align-items:center;gap:14px;margin:0 0 20px;font-family:var(--mono);font-size:15px} .sty input{flex:1;min-width:0;accent-color:var(--red)}
.sty button{font-family:var(--mono);font-size:14px;min-width:92px;padding:9px 16px;border-radius:4px;border:1px solid var(--ink);background:none;color:var(--ink);cursor:pointer}
.f3 section{padding:0;margin:0;border:0}
#street .lab-panel>.note{margin-top:18px}
.f3{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,3fr) minmax(0,5fr);gap:34px}
.fsub{font-size:16px;line-height:1.38;color:var(--soft);margin:0 0 12px;min-height:4.2em}
.dkl{font-family:var(--mono);font-size:12px;color:var(--mute);margin:8px 0 4px} .dks{display:grid;grid-template-columns:repeat(15,minmax(0,1fr));gap:4px}
.dk{aspect-ratio:1;padding:0;border:1px solid var(--ink);background:var(--ink);border-radius:2px;cursor:pointer;transition:background .4s,border-color .4s;min-width:0} .dk.off{background:transparent;border-color:var(--strong)} .dk.hl{outline:3px solid var(--red);outline-offset:1px}
.mb div{margin:0 0 14px} .mb b{display:flex;justify-content:space-between;gap:8px;font-size:15.5px;font-weight:600} .mb b span{font-family:var(--mono);font-weight:500} .mb i{display:block;height:16px;margin-top:4px;border-radius:0 4px 4px 0;background:var(--c);width:var(--w);transition:width .4s;min-width:1px}
.scene{background:#10141f;color:#ece6d8;border-radius:6px;padding:16px 14px 12px} .hss{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:12px 4px;margin:0 0 12px}
.hs{background:none;border:0;padding:0;margin:0;cursor:pointer;display:block} .hs svg{display:block;width:100%;overflow:visible} .hs:focus-visible{outline:2px solid #ffd27a;outline-offset:2px}
.w{fill:#ffcf70;transition:fill .45s} .w.up{fill:#10141f} .hs.kid .up{fill:#8fd6ff} .hs.x1 .b,.hs.x2 .b,.hs.x2 .a{fill:#10141f} .sale{opacity:0;transition:opacity .45s} .hs.fs1 .sale{opacity:1}
.stkey{display:flex;flex-wrap:wrap;gap:4px 18px;font-family:var(--mono);font-size:12px;color:#b9b3a6} .stkey i{display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:-1px} .k1{background:#8fd6ff}.k2{background:#ffcf70}
#film{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#0b0e16;color:#f1ece0;overflow:hidden} #film::backdrop{background:#0b0e16}
#fc{position:absolute;inset:0;width:100%;height:100%} #fcap{position:absolute;left:6%;right:6%;top:4.5%;font-family:var(--display);font-weight:600;font-size:clamp(25px,3.7vw,50px);line-height:1.16;text-align:center;text-wrap:balance}
#fend{position:absolute;left:0;right:0;bottom:94px;text-align:center} #fend[hidden]{display:none}
#film button{font-family:var(--mono);font-size:14px;background:none;border:1px solid #6d6a63;color:#f1ece0;border-radius:4px;padding:10px 16px;margin:4px;cursor:pointer} #fend #fagain{background:#f1ece0;color:#10141f}
.fctl{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:8px;padding:12px 84px 16px 18px} .fctl input{flex:1;min-width:0;accent-color:#ffcf70}
@media (max-width:860px){.fgrid,.f3{grid-template-columns:minmax(0,1fr);gap:28px}.fsub{min-height:0}.scene .hss{grid-template-columns:repeat(5,minmax(0,1fr))}.film button{width:100%}.picks{grid-template-columns:minmax(0,1fr);gap:10px}.dks{gap:5px}}
@media (prefers-reduced-motion:reduce){.w,.sale,.dk,.mb i{transition:none}}
'''

JS = r'''
(function(){
var $=function(i){return document.getElementById(i)},LV=[25,60,15];
var KIDS=__KIDS__,TH=[.8125,.6875,.5625,.4375,.3125,.1875,.0625,.9375];
var LOSS=[0,4,5,8,9,10,12,6,15,14,18,17],RECENT=[0,5,9,12,15,18],LOCAL=[3,11,7],TOWN=[3,11,7,3,11,2,19,7];
var NAMES=['can','use','dep','cut','new'],MID=[70,70,60,60,3];
/* real data: [year, percent] */
var RLI=[[2025.82,2.5],[2026.3,6.3],[2026.54,15.8],[2026.8,21.3],[2026.86,41.3]],BIZ=[[2023.7,3.7],[2025.9,17.3],[2026.34,19.8],[2026.9,24.6]];
/* METR: longest task, in minutes, by end of year */
var TASK={2022:[.6,'36 seconds'],2023:[3.5,'4 minutes'],2024:[7,'7 minutes'],2025:[320,'5 hours'],2026:[2400,'40 hours']};
/* ---------- engine ---------- */
function lg(x){return 1/(1+Math.exp(-x))} function lo(p){return Math.log(p/(1-p))}
function past(D,t){if(t<=D[0][0])return D[0][1]*Math.exp((t-D[0][0])*1.6);for(var i=1;i<D.length;i++)if(t<=D[i][0]){var a=D[i-1],b=D[i],f=(t-a[0])/(b[0]-a[0]);return a[1]*Math.pow(b[1]/a[1],f)}return D[D.length-1][1]}
function can(t,o){return t<=2026.86?past(RLI,t)/100:(41.3+(Math.max(o.can,41.3)-41.3)*(1-Math.exp(-(t-2026.86)/1.1)))/100}
function use(t,o){if(t<=2026.9)return past(BIZ,t)/100;var a=lo(.246);return lg(a+(lo(Math.max(o.use,24.7)/100)-a)*Math.min(1.6,(t-2026.9)/4.1))}
function dep(t,o){return .2+(Math.max(20,o.dep)/100-.2)*Math.min(1,Math.max(0,(t-2026.9)/4.1))}
function run(o){var R=[],c=o.cut/100,b=o.new/10;
 for(var i=0;i<=34;i++){var t=2022.5+i/4,p=R[Math.max(0,i-4)],early=.3*c*Math.min(1,Math.max(0,(t-2022.9)/3.6)),
  g1=Math.max(early,can(t,o)*use(t,o)*c*dep(t,o)),g2=Math.min(1,can(t-1,o)*can(t-1,o)*use(t-1,o)*c*dep(t-1,o)*(o.k||1)),
  g=[g1,g2,.9*(p?(25*p.g[0]+60*p.g[1])/85:0)],bk=p?p.g:[0,0,0],d=o.sp&&p?.5*.6*p.stop:0,n=g.map(function(x,j){var v=Math.max(0,x-b*bk[j]);return v+(1-v)*d});
  R.push({t:t,g:g,n:n,early:early>=g1,stop:(60*n[1]+15*n[2])/75*.7})}
 return R}
function yr(R,y){return R[Math.min(34,Math.round((y-2022)*4))]}
function street(R,y){var J=1-yr(R,y).n[0],land=.85*J,m=0,pm=0;
 var h=[];for(var k=2022;k<=y;k+=.5){m=Math.max(m,Math.round(24*yr(R,k).stop));h.push(m)}pm=h[h.length-3]||0;var loc={},L=o.sp?Math.min(8,Math.round(pm/2)):0;for(var q=0;q<L;q++)loc[TOWN[q]]=(loc[TOWN[q]]||0)+1;
 var cnt={},pc={},i;for(i=0;i<m;i++)cnt[LOSS[i%12]]=(cnt[LOSS[i%12]]||0)+1;for(i=0;i<pm;i++)pc[LOSS[i%12]]=1;
 return {y:y,J:J,kids:KIDS.filter(function(h,i){return land<TH[i]}),lost:m,cnt:cnt,loc:loc,nloc:L,sale:RECENT.filter(function(h){return pc[h]})}}
/* desks: 0-14 managers, 15-74 experienced, 75-99 first jobs; fixed emptying order */
function ord(a,n,s){var r=[];for(var i=0;i<n;i++)r.push(a+(i*s+3)%n);return r}
var DO=[ord(75,25,7),ord(15,60,17),ord(0,15,4)];
function empty(r){return r.n.map(function(x,j){return Math.round(LV[j]*x)})}
var o={can:70,use:70,dep:60,cut:60,new:3,sp:0},R0,R,RL,RH,Y=2030.5,timer=null;
/* the range: the same rules with the shakiest guesses nudged down and up */
function nudge(d){return run({can:o.can,use:o.use,sp:o.sp,dep:Math.max(20,Math.min(100,o.dep+10*d)),cut:Math.max(0,Math.min(100,o.cut+15*d)),new:Math.max(0,Math.min(10,o.new-2*d)),k:d<0?.5:1.25})}
function tot(q,y){var e=empty(yr(q,y));return e[0]+e[1]+e[2]}
function rng(y){var a=tot(RL,y),b=tot(RH,y);return a===b?''+a:a+' to '+b}
/* ---------- charts ---------- */
var NS='http://www.w3.org/2000/svg';
function chart(id,w,h,label){var b=$(id);b.textContent='';var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 '+w+' '+h);s.setAttribute('role','img');s.setAttribute('aria-label',label);b.appendChild(s);
 return function(t,a,x){var e=document.createElementNS(NS,t);for(var k in a)k==='style'?e.style.cssText=a[k]:e.setAttribute(k,a[k]);if(x!=null)e.textContent=x;s.appendChild(e);return e}}
function line(){var W=Math.max(300,Math.min(620,$('f-line').clientWidth||560)),H=W<420?240:270,l=42,r=96,t=14,b=28,a=chart('f-line',W,H,'First jobs and experienced jobs as a percent of a world without AI, 2022 to 2030'),
 X=function(v){return l+(v-2022.5)/8.5*(W-l-r)},Yy=function(v){return H-b-v/110*(H-t-b)};
 [0,50,100].forEach(function(v){a('line',{x1:l,x2:W-r,y1:Yy(v),y2:Yy(v),style:'stroke:var(--line)'});a('text',{x:l-7,y:Yy(v)+4,'text-anchor':'end'},v+'%')});
 [2022,2026,2028,2030].forEach(function(v){a('text',{x:X(v+.5),y:H-8,'text-anchor':'middle'},v)});
 a('line',{x1:X(Y+.5),x2:X(Y+.5),y1:t,y2:H-b,style:'stroke:var(--mute);stroke-dasharray:3 3'});
 function path(j,st){a('path',{d:R.map(function(q,i){return (i?'L':'M')+X(q.t).toFixed(1)+' '+Yy(100*(1-q.n[j])).toFixed(1)}).join(''),fill:'none',style:st})}
 (function(){var q=function(S,i){return X(S[i].t).toFixed(1)+' '+Yy(100*(1-S[i].n[0])).toFixed(1)},d='M',i;for(i=0;i<=34;i++)d+=(i?'L':'')+q(RL,i);for(i=34;i>=0;i--)d+='L'+q(RH,i);a('path',{d:d+'Z',style:'fill:var(--red);opacity:.14'})})();
 path(1,'stroke:var(--teal);stroke-width:2.5');path(0,'stroke:var(--red);stroke-width:3.5');
 var e=R[34],y0=Yy(100*(1-e.n[0])),y1=Yy(100*(1-e.n[1]));if(Math.abs(y0-y1)<30){var m=(y0+y1)/2;y0=m+15;y1=m-15}
 function lab(y,n,v,c){a('text',{x:W-r+9,y:y-1,style:'fill:var(--ink);font-weight:500'},n);a('text',{x:W-r+9,y:y+14,style:'fill:'+c},Math.round(v)+'%')}
 lab(y0,'First jobs',100*(1-e.n[0]),'var(--red)');lab(y1,'Experienced',100*(1-e.n[1]),'var(--teal)');
 a('line',{x1:X(2026.5),x2:X(2026.5),y1:Yy(90.5),y2:Yy(81),style:'stroke:var(--ink);stroke-width:2'});
 [[2025.5,85],[2026.5,81],[2026.5,90.5]].forEach(function(p){a('circle',{cx:X(p[0]),cy:Yy(p[1]),r:5,style:'fill:var(--ink);stroke:var(--paper-2);stroke-width:2'})});
 a('circle',{cx:l+6,cy:Yy(14)-4,r:5,style:'fill:var(--ink)'});a('text',{x:l+18,y:Yy(14)},'What two studies found so far')}
function ai(){var W=Math.max(300,Math.min(620,$('f-ai').clientWidth||560)),H=W<420?230:250,l=42,r=112,t=14,b=28,a=chart('f-ai',W,H,'Share of paid projects AI can do and share of businesses using AI, real through 2026 and your answers after'),
 X=function(v){return l+(v-2022.5)/8.5*(W-l-r)},Yy=function(v){return H-b-v/100*(H-t-b)};
 [0,50,100].forEach(function(v){a('line',{x1:l,x2:W-r,y1:Yy(v),y2:Yy(v),style:'stroke:var(--line)'});a('text',{x:l-7,y:Yy(v)+4,'text-anchor':'end'},v+'%')});
 [2022,2026,2028,2030].forEach(function(v){a('text',{x:X(v+.5),y:H-8,'text-anchor':'middle'},v)});
 a('line',{x1:X(2026.9),x2:X(2026.9),y1:t,y2:H-b,style:'stroke:var(--mute);stroke-dasharray:3 3'});a('text',{x:X(2026.9)-6,y:t+9,'text-anchor':'end'},'real');a('text',{x:X(2026.9)+6,y:t+9},'yours');
 function path(f,c){var d='';for(var v=2022.5;v<=2031;v+=.1)d+=(d?'L':'M')+X(v).toFixed(1)+' '+Yy(100*f(v,o)).toFixed(1);a('path',{d:d,fill:'none',style:'stroke:'+c+';stroke-width:3'})}
 path(use,'var(--teal)');path(can,'var(--ink)');
 RLI.forEach(function(q){a('circle',{cx:X(q[0]),cy:Yy(q[1]),r:4,style:'fill:var(--ink)'})});BIZ.forEach(function(q){a('circle',{cx:X(q[0]),cy:Yy(q[1]),r:4,style:'fill:var(--teal)'})});
 var u=100*can(2031,o),v=100*use(2031,o),y0=Yy(u),y1=Yy(v);if(Math.abs(y0-y1)<32){var m=Math.max(t+22,(y0+y1)/2);if(u>=v){y0=m-16;y1=m+16}else{y0=m+16;y1=m-16}}
 function lab(y,n,c,z){a('text',{x:W-r+9,y:y-1,style:'fill:var(--ink);font-weight:500'},n);a('text',{x:W-r+9,y:y+14,style:'fill:'+c},Math.round(z)+'%')}
 lab(y0,'AI can do','var(--ink)',u);lab(y1,'Using AI','var(--teal)',v);
 $('f-ain').textContent='In thirteen months, the share of paid projects AI can do went from 2.5% to 41%. In about the same time, businesses using it went from 17% to 25%. The AI is moving a lot faster than the businesses are.'}
function fits(g25,g26){return g26>=.085&&g26<=.205&&g25>=.06&&g25<=.17}
function fit(){var g=100*yr(R,2026).n[0],h=100*yr(R,2025).n[0],x=Math.round(g),s;
 if(fits(h/100,g/100))s='Your answers fit the past. They put first jobs '+x+'% behind by mid-2026. The studies found roughly 9% to 19%.';
 else if(g<5)s='Your answers don\'t fit the past yet. They say there should be '+(x<1?'no gap':'only a '+x+'% gap')+' in first jobs by mid-2026. Two studies found one.';
 else if(g<9)s='A little too gentle. Your answers put first jobs '+x+'% behind by mid-2026. The studies found roughly 9% to 19%.';
 else if(g>20)s='Harsher than what\'s happened. Your answers put first jobs '+x+'% behind by mid-2026. The studies found roughly 9% to 19%.';
 else s='Close, but the timing is off. By mid-2025 the gap was already about 15% in the Stanford data. Yours was '+Math.round(h)+'%.';
 $('f-fit').textContent=s}
/* ---------- year view ---------- */
var baseH=[].map.call(document.querySelectorAll('.hs'),function(h){return h.dataset.b});
var firstGone={};
function lab(v){return v%1?'end of '+Math.floor(v):'mid '+v}
function cap(t){return t.charAt(0).toUpperCase()+t.slice(1)}
function reach(v){return can(v+.5,o)*use(v+.5,o)}
var RANK=[];DO.forEach(function(a){a.forEach(function(d,i){RANK[d]=i})});
function emptied(){firstGone={};for(var y=2022;y<=2030.5;y+=.5){var e=empty(yr(R,y));e.forEach(function(k,j){for(var i=0;i<k;i++){var d=DO[j][i];if(!(d in firstGone))firstGone[d]=y}})}}
function deskFor(h,s){if(KIDS.indexOf(h)>=0&&s.kids.indexOf(h)>=0&&!s.cnt[h])return DO[0][KIDS.indexOf(h)];if(h===4)return DO[2][0];return DO[1][LOSS.indexOf(h)]}
var W9=['No','One','Two','Three','Four','Five','Six','Seven','Eight'];
function word(n){return W9[n]||String(n)}
function view(){var r=yr(R,Y),e=empty(r),off={},s=street(R,Y);
 e.forEach(function(k,j){for(var i=0;i<k;i++)off[DO[j][i]]=1});
 for(var d=0;d<100;d++){var el=$('dk'+d),j=d<15?2:d<75?1:0,x=!!off[d];var red=!x&&RANK[d]<Math.round(LV[j]*reach(Y));el.classList.toggle('off',x);el.classList.toggle('reach',red);el.dataset.s=cap(lab(Y))+' · '+(x?'empty since '+lab(firstGone[d]):red?'within reach':'filled');
  el.dataset.b=red?'AI could take on much of this work. The person is still here.':!x?(firstGone[d]&&firstGone[d]<Y?'It emptied for a while, then the work came back.':'Someone still sits here.'):j===0?(r.early?'Nobody was fired. The company stopped hiring before the AI could really do the job.':'AI does the work this person would have learned on.'):j===1?'They left, or were let go, and the job went with them.':'There aren\'t enough people left to manage.'}
 var n=e[0]+e[1]+e[2];
 var pct=Math.round(100*reach(Y));
 $('f-co').textContent=pct+'% of the work is within AI\u2019s reach (red). '+(n?'About '+n+' of 100 desks are empty: '+e[0]+' first jobs, '+e[1]+' experienced, '+e[2]+(e[2]===1?' manager.':' managers.'):'All 100 desks are filled.')+(o.sp&&tot(R,Y)>tot(R0,Y)?' '+(tot(R,Y)-tot(R0,Y))+' of those '+(tot(R,Y)-tot(R0,Y)===1?'is':'are')+' from people spending less.':'')+(Y>2026.5?' Nudge my guesses and it\u2019s '+rng(Y)+'.':'');
 var Q=[],i;for(i=2026.5;i<=2030.5;i+=.5){var q=empty(yr(R,i));Q.push([i,q[0]+q[1]+q[2],Math.round(100*reach(i)),i>2026.5?rng(i).replace(' to ','\u2013'):''+(q[0]+q[1]+q[2])])}
 $('f-soon').innerHTML='<p><span class="kr">Red: within reach.</span> Blank: gone. Black desk: untouched. Under each bar: empty desks out of 100, low to high. Tap a bar.</p><div>'+Q.map(function(q){return '<button type="button" data-y="'+q[0]+'" class="'+(q[0]===Y?'on':'')+'" aria-label="'+lab(q[0])+': '+q[2]+' percent of work within reach, '+q[3].replace('\u2013',' to ')+' empty desks"><b>'+q[2]+'%</b><i style="height:'+Math.round(2+.8*q[2])+'px"><u style="height:'+Math.round(.8*q[1])+'px"></u></i><em>'+q[3]+'</em><small>'+(q[0]===2026.5?'now':(q[0]%1?'Dec':'Jun')+'<br>\u2019'+String(Math.floor(q[0])).slice(2))+'</small></button>'}).join('')+'</div>';
 [].forEach.call($('f-soon').querySelectorAll('button'),function(el){el.onclick=function(){stop();Y=+el.dataset.y;view()}});
 var tk=TASK[Math.min(2026,Y)],A=100*can(Y+.5,o),B=100*use(Y+.5,o),fut=Y>2026.5;
 $('f-mo').textContent=fut?cap(lab(Y))+', on your answers.':'Today. The AI numbers are real. The desks are a guess.';
 $('f-bars').innerHTML=[['Longest solo task',fut?'40+ hours':tk[1],Math.max(.5,Math.min(100,tk[0]/24)),'var(--red)'],['Paid projects it can do',Y<2025?'Not tested yet':A<10?A.toFixed(1)+'%':Math.round(A)+'%',Y<2025?0:A,'var(--ink)'],['Businesses using it',Y<2023?'Not counted yet':Math.round(B)+'%',Y<2023?0:B,'var(--teal)']].map(function(q){return '<div><b>'+q[0]+'<span>'+q[1]+'</span></b><i style="--c:'+q[3]+';--w:'+q[2]+'%"></i></div>'}).join('');
 baseH.forEach(function(b,i){var h=$('hs'+i),c=Math.min(2,(s.cnt[i]||0)+(s.loc[i]||0)),kid=s.kids.indexOf(i)>=0,sale=s.sale.indexOf(i)>=0;
  h.classList.toggle('kid',kid);h.classList.toggle('x1',c===1);h.classList.toggle('x2',c===2);h.classList.toggle('fs1',sale);
  var st=[kid?'graduate back home':'',c?(LOCAL.indexOf(i)>=0?(c===2?'business has closed':'business is slow'):c===2?'both paychecks stopped':'one paycheck stopped'):'',sale?'for sale':''].filter(Boolean).join(', ');
  h.dataset.s=cap(lab(Y))+' · '+(st||'doing fine');
  h.dataset.b=b+(c&&LOCAL.indexOf(i)>=0?' Fewer people with office paychecks means fewer customers.':s.loc[i]?' Less money in town means less for the school and the hospital.':c?' A desk emptied, so a window went dark. The desk is outlined.':kid?' There was a first job with their name on it. The desk is outlined.':'');
  h.setAttribute('aria-label',h.dataset.h+', '+h.dataset.s)});
 $('f-st').textContent=word(s.kids.length)+' of 8 graduates '+(s.kids.length===1?'is':'are')+' back home. '+(s.lost?s.lost+' of 24 office paychecks '+(s.lost===1?'has':'have')+' stopped.':'Every office paycheck is coming in.')+(Y>2026.5&&street(RL,Y).lost!==street(RH,Y).lost?' The range is '+street(RL,Y).lost+' to '+street(RH,Y).lost+'.':'')+(s.nloc?' '+word(s.nloc)+' local '+(s.nloc===1?'paycheck':'paychecks')+' stopped too.':'')+(s.sale.length?' '+word(s.sale.length)+(s.sale.length===1?' house is':' houses are')+' for sale.':'')+(!o.sp&&s.lost>2?' Turn on the spending switch to see what that does to the deli.':'');
 $('f-t').value=Y;$('f-yr').textContent=cap(lab(Y));$('f-play').textContent=timer?'Pause':Y===2030.5?'Replay':'Play';line()}
/* two streets: the reader's, and the same AI with different choices */
function mini(id,s){$(id).innerHTML=baseH.map(function(b,i){var c=Math.min(2,(s.cnt[i]||0)+(s.loc[i]||0)),k=s.kids.indexOf(i)>=0,D='#0b0e16',W='#ffcf70';
 return '<svg viewBox="0 0 60 74" aria-hidden="true"><path d="M4 34 30 10 56 34z" fill="#1c2236"/><rect x="8" y="33" width="44" height="35" fill="'+['#333c5c','#3b3a58','#2f4256'][i%3]+'"/><rect x="25" y="21" width="10" height="10" fill="'+(k?'#8fd6ff':D)+'"/><rect x="12" y="45" width="11" height="12" fill="'+(c>1?D:W)+'"/><rect x="37" y="45" width="11" height="12" fill="'+(c?D:W)+'"/><rect x="26" y="50" width="8" height="18" fill="#1c2236"/>'+(s.sale.indexOf(i)>=0?'<path d="M50 56v15" stroke="#f1ece0" stroke-width="1.6"/><rect x="40" y="51" width="20" height="10" rx="1" fill="#d4566a"/><text x="50" y="58.4" text-anchor="middle" font-size="6.4" font-weight="700" fill="#fff">SALE</text>':'')+'</svg>'}).join('')}
function two(){var h=run({can:o.can,use:o.use,dep:o.dep,sp:o.sp,cut:20,new:8});[['a',R],['b',h]].forEach(function(q){var s=street(q[1],2030.5),n=tot(q[1],2030.5);mini('two-'+q[0],s);
 $('two-'+q[0]+'t').textContent=word(s.kids.length)+' of 8 graduates back home. '+(s.lost?s.lost+' of 24 office paychecks stopped'+(s.nloc?', and '+s.nloc+' local one'+(s.nloc===1?'':'s'):'')+'. ':'Every office paycheck still coming in. ')+n+' of 100 desks empty.'});if(o.cut===20&&o.new===8)$('two-bt').textContent='Your answers already lead here.'}
function hl(i){document.querySelectorAll('.dk.hl').forEach(function(d){d.classList.remove('hl')});if(i==null)return;var s=street(R,Y);if((s.cnt[i]||s.kids.indexOf(i)>=0)&&!s.loc[i]){var d=$('dk'+deskFor(i,s));if(d&&d.classList.contains('off'))d.classList.add('hl')}}
document.querySelectorAll('.hs').forEach(function(h,i){['pointerenter','focus','click'].forEach(function(ev){h.addEventListener(ev,function(){hl(i)})});['pointerleave','blur'].forEach(function(ev){h.addEventListener(ev,function(e){if(e.pointerType!=='touch')hl(null)})})});
function show(k,v){return k==='new'?v+' in 10':v+'%'}
function calc(){R=run(o);R0=run({can:o.can,use:o.use,dep:o.dep,cut:o.cut,new:o.new});RL=nudge(-1);RH=nudge(1);emptied();two();NAMES.forEach(function(k){$('f-'+k).value=o[k];$('fo-'+k).textContent=show(k,o[k])});$('f-sp').checked=!!o.sp;
 var key=NAMES.map(function(k){return o[k]}).concat(o.sp?1:0).join();document.querySelectorAll('.picks button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.p===key)});picked(key);fit();ai();view()}
function picked(key){var names={'70,70,60,20,8,0':'Compared with the middle one, the AI is the same. What people do with it is different, marked in red below. It doesn\'t match what\'s happened so far, so companies would have to change course.','70,70,60,60,3,0':'This is the one the others are compared with. Change an answer below and it turns red.','90,90,80,70,1,1':'Compared with the middle one, every answer is different, and the spending switch is on.','95,95,95,85,0,1':'This is the extreme. It\'s already harsher than what\'s happened so far.'};
 $('f-pickn').textContent=names[key]||'These are your own answers now. Anything in red is different from the middle one.';
 NAMES.forEach(function(k,i){$('f-'+k).closest('.fs').classList.toggle('chg',o[k]!==MID[i])});$('fs-sp').classList.toggle('chg',!!o.sp)}
function setA(a){NAMES.forEach(function(k,i){o[k]=+a[i]});o.sp=+a[5]||0}
$('f-sp').addEventListener('change',function(){o.sp=this.checked?1:0;calc()});
NAMES.forEach(function(k){$('f-'+k).addEventListener('input',function(){o[k]=+this.value;calc()})});
document.querySelectorAll('.picks button').forEach(function(b){b.onclick=function(){setA(b.dataset.p.split(','));calc()}});
function stop(){clearInterval(timer);timer=null}
$('f-play').onclick=function(){if(timer){stop();view();return}if(Y===2030.5)Y=2026.5;timer=setInterval(function(){Y+=.5;if(Y>=2030.5){Y=2030.5;stop()}view()},900);view()};
$('f-t').addEventListener('input',function(){stop();Y=+this.value;view()});
/* ---------- walkthrough ---------- */
var ST=[['t-pick','t-pick','Start with a story','Each box is a different guess about what happens next. Tapping one just fills in the answers below for you.'],
['t-sl','t-sl','These are the answers','The first two are about the AI. The rest are about what people do with it. The small line on a slider is where that number is today, and red means it\'s different from the middle one.'],
['t-ch','t-ch','See where it goes','Every dot is real data. The lines after 2026 are your answers. On the second chart, if the red line misses the dots, your answers don\'t match what\'s already happened. The shaded part is the range.'],
['t-film','t-film','Watch your version','This plays your answers as a 70-second film. Try the hopeful one, then the one in this essay.'],
['t-yr','t-yr','See who it hits','Move the year. An empty desk is a job that\'s gone, and a dark window is that paycheck at home. Tap a dark house and it outlines the desk it lost.'],
['t-two','t-two','Now change the people, not the AI','Your street is on the left. On the right, the AI is just as good, but companies use it to help beginners.']],si=0,tour=$('tour');
function step(n){document.querySelectorAll('.ton').forEach(function(e){e.classList.remove('ton')});si=n;var q=ST[n],e=$(q[1]);$('tn').textContent=(n+1)+' of '+ST.length;$('th').textContent=q[2];$('tb').textContent=q[3];$('tback').disabled=n===0;$('tnext').textContent=n===ST.length-1?'Done':'Next';tour.hidden=false;e.classList.add('ton');
 var h=e.getBoundingClientRect(),room=innerHeight-tour.offsetHeight-60,y=scrollY+h.top-Math.max(28,(room-h.height)/2);scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
function endTour(){tour.hidden=true;document.querySelectorAll('.ton').forEach(function(e){e.classList.remove('ton')});$('f-tour').focus({preventScroll:true})}
$('f-tour').onclick=function(){step(0);$('tnext').focus({preventScroll:true})};$('tback').onclick=function(){if(si)step(si-1)};$('tnext').onclick=function(){si<ST.length-1?step(si+1):endTour()};$('tend').onclick=endTour;
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!tour.hidden)endTour()});
/* ---------- film ---------- */
var D=$('film'),C=$('fc'),G=C.getContext('2d'),T=0,END=70,on=false,last=0,capNow='',calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var WARM='#ffcf70',COOL='#8fd6ff',INK='#f1ece0',DIM='#8d897f';
function cl(x){return Math.max(0,Math.min(1,x))} function ez(x){x=cl(x);return x*x*(3-2*x)} function mix(a,b,t){return a+(b-a)*t}
function rnd(i){var x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)}
function font(s,f){G.font=(f==='m'?'500 ':'700 ')+s+'px '+(f==='m'?'"IBM Plex Mono",monospace':'Fraunces,Georgia,serif')}
function tx(s,x,y,sz,c,al,f){font(sz,f);G.fillStyle=c;G.textAlign=al||'center';G.fillText(s,x,y)}
var goneAt=[];
function prep(){ /* when each desk empties for good on this run, in film years */
 goneAt=[];for(var j=0;j<3;j++)for(var i=0;i<LV[j];i++){var at=null;for(var q=0;q<=34;q++){if(Math.round(LV[j]*R[q].n[j])>i){if(at==null)at=R[q].t-.5}else at=null}goneAt[DO[j][i]]=at}}
var P={};
function story(){var e=R[34],s=street(R,2030.5),em=empty(e),n=em[0]+em[1]+em[2],team=Math.max(1,Math.round(9*(1-(25*e.n[0]+60*e.n[1])/85))),ok=s.lost<2&&e.n[0]<.12;var e9=empty(yr(R,2029.5)),n29=e9[0]+e9[1]+e9[2];P={e:e,s:s,n:n,team:team,ok:ok};
 var now=yr(R,2026).n[0],W=['','one','two','three','four','five','six','seven'];
 return [[0,2.4,'Start with what\'s already real.'],[2.4,4.9,'In 2022, AI could do about 36 seconds of work on its own.'],[4.9,6.7,'By 2024, seven minutes.'],[6.7,8.7,'By 2025, five hours.'],[8.7,11.4,'This year, a full work week.'],
 [11.4,14.6,'And it doesn\'t go home at five.'],[14.6,19,'At this pace, by the end of 2027: three months of work without stopping.'],
 [19,22,'Paid projects it can do as well as a professional'],[22,25,'Code it writes at one of the top AI labs'],[25,28,'CEOs planning to cut junior jobs'],
 [28,31,'Now here\'s the future you picked.'],
 [31,35,now>.05?'The first jobs go quiet first. Nobody\'s fired. They just stop hiring.':'At first, almost nothing looks different.'],
 [35,39.4,e.n[1]>=.08?'Then the people who would have trained them.':'The experienced people mostly stay.'],
 [39.4,43,team<=7?'A team of nine is now a team of '+W[team]+'.':'The teams are still together. Much of their work isn\'t safe.'],
 [43,46.4,'By the end of 2030, '+Math.round(100*reach(2030.5))+'% of the work is within reach. '+(tot(RH,2030.5)?(rng(2030.5)+' of 100 desks are empty.'):'Every desk is still filled.')],
 [46.4,49.4,'Everybody at those desks lives somewhere.'],
 [49.4,52.8,s.kids.length>=3?'\u201cIt\'s just a tough market.\u201d':'\u201cSophie got an offer!\u201d'],
 [52.8,56.4,s.cnt[4]?'\u201cBad luck about Mark.\u201d':s.lost>=1?'\u201cBad luck about the Nguyens.\u201d':'\u201cRemember when everyone was panicking?\u201d'],
 [56.4,60,s.sale.length>=3?'\u201cIt\'s been a slow spring.\u201d':s.kids.length>=3?'\u201cKids these days take longer.\u201d':'\u201cBusy spring.\u201d'],
 [60,65,ok?'The AI got better, and so did the jobs.':'From the inside, it all looked like bad luck.'],
 [65,70,ok?'Same machines. People just used them differently.':s.kids.indexOf(4)>=0?'Sophie still thinks it\'s her own fault. It isn\'t.':'It wasn\'t.']]}
var CAP=[];
function draw(){var w=C.clientWidth,h=C.clientHeight,d=Math.min(2,devicePixelRatio||1);if(C.width!==Math.round(w*d)||C.height!==Math.round(h*d)){C.width=Math.round(w*d);C.height=Math.round(h*d)}
 G.setTransform(d,0,0,d,0,0);G.globalAlpha=1;G.fillStyle='#0b0e16';G.fillRect(0,0,w,h);
 var tall=h>w,top=h*.24,bot=h-88,c='';CAP.forEach(function(q){if(T>=q[0]&&T<q[1]||q[1]===END&&T>=END)c=q[2]});if(c!==capNow){capNow=c;$('fcap').textContent=c}
 var a2=ez((T-2)/.7)*(1-ez((T-11.2)/.5)),a5=ez((T-11.4)/.5)*(1-ez((T-14.3)/.4)),a6=ez((T-14.6)/.5)*(1-ez((T-18.5)/.5)),a1=ez((T-28.2)/.8)*(1-ez((T-45.8)/.8)),a3=ez((T-46.5)/.9)*(1-ez((T-59.5)/.6)),a4=ez((T-60.1)/.8);
 if(a1>.01)company(w,h,top,bot,tall,a1);if(a2>.01)week(w,h,top,bot,tall,a2);if(a5>.01)nights(w,h,top,bot,tall,a5);if(a6>.01)months(w,h,top,bot,tall,a6);if(T>19&&T<28)stat(w,h,top,bot,tall);if(a3>.01)homes(w,h,top,bot,tall,a3);if(a4>.01)card(w,h,top,bot,tall,a4);G.globalAlpha=1;
 $('fend').hidden=T<END;$('fscr').value=T;$('fpp').textContent=on?'Pause':T>=END?'Replay':'Play'}
/* a light that is about to go out flickers first */
function flick(i,x){if(x<=0)return 1;if(x>=1)return 0;if(calm)return 1-x;return (Math.sin(x*41+i*3)>-.1+x*.9?1:.18)*(1-x*.35)}
function company(w,h,top,bot,tall,al){var y=2022.5+8*cl((T-31)/12.6),t=Math.min(2030.5,y),cols=tall?10:15,rows=tall?11:7,yh=Math.min(60,h*.075),fs=tall?12:15,H=bot-top-yh-fs-22,s=Math.min((w*.9)/cols,H/(rows+2)),x0=w/2-cols*s/2,y0=top+yh+fs+26,lit=0,row=0,gap=s*.62;
 for(var j=0;j<100;j++)if(goneAt[j]==null||goneAt[j]>y)lit++;
 var gl=G.createRadialGradient(w/2,y0+H/2,0,w/2,y0+H/2,Math.max(w*.5,H*.8));gl.addColorStop(0,'rgba(255,190,90,'+(.2*Math.pow(lit/100,1.6)).toFixed(3)+')');gl.addColorStop(1,'rgba(255,190,90,0)');G.globalAlpha=al;G.fillStyle=gl;G.fillRect(0,0,w,h);
 tx(cap(lab(Math.min(2030.5,Math.floor(y*2)/2))),w/2,top+yh*.72,yh,INK);
 var A=Math.round(100*can(t+.5,o)),P2=Math.round(100*reach(t));
 tx((tall?'':'AI can do '+(A<1?'under 1':A)+'% of paid projects   \u00b7   ')+(P2<1?'under 1':P2)+'% of work within reach   \u00b7   '+(100-lit)+' desks empty',w/2,top+yh+fs*.9,tall?11:fs,WARM,'center','m');
 [[0,15,'Managers'],[15,75,'Experienced'],[75,100,'First jobs']].forEach(function(b,k){G.globalAlpha=al;tx(b[2],x0+s*.17,y0+row*s+k*gap+gap*.68,Math.max(10,Math.min(14,s*.3)),DIM,'left','m');
  for(var i=b[0];i<b[1];i++){var n=i-b[0],cx=x0+(n%cols+.5)*s,cy=y0+(row+Math.floor(n/cols)+.5)*s+(k+1)*gap,g=goneAt[i],in_=ez((T-28.4-rnd(i)*1.2)/.4),v=g==null?1:flick(i,(y-g-rnd(i)*.24)/.5),q=s*.35;
   G.globalAlpha=al*in_;G.strokeStyle='#2b3145';G.lineWidth=1.5;G.beginPath();G.roundRect(cx-q,cy-q,2*q,2*q,s*.08);G.stroke();
   if(v>0){G.globalAlpha=al*in_*v;G.fillStyle=RANK[i]<Math.round(LV[i<15?2:i<75?1:0]*reach(t))?'#d2404e':WARM;G.fill()}}
  row+=Math.ceil((b[1]-b[0])/cols)})}
/* seven days, round the clock: the 40 office hours are already lit, then nights and weekends fill */
function nights(w,h,top,bot,tall,al){var H=bot-top-60,cs=Math.min(w*.9/7,150),rh=H/24,x0=w/2-cs*3.5,y0=top+34,p=calm?1:cl((T-11.9)/1.9);
 for(var d=0;d<7;d++){G.globalAlpha=al;tx(['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][d],x0+(d+.5)*cs,y0-10,tall?12:16,DIM,'center','m');
  for(var k=0;k<24;k++){var off=d<5&&k>=9&&k<17,f=off?1:cl(p*1.35*8-(d+(k<9?k+7:k-17)/24)*1);G.globalAlpha=al*(.12+.88*f);G.fillStyle=f>0?WARM:'#3a4157';G.fillRect(x0+d*cs+3,y0+k*rh+1,cs-6,Math.max(2,rh-2))}}
 G.globalAlpha=al;tx('Midnight to midnight, all seven days',w/2,bot-4,tall?11:14,DIM,'center','m')}
/* METR trend: 40 hours doubling every 3.6 months is about 500 hours, or 12 to 13 work weeks, by the end of 2027 */
function months(w,h,top,bot,tall,al){var cols=tall?3:4,rows=12/cols,H=bot-top-56,bw=Math.min(w*.9/cols,H/rows*2.1),bh=H/rows,x0=w/2-cols*bw/2,p=calm?12:12*ez((T-15)/2.7);
 for(var m=0;m<12;m++){var X=x0+(m%cols)*bw+bw*.05,Y0=top+Math.floor(m/cols)*bh+20,cw=bw*.9/5,ch=(bh-34)/8;G.globalAlpha=al;tx('Week '+(m+1),X,Y0-5,tall?10:13,DIM,'left','m');
  for(var d=0;d<5;d++)for(var k=0;k<8;k++){var f=cl((p-m)*40-(d*8+k));G.globalAlpha=al*(.2+.8*f);G.fillStyle=f>0?WARM:'#3a4157';G.fillRect(X+d*cw,Y0+k*ch,cw-2,Math.max(1.5,ch-1.5))}}
 G.globalAlpha=al;tx(tall?'If METR\'s trend holds. Not a measurement.':'If METR\'s trend holds. A projection, not a measurement.',w/2,bot-2,tall?11:14,DIM,'center','m')}
/* three real before-and-afters */
var FACT=[[19,'2.5%','41%',2.5,41,'%','In thirteen months','Remote Labor Index'],[22,'A few %','Over 90%',4,90,'%','In under two years','Anthropic, SEC filing'],[25,'17%','43%',17,43,'%','In one year','Survey of CEOs']];
function stat(w,h,top,bot,tall){FACT.forEach(function(q,i){var t=T-q[0];if(t<0||t>=3)return;var al=ez(t/.35)*(1-ez((t-2.65)/.35)),p=calm?1:ez((t-.55)/1.1),v=q[3]+(q[4]-q[3])*p,cy=(top+bot)/2,big=Math.min(h*.3,w*(tall?.3:.2)),bw=Math.min(w*.8,900);
  G.globalAlpha=al;tx(p<.02?q[1]:p>=1?q[2]:(v<10?v.toFixed(1):Math.round(v))+q[5],w/2,cy+big*.18,p<.02&&i===1||p>=1&&i===1?big*.72:big,WARM);
  G.fillStyle='#232a3d';G.fillRect(w/2-bw/2,cy+big*.42,bw,12);G.fillStyle=WARM;G.fillRect(w/2-bw/2,cy+big*.42,bw*v/100,12);G.fillStyle=INK;G.fillRect(w/2-bw/2+bw*q[3]/100-1.5,cy+big*.42-7,3,26);
  G.globalAlpha=al*ez((t-1.3)/.4);tx(q[6],w/2,cy+big*.42+54,tall?20:28,INK);tx(q[7],w/2,cy+big*.42+84,tall?12:15,DIM,'center','m')})}
function week(w,h,top,bot,tall,al){ /* one work week, 5 days x 8 hours, filled by the longest task AI can finish */
 var K=[[2.4,.01],[4.9,.117],[6.7,5.33],[8.7,40]],v=0,yl='2022';K.forEach(function(k,i){if(T>=k[0]){var a=i?K[i-1][1]:0;v=a+(k[1]-a)*ez((T-k[0])/(i===3?1.9:.9));yl=['2022','2024','2025','2026'][i]}});
 var yh=Math.min(60,h*.08),H=bot-top-yh-60,cs=Math.min(w*.88/5,H/8*2.3),rh=Math.min(H/8,cs*.62),x0=w/2-cs*2.5,y0=top+yh+34;
 G.globalAlpha=al;tx(yl,w/2,top+yh*.75,yh,DIM);

 G.globalAlpha=al;tx(tall?'At least half the time (METR)':'Longest task it finishes at least half the time (METR)',w/2,y0+8*rh+20,tall?10.5:14,DIM,'center','m');
 for(var d=0;d<5;d++){G.globalAlpha=al;tx(['Mon','Tue','Wed','Thu','Fri'][d],x0+(d+.5)*cs,y0-10,tall?13:16,DIM,'center','m');
  for(var k=0;k<8;k++){var x=x0+d*cs+4,y=y0+k*rh+3,f=cl(v-(d*8+k));G.globalAlpha=al;G.strokeStyle='#3a4157';G.lineWidth=1.5;G.beginPath();G.roundRect(x,y,cs-8,rh-6,4);G.stroke();
   if(f>0){G.fillStyle=WARM;G.beginPath();G.roundRect(x,y,cs-8,Math.max(2,(rh-6)*f),f<.1?1:4);G.fill()}}}}
function homes(w,h,top,bot,tall,al){var f=cl((T-48.6)/10.6),yf=2026.5+4*f,y=Math.min(2030.5,Math.floor(yf*2)/2),s=street(R,y),pv=street(R,Math.max(2026,y-.5)),fr=(yf*2-Math.floor(yf*2))/.45,cols=tall?4:10,rows=20/cols,yh=Math.min(60,h*.075),cw=Math.min(w*.93/cols,(bot-top-yh)/rows/1.32),x0=w/2-cols*cw/2,hh=cw*1.27,y0=top+yh+Math.max(0,(bot-top-yh-rows*hh)/2);
 G.globalAlpha=al;tx(cap(lab(y)),w/2,top+yh*.75,yh,INK);
 for(var i=0;i<20;i++){var z=cw/60*.86,x=x0+(i%cols)*cw+cw*.07,yy=y0+Math.floor(i/cols)*hh,c=Math.min(2,(s.cnt[i]||0)+(s.loc[i]||0)),kid=s.kids.indexOf(i)>=0;
  G.save();G.translate(x,yy);G.scale(z,z);G.globalAlpha=al;
  G.fillStyle='#232a42';G.beginPath();G.moveTo(4,34);G.lineTo(30,10);G.lineTo(56,34);G.fill();G.fillStyle=['#39436a','#443f63','#34495f'][i%3];G.fillRect(8,33,44,35);G.fillStyle='#1c2236';G.fillRect(26,50,8,18);
  function win(X,Y0,W0,H0,c,l){G.fillStyle='#0b0e16';G.fillRect(X,Y0,W0,H0);if(l){G.globalAlpha=al*l;G.fillStyle=c;G.shadowColor=c;G.shadowBlur=16;G.fillRect(X,Y0,W0,H0);G.shadowBlur=0;G.globalAlpha=al}}
  var pc=Math.min(2,(pv.cnt[i]||0)+(pv.loc[i]||0)),fl=function(k){return c<k?1:pc<k&&fr<1&&y>2026?flick(i,fr):0};
  win(25,21,10,10,COOL,kid?1:0);win(12,45,11,12,WARM,fl(2));win(37,45,11,12,WARM,fl(1));
  if(i===4){G.globalAlpha=al*ez((T-48.6)/.8);tx('Sophie and Mark',30,5,8.4,INK,'center','m');G.globalAlpha=al}
  if(s.sale.indexOf(i)>=0){G.fillStyle=INK;G.fillRect(49,56,1.6,15);G.fillStyle='#d4566a';G.fillRect(39,50,22,11);tx('SALE',50,58.3,7,'#fff')}G.restore()}}
function card(w,h,top,bot,tall,al){G.globalAlpha=al;tx('A what-if from your answers, not a forecast',w/2,bot-2,tall?11:14,DIM,'center','m');var s=P.s,rows=[[Math.round(100*(1-P.e.n[0]))+'%','of first jobs left'],[s.lost+' of 24','office paychecks stopped'],[s.kids.length+' of 8','graduates back home']],H=(bot-top-70)/3,big=Math.min(H*.62,w*.13,110);
 rows.forEach(function(r,i){G.globalAlpha=al*ez((T-60.4-i*.7)/.6);var y=top+H*(i+.62);if(tall){tx(r[0],w/2,y,big*1.1,i===0?'#e07a86':i===1?WARM:COOL);tx(r[1],w/2,y+26,16,INK,'center','m')}else{tx(r[0],w/2-18,y,big,i===0?'#e07a86':i===1?WARM:COOL,'right');tx(r[1],w/2+18,y-big*.12,Math.min(24,w*.02),INK,'left','m')}})}
function tick(n){if(!on)return;T=Math.min(END,T+Math.min(.1,(n-last)/1000));last=n;if(T>=END)on=false;draw();if(on)requestAnimationFrame(tick)}
function go(){if(T>=END)T=0;on=true;last=performance.now();draw();requestAnimationFrame(tick)}
function openFilm(){if(!tour.hidden)endTour();stop();view();prep();CAP=story();T=0;capNow='';D.showModal();document.documentElement.style.overflow='hidden';(document.fonts?document.fonts.ready:Promise.resolve()).then(go)}
function closeFilm(){on=false;D.close()}
D.addEventListener('close',function(){on=false;document.documentElement.style.overflow='';$('f-watch').focus({preventScroll:true})});
$('f-watch').onclick=openFilm;$('fx').onclick=closeFilm;$('fchange').onclick=closeFilm;$('fagain').onclick=function(){T=0;go()};
$('fpp').onclick=function(){if(on){on=false;draw()}else go()};
$('fscr').addEventListener('input',function(){on=false;T=+this.value;draw()});
D.addEventListener('keydown',function(e){if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();$('fpp').click()}});
var rw=innerWidth;addEventListener('resize',function(){if(D.open)draw();if(innerWidth!==rw){rw=innerWidth;line();ai()}});
window.__f={set:function(a){setA(a);calc()},tot:function(y){return tot(R,y)+' ('+rng(y)+') first '+empty(yr(R,y))+' without spending '+tot(R0,y)},year:function(y){Y=y;view()},film:function(t){if(!D.open){openFilm()}on=false;T=t;prep();CAP=story();draw()},st:function(y){return street(R,y)},yr:function(y){return yr(R,y)}};
calc();
})();
'''.replace("__KIDS__", str(KIDS))
