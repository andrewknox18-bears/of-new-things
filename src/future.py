# "Follow the money": five answers -> a company, the money, a street, a check against the past, and a short film.
# One engine (F_run) feeds everything. Fixed rules, no randomness. Assumptions are listed in the rules drawer.
from street import house, KIDS

SL = [  # key, question, min, max, step, default, tag, help
 ("ceil","How much of a first office job can AI end up doing?",20,95,5,50,"Estimated","Today's best AI does <a href='https://labs.scale.com/leaderboard/rli'>2 in 5</a> paid freelance projects well enough. It was 1 in 40 thirteen months earlier."),
 ("adopt","When will half of companies really be using it for that?",2027,2036,1,2029,"Estimated","About a quarter of businesses <a href='https://www.census.gov/data/experimental-data-products/business-trends-and-outlook-survey.html'>say they use AI</a> at all. Most of those have barely started."),
 ("press","How hard do rivals and investors push companies to cut early?",0,10,1,5,"My guess","At 0, companies wait until the AI can do the work. At 10, they stop hiring years before it can."),
 ("back","Of every $100 saved, how much comes back as new paychecks?",0,100,10,40,"My guess","This is the whole argument between optimists and pessimists. Nobody has a good number."),
 ("rehire","Of people who lose a job, how many find one that pays the same?",0,100,10,50,"My guess","Within about a year."),
]

def html():
    s = "".join(f'''<div class="fs"><label for="f-{k}">{q}</label><div class="fsr"><input type="range" id="f-{k}" min="{a}" max="{b}" step="{st}" value="{d}"><output id="fo-{k}" for="f-{k}"></output></div><p><i class="{'g' if t=='My guess' else ''}">{t}</i>{h}</p></div>''' for k,q,a,b,st,d,t,h in SL)
    desks = ""
    for i in range(100):
        lv = "A manager's desk" if i<15 else "An experienced person's desk" if i<75 else "A first job"
        desks += f'<button type="button" tabindex="-1" class="dk tipon" id="dk{i}" data-h="{lv}" data-s="" data-b=""></button>' 
    dk = lambda a,b,l: f'<div class="dkl">{l}</div><div class="dks">{desks_slice(desks,a,b)}</div>'
    return f'''<div class="um-wide" id="street">
<h2 id="model">Follow the money</h2>
<p class="um-intro">Now you try it. Set five answers, see whether they fit what's already happened, then watch the future you picked. It isn't a forecast. It shows where your own assumptions lead.</p>
<div class="lab-panel">
<div class="stp"><span>Start from:</span><button type="button" data-p="50,2029,5,100,50">The money comes back</button><button type="button" data-p="50,2029,5,40,50">Some of it comes back</button><button type="button" data-p="75,2028,5,10,20">The street in this essay</button></div>
<div class="fgrid">
<div class="fsl">{s}<p class="fixed"><i>Measured</i>How fast AI improves isn't a slider. It's set to <a href="https://metr.org/blog/2026-11-20-q4-2026-capability-update/">METR's latest estimate</a>: the length of task it can finish doubles every 3.6 months.</p></div>
<div class="fch"><h3>First jobs, compared with a world without AI</h3><div id="f-line"></div>
<p class="fit" id="f-fit"></p>
<h3>Every combination of answers</h3><div id="f-hist"></div><p class="fit" id="f-range"></p></div>
</div>
<div class="film"><button type="button" id="f-watch">Watch it happen</button><span>A 45-second film of the future you just set</span></div>
<div class="sty"><button type="button" id="f-play">Play</button><input type="range" id="f-t" min="2022" max="2035" step="1" value="2030" aria-label="Year"><span id="f-yr">2026</span></div>
<div class="f3">
<section><h3>The company</h3><p class="fsub" id="f-co"></p>{dk(0,15,"Managers")}{dk(15,75,"Experienced")}{dk(75,100,"First jobs")}</section>
<section><h3>The money</h3><p class="fsub" id="f-mo"></p><div class="mb" id="f-bars"></div></section>
<section><h3>The street</h3><p class="fsub" id="f-st"></p><div class="scene"><div class="hss">{"".join(house(i) for i in range(20))}</div>
<div class="stkey"><span><i class="k1"></i>Upstairs: a graduate is back home</span><span><i class="k2"></i>Downstairs: paychecks coming in</span></div></div></section>
</div>
<p class="note">Hover or tap any desk or house to see why it changed. The company, the street and the people are made up.</p>
<details class="um-why"><summary>The rules, and which ones are guesses</summary>
<p>Nothing here is random, and AI doesn't decide any of it. Every number comes from fixed rules. <b>Most of those rules are assumptions I chose</b> to make the chain visible, not measurements.</p>
<ul>
<li><b>The company</b> has 100 office desks: 25 first jobs, 60 experienced people, 15 managers.</li>
<li><b>First jobs</b> shrink when AI can do the work and companies are using it, or earlier if they're being pushed to cut before it's ready.</li>
<li><b>Experienced jobs</b> follow a year or so later. AI can do a bit less than half as much of their work.</li>
<li><b>Managers</b> follow their teams, a year behind.</li>
<li><b>The money:</b> an experienced salary is about twice a first one, and a manager's is close to three times. What doesn't come back as paychecks splits 40/60 between lower prices and profits, which also pay the AI bills. New paychecks show up a year later, at the same level they were lost.</li>
<li><b>The street:</b> 24 office paychecks in 12 of the houses, and eight recent graduates. One is back home even in a normal year. If a house was bought recently on two salaries and one stops, it goes up for sale the next year.</li>
</ul>
<p><b>The check against the past</b> uses <a href="https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/">Stanford's payroll study</a>: young workers in the most AI-exposed jobs were about <a href="https://ai2.work/blog/entry-level-hiring-keeps-sinking-in-ai-exposed-jobs-stanford-finds">15% behind by mid-2025 and 19% by mid-2026</a>. A <a href="https://arxiv.org/pdf/2612.08082">second study</a> found about half that. I set the "push" slider's range knowing those numbers, so a match means your answers are possible, not that they're right. Neither study proves AI is the cause. Overhiring in 2021 and higher interest rates could explain part of it.</p>
<p><b>What it leaves out:</b> new kinds of companies, people who start something, government help, and what happens when so many customers lose income that companies feel it too. The first three would make it better. The last would make it worse.</p></details>
</div>
<p class="bridge">Move one slider: how much of the money comes back. Leave the AI exactly as good. <b>That's the difference between a bad year and a bad decade, and people decide it.</b></p>
</div>
<dialog id="film" aria-label="The future you set"><canvas id="fc"></canvas><div id="fcap" aria-live="polite"></div><div id="fend" hidden><button type="button" id="fagain">Watch again</button><button type="button" id="fchange">Change my answers</button></div>
<div class="fctl"><button type="button" id="fpp">Pause</button><input type="range" id="fscr" min="0" max="46" step="0.1" value="0" aria-label="Position in the film"><button type="button" id="fx">Close</button></div></dialog>'''

def desks_slice(d,a,b):
    p = d.split("</button>")
    return "</button>".join(p[a:b])+"</button>"

CSS = r'''
#street .lab-panel h3{font-family:var(--display);font-size:19px;line-height:1.25;margin:0 0 6px}
.fgrid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:40px}
.fs{padding:12px 0 10px;border-top:1px solid var(--line)} .fs:first-child{border-top:0;padding-top:0}
.fs label{display:block;font-size:17.5px;line-height:1.3;font-weight:600}
.fsr{display:flex;align-items:center;gap:14px;margin:7px 0 3px} .fsr input{flex:1;min-width:0;accent-color:var(--red)} .fsr output{font-family:var(--mono);font-size:15px;min-width:52px;text-align:right}
.fs p,.fixed{font-size:14.5px;line-height:1.4;color:var(--mute);margin:0}
.fs i,.fixed i{font-style:normal;font-family:var(--mono);font-size:11.5px;border:1px solid var(--strong);border-radius:3px;padding:1px 6px;margin-right:8px;color:var(--soft)} .fs i.g{border-color:var(--red);color:var(--red)}
.fixed{border-top:1px solid var(--line);padding-top:12px}
.fch svg{display:block;width:100%;height:auto;overflow:visible} .fch text{font-family:var(--mono);font-size:12.5px;fill:var(--mute)} .fch h3+div{margin-bottom:4px}
.fit{font-size:16.5px;line-height:1.4;margin:4px 0 22px;color:var(--soft);min-height:2.8em} #f-range{margin-bottom:0}
.film{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin:26px 0 22px;padding:20px 0;border-top:1px solid var(--strong);border-bottom:1px solid var(--strong)}
.film button{font-family:var(--display);font-weight:600;font-size:23px;padding:13px 28px;background:var(--red);color:var(--paper);border:0;border-radius:4px;cursor:pointer} .film span{color:var(--soft);font-size:17px}
.film button:focus-visible,.sty button:focus-visible,#film button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.stp{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:baseline;margin:0 0 20px;font-family:var(--mono);font-size:13px;color:var(--mute)}
.stp button{font:inherit;background:none;border:0;padding:4px 0;color:var(--ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer} .stp button[aria-pressed=true]{color:var(--red);font-weight:500}
.sty{display:flex;align-items:center;gap:14px;margin:0 0 20px;font-family:var(--mono);font-size:15px} .sty input{flex:1;min-width:0;accent-color:var(--red)}
.sty button{font-family:var(--mono);font-size:14px;min-width:92px;padding:9px 16px;border-radius:4px;border:1px solid var(--ink);background:none;color:var(--ink);cursor:pointer}
.f3 section{padding:0;margin:0;border:0}
#street .lab-panel>.note{margin-top:18px}
.f3{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,3fr) minmax(0,5fr);gap:32px}
.fsub{font-size:16px;line-height:1.38;color:var(--soft);margin:0 0 12px;min-height:4.2em}
.dkl{font-family:var(--mono);font-size:12px;color:var(--mute);margin:8px 0 4px} .dks{display:grid;grid-template-columns:repeat(15,minmax(0,1fr));gap:4px}
.dk{aspect-ratio:1;padding:0;border:1px solid var(--ink);background:var(--ink);border-radius:2px;cursor:pointer;transition:background .4s,border-color .4s;min-width:0} .dk.off{background:transparent;border-color:var(--strong)} .dk.hl{outline:3px solid var(--red);outline-offset:1px}
.mb div{margin:0 0 14px} .mb b{display:flex;justify-content:space-between;gap:8px;font-size:15.5px;font-weight:600} .mb b span{font-family:var(--mono);font-weight:500} .mb i{display:block;height:16px;margin-top:4px;border-radius:0 4px 4px 0;background:var(--c);width:var(--w);transition:width .4s;min-width:1px}
.scene{background:#10141f;color:#ece6d8;border-radius:6px;padding:16px 14px 12px} .hss{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:12px 4px;margin:0 0 12px}
.hs{background:none;border:0;padding:0;margin:0;cursor:pointer;display:block} .hs svg{display:block;width:100%;overflow:visible} .hs:focus-visible{outline:2px solid #ffd27a;outline-offset:2px}
.w{fill:#ffcf70;transition:fill .45s} .w.up{fill:#10141f} .hs.kid .up{fill:#8fd6ff} .hs.x1 .b,.hs.x2 .b,.hs.x2 .a{fill:#10141f} .sale{opacity:0;transition:opacity .45s} .hs.fs1 .sale{opacity:1}
.stkey{display:flex;flex-wrap:wrap;gap:4px 18px;font-family:var(--mono);font-size:12px;color:#b9b3a6} .stkey i{display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:-1px} .k1{background:#8fd6ff}.k2{background:#ffcf70}
#film{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#0b0e16;color:#f1ece0;overflow:hidden} #film::backdrop{background:#0b0e16}
#fc{position:absolute;inset:0;width:100%;height:100%} #fcap{position:absolute;left:6%;right:6%;top:6%;font-family:var(--display);font-weight:600;font-size:clamp(25px,3.7vw,50px);line-height:1.16;text-align:center;text-wrap:balance}
#fend{position:absolute;left:0;right:0;bottom:94px;text-align:center} #fend[hidden]{display:none}
#film button{font-family:var(--mono);font-size:14px;background:none;border:1px solid #6d6a63;color:#f1ece0;border-radius:4px;padding:10px 16px;margin:4px;cursor:pointer} #fend #fagain{background:#f1ece0;color:#10141f}
.fctl{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:12px;padding:12px 18px 16px} .fctl input{flex:1;min-width:0;accent-color:#ffcf70}
@media (max-width:860px){.fgrid,.f3{grid-template-columns:minmax(0,1fr);gap:28px}.fsub{min-height:0}.scene .hss{grid-template-columns:repeat(5,minmax(0,1fr))}.film button{width:100%}.dks{gap:5px}}
@media (prefers-reduced-motion:reduce){.w,.sale,.dk,.mb i{transition:none}}
'''

JS = r'''
(function(){
var $=function(i){return document.getElementById(i)},LV=[[25,.6],[60,1.1],[15,1.6]],PAY=105;
var KIDS=__KIDS__,TH=[.8125,.6875,.5625,.4375,.3125,.1875,.0625,.9375];
var LOSS=[0,8,5,4,9,10,12,6,15,14,18,17],RECENT=[0,5,9,12,15,18],LOCAL=[3,11];
var NAMES=['ceil','adopt','press','back','rehire'];
/* ---------- engine ---------- */
function lg(x){return 1/(1+Math.exp(-x))}
function cap(t){return 1/(1+Math.pow(Math.pow(2,-(t-2026.3)*12/3.6),.8))}
function run(o){var mid=o.adopt-.15*o.press,c=o.ceil/100,b=o.back/100,R=[];
 function use(t){return lg((t-mid)/1.1)}
 for(var i=0;i<=52;i++){var t=2022.5+i/4,p=R[Math.max(0,i-4)],
  early=.035*o.press*Math.min(1,Math.max(0,(t-2022.9)/2.6)),
  g1=Math.max(early,cap(t)*c*use(t)),g2=t>2024?cap(t-1)*c*.45*use(t-1.5):0,
  g=[g1,g2,.9*(p?(25*p.g[0]+60*p.g[1])/85:0)],bk=p?p.g:[0,0,0],
  n=g.map(function(x,j){return Math.max(0,x-b*bk[j])});
  R.push({t:t,g:g,n:n,early:early>=g1,saved:LV.reduce(function(s,l,j){return s+[25,60,15][j]*l[1]*g[j]},0)/PAY*100,
   stop:(60*n[1]+15*n[2])/75*(1-o.rehire/100)})}
 return R}
function yr(R,y){return R[Math.min(52,Math.round((y-2022)*4))]}
function street(R,y){var J=1-yr(R,y).n[0],land=.85*J,m=0,pm=0;
 for(var k=2022;k<=y;k++){pm=m;m=Math.max(m,Math.round(24*yr(R,k).stop))}
 var cnt={},pc={},i;for(i=0;i<m;i++)cnt[LOSS[i%12]]=(cnt[LOSS[i%12]]||0)+1;for(i=0;i<pm;i++)pc[LOSS[i%12]]=1;
 return {y:y,J:J,kids:KIDS.filter(function(h,i){return land<TH[i]}),lost:m,cnt:cnt,sale:RECENT.filter(function(h){return pc[h]}),slow:m>=5}}
/* desks: 0-14 managers, 15-74 experienced, 75-99 first jobs; fixed emptying order */
function ord(a,n,s){var r=[];for(var i=0;i<n;i++)r.push(a+(i*s+3)%n);return r}
var DO=[ord(75,25,7),ord(15,60,17),ord(0,15,4)];
function empty(r){return r.n.map(function(x,j){return Math.round(LV[j][0]*x)})}
var o={ceil:50,adopt:2029,press:5,back:40,rehire:50},R,Y=2030,timer=null;
/* ---------- charts ---------- */
var NS='http://www.w3.org/2000/svg';
function chart(id,w,h,label){var b=$(id);b.textContent='';var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 '+w+' '+h);s.setAttribute('role','img');s.setAttribute('aria-label',label);b.appendChild(s);
 return function(t,a,x){var e=document.createElementNS(NS,t);for(var k in a)k==='style'?e.style.cssText=a[k]:e.setAttribute(k,a[k]);if(x!=null)e.textContent=x;s.appendChild(e);return e}}
function line(){var W=Math.max(300,Math.min(620,$('f-line').clientWidth||560)),H=W<420?240:270,l=42,r=96,t=14,b=28,a=chart('f-line',W,H,'First jobs and experienced jobs as a percent of a world without AI, 2022 to 2035'),
 X=function(v){return l+(v-2022.5)/13*(W-l-r)},Yy=function(v){return H-b-v/110*(H-t-b)};
 [0,50,100].forEach(function(v){a('line',{x1:l,x2:W-r,y1:Yy(v),y2:Yy(v),style:'stroke:var(--line)'});a('text',{x:l-7,y:Yy(v)+4,'text-anchor':'end'},v+'%')});
 [2022,2026,2030,2035].forEach(function(v){a('text',{x:X(v+.5),y:H-8,'text-anchor':'middle'},v)});
 a('line',{x1:X(Y+.5),x2:X(Y+.5),y1:t,y2:H-b,style:'stroke:var(--mute);stroke-dasharray:3 3'});
 function path(j,st){a('path',{d:R.map(function(q,i){return (i?'L':'M')+X(q.t).toFixed(1)+' '+Yy(100*(1-q.n[j])).toFixed(1)}).join(''),fill:'none',style:st})}
 path(1,'stroke:var(--teal);stroke-width:2.5');path(0,'stroke:var(--red);stroke-width:3.5');
 var e=R[52],y0=Yy(100*(1-e.n[0])),y1=Yy(100*(1-e.n[1]));if(Math.abs(y0-y1)<30){var m=(y0+y1)/2;y0=m+15;y1=m-15}
 function lab(y,n,v,c){a('text',{x:W-r+9,y:y-1,style:'fill:var(--ink);font-weight:500'},n);a('text',{x:W-r+9,y:y+14,style:'fill:'+c},Math.round(v)+'%')}
 lab(y0,'First jobs',100*(1-e.n[0]),'var(--red)');lab(y1,'Experienced',100*(1-e.n[1]),'var(--teal)');
 a('line',{x1:X(2026.5),x2:X(2026.5),y1:Yy(90.5),y2:Yy(81),style:'stroke:var(--ink);stroke-width:2'});
 [[2025.5,85],[2026.5,81],[2026.5,90.5]].forEach(function(p){a('circle',{cx:X(p[0]),cy:Yy(p[1]),r:5,style:'fill:var(--ink);stroke:var(--paper-2);stroke-width:2'})});
 a('circle',{cx:l+6,cy:Yy(14)-4,r:5,style:'fill:var(--ink)'});a('text',{x:l+18,y:Yy(14)},'What two studies found so far')}
var ALL=null;
function fits(g25,g26){return g26>=.085&&g26<=.205&&g25>=.07&&g25<=.17}
function all(){ALL=[];[30,45,60,75,90].forEach(function(c){[2027,2029,2031,2033,2035].forEach(function(a){[0,2,4,6,8,10].forEach(function(p){[0,25,50,75,100].forEach(function(b){[0].forEach(function(){
 var q=run({ceil:c,adopt:a,press:p,back:b,rehire:50});ALL.push({v:100*(1-q[52].n[0]),b:b,f:fits(q[12].n[0],q[16].n[0])})})})})})})}
function hist(){if(!ALL)all();var W=Math.max(300,Math.min(620,$('f-hist').clientWidth||560)),H=150,l=8,b=30,n=20,A=[],F=[],i;for(i=0;i<n;i++){A[i]=0;F[i]=0}
 ALL.forEach(function(q){var k=Math.min(n-1,Math.floor(q.v/5));A[k]++;if(q.f)F[k]++});
 var mx=Math.max.apply(0,A),a=chart('f-hist',W,H,'How many combinations of answers lead to each level of first jobs in 2035'),bw=(W-2*l)/n,sc=function(v){return v/mx*(H-b-22)};
 for(i=0;i<n;i++){a('rect',{x:l+i*bw+1,y:H-b-sc(A[i]),width:bw-2,height:sc(A[i]),rx:2,style:'fill:var(--strong)'});if(F[i])a('rect',{x:l+i*bw+1,y:H-b-sc(F[i]),width:bw-2,height:sc(F[i]),rx:2,style:'fill:var(--ink)'})}
 var v=100*(1-R[52].n[0]),x=l+Math.min(99.5,v)/100*(W-2*l);a('line',{x1:x,x2:x,y1:14,y2:H-b,style:'stroke:var(--red);stroke-width:3'});
 a('text',{x:Math.max(26,Math.min(W-26,x)),y:10,'text-anchor':'middle',style:'fill:var(--red);font-weight:500'},'Yours');
 a('text',{x:l,y:H-9},'No first jobs left');a('text',{x:W-l,y:H-9,'text-anchor':'end'},'Same as without AI');if(W>420)a('text',{x:W/2,y:H-9,'text-anchor':'middle'},'in 2035');
 var f=ALL.filter(function(q){return q.f}),s=f.map(function(q){return q.v}).sort(function(p,q){return p-q}),full=f.filter(function(q){return q.b===100}).length;
 $('f-range').textContent='I ran '+ALL.length+' combinations of the first four answers. '+f.length+' fit what\'s happened so far (dark). In most of those, first jobs in 2035 are somewhere between '+Math.round(s[Math.floor(s.length*.1)])+'% and '+Math.round(s[Math.floor(s.length*.9)])+'% of normal. '+(full===0?'None of them has':full===1?'Only one of them has':'Only '+full+' of them have')+' all the money coming back. These aren\'t odds.'}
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
function emptied(){firstGone={};for(var y=2022;y<=2035;y++){var e=empty(yr(R,y));e.forEach(function(k,j){for(var i=0;i<k;i++){var d=DO[j][i];if(!(d in firstGone))firstGone[d]=y}})}}
function deskFor(h,s){if(KIDS.indexOf(h)>=0&&s.kids.indexOf(h)>=0&&!s.cnt[h])return DO[0][KIDS.indexOf(h)];if(h===4)return DO[2][0];return DO[1][LOSS.indexOf(h)]}
var W9=['No','One','Two','Three','Four','Five','Six','Seven','Eight'];
function word(n){return W9[n]||String(n)}
function money(r){var s=r.saved,b=s*o.back/100,k=s-b;return [b,k*.4,k*.6]}
function view(){var r=yr(R,Y),e=empty(r),off={},s=street(R,Y);
 e.forEach(function(k,j){for(var i=0;i<k;i++)off[DO[j][i]]=1});
 for(var d=0;d<100;d++){var el=$('dk'+d),j=d<15?2:d<75?1:0,x=!!off[d];el.classList.toggle('off',x);el.dataset.s=Y+' · '+(x?'empty since '+firstGone[d]:'filled');
  el.dataset.b=!x?(firstGone[d]&&firstGone[d]<Y?'It emptied for a while, then the work came back.':'Someone still sits here.'):j===0?(r.early?'Nobody was fired. The company stopped hiring before the AI could really do the job.':'AI does the work this person would have learned on.'):j===1?'They left, or were let go, and the job went with them.':'There aren\'t enough people left to manage.'}
 var n=e[0]+e[1]+e[2];
 $('f-co').textContent=n?n+' of 100 desks are empty: '+e[0]+' first jobs, '+e[1]+' experienced, '+e[2]+(e[2]===1?' manager.':' managers.'):'All 100 desks are filled.';
 var m=money(r),lab=['New paychecks','Lower prices','Profits and AI bills'],col=['var(--teal)','var(--mute)','var(--red)'];
 $('f-mo').textContent=r.saved<1?'Almost nothing has been saved yet.':'AI does work that used to earn $'+Math.round(r.saved)+' of every $100 in salaries. Here\'s where that money goes.';
 $('f-bars').innerHTML=lab.map(function(l,i){return '<div><b>'+l+'<span>$'+m[i].toFixed(m[i]<10?1:0)+'</span></b><i style="--c:'+col[i]+';--w:'+Math.min(100,m[i]*2)+'%"></i></div>'}).join('');
 baseH.forEach(function(b,i){var h=$('hs'+i),c=Math.min(2,(s.cnt[i]||0)+(s.slow&&LOCAL.indexOf(i)>=0?1:0)),kid=s.kids.indexOf(i)>=0,sale=s.sale.indexOf(i)>=0;
  h.classList.toggle('kid',kid);h.classList.toggle('x1',c===1);h.classList.toggle('x2',c===2);h.classList.toggle('fs1',sale);
  var st=[kid?'graduate back home':'',c?(LOCAL.indexOf(i)>=0?'business is slow':c===2?'both paychecks stopped':'one paycheck stopped'):'',sale?'for sale':''].filter(Boolean).join(', ');
  h.dataset.s=Y+' · '+(st||'doing fine');
  h.dataset.b=b+(c&&LOCAL.indexOf(i)>=0?' Fewer people with office paychecks means fewer customers.':c?' A desk emptied, so a window went dark. The desk is outlined.':kid?' There was a first job with their name on it. The desk is outlined.':'');
  h.setAttribute('aria-label',h.dataset.h+', '+h.dataset.s)});
 $('f-st').textContent=word(s.kids.length)+' of 8 graduates '+(s.kids.length===1?'is':'are')+' back home. '+(s.lost?s.lost+' of 24 office paychecks '+(s.lost===1?'has':'have')+' stopped.':'Every office paycheck is coming in.')+(s.sale.length?' '+word(s.sale.length)+(s.sale.length===1?' house is':' houses are')+' for sale.':'');
 $('f-t').value=Y;$('f-yr').textContent=Y;$('f-play').textContent=timer?'Pause':Y===2035?'Replay':'Play';line()}
function hl(i){document.querySelectorAll('.dk.hl').forEach(function(d){d.classList.remove('hl')});if(i==null)return;var s=street(R,Y);if((s.cnt[i]||s.kids.indexOf(i)>=0)&&LOCAL.indexOf(i)<0){var d=$('dk'+deskFor(i,s));if(d&&d.classList.contains('off'))d.classList.add('hl')}}
document.querySelectorAll('.hs').forEach(function(h,i){['pointerenter','focus','click'].forEach(function(ev){h.addEventListener(ev,function(){hl(i)})});['pointerleave','blur'].forEach(function(ev){h.addEventListener(ev,function(e){if(e.pointerType!=='touch')hl(null)})})});
function show(k,v){return k==='adopt'?v:k==='press'?v+'/10':k==='back'?'$'+v:v+'%'}
function calc(){R=run(o);emptied();NAMES.forEach(function(k){$('f-'+k).value=o[k];$('fo-'+k).textContent=show(k,o[k])});
 var key=NAMES.map(function(k){return o[k]}).join();document.querySelectorAll('.stp button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.p===key)});fit();hist();view()}
NAMES.forEach(function(k){$('f-'+k).addEventListener('input',function(){o[k]=+this.value;calc()})});
document.querySelectorAll('.stp button').forEach(function(b){b.onclick=function(){b.dataset.p.split(',').forEach(function(v,i){o[NAMES[i]]=+v});calc()}});
function stop(){clearInterval(timer);timer=null}
$('f-play').onclick=function(){if(timer){stop();view();return}if(Y===2035)Y=2022;timer=setInterval(function(){Y++;if(Y>=2035){Y=2035;stop()}view()},900);view()};
$('f-t').addEventListener('input',function(){stop();Y=+this.value;view()});
/* ---------- film ---------- */
var D=$('film'),C=$('fc'),G=C.getContext('2d'),T=0,END=46,on=false,last=0,capNow='',calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var WARM='#ffcf70',COOL='#8fd6ff',INK='#f1ece0',DIM='#8d897f';
function cl(x){return Math.max(0,Math.min(1,x))} function ez(x){x=cl(x);return x*x*(3-2*x)} function mix(a,b,t){return a+(b-a)*t}
function rnd(i){var x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)}
function font(s,f){G.font=(f==='m'?'500 ':'700 ')+s+'px '+(f==='m'?'"IBM Plex Mono",monospace':'Fraunces,Georgia,serif')}
function tx(s,x,y,sz,c,al,f){font(sz,f);G.fillStyle=c;G.textAlign=al||'center';G.fillText(s,x,y)}
var goneAt=[];
function prep(){ /* when each desk empties for good on this run, in film years */
 goneAt=[];for(var j=0;j<3;j++)for(var i=0;i<LV[j][0];i++){var at=null;for(var q=0;q<=52;q++){if(Math.round(LV[j][0]*R[q].n[j])>i){if(at==null)at=R[q].t}else at=null}goneAt[DO[j][i]]=at}}
var P={};
function story(){var e=R[52],m=money(e),s=street(R,2035),em=empty(e),n=em[0]+em[1]+em[2],team=Math.max(1,Math.round(9*(1-(25*e.n[0]+60*e.n[1])/85))),ok=s.lost<2&&n<6;P={e:e,m:m,s:s,n:n,team:team,ok:ok};
 var big=m[0]>=m[2]?0:2,now=yr(R,2026).n[0];
 return [[0,3.2,'This is the future you picked.'],[3.2,6,'One company. A hundred desks.'],
 [6,9.6,now>.05?'The first jobs go quiet first. Nobody\'s fired. They just stop hiring.':'At first, nothing looks different.'],
 [9.6,13.4,e.n[1]>=.08?'Then the people who would have trained them.':'The experienced people mostly stay.'],
 [13.4,16.6,team<=7?'A team of nine is now a team of '+['','one','two','three','four','five','six','seven'][team]+'.':'The teams stay together.'],
 [16.6,19,n?'By 2035, '+n+' of 100 desks are empty.':'By 2035, every desk is filled.'],
 [19,23,'Every one of those desks was a salary. So where did the money go?'],
 [23,29,m[0]>m[2]?'Most of it came back as somebody else\'s paycheck.':m[0]>=.3*e.saved?'Some of it came back as paychecks. More of it didn\'t.':'Almost none of it came back as paychecks.'],
 [29,32,'Those paychecks lived somewhere.'],
 [32,35.4,s.kids.length>=3?'\u201cIt\'s just a tough market.\u201d':'\u201cSophie got an offer!\u201d'],
 [35.4,38.4,s.lost>=4?'\u201cBad luck about Mark.\u201d':s.lost>=1?'\u201cBad luck about the Nguyens.\u201d':'\u201cRemember when everyone was panicking?\u201d'],
 [38.4,41,s.sale.length>=3?'\u201cIt\'s been a slow spring.\u201d':s.kids.length>=3?'\u201cKids these days take longer.\u201d':'\u201cBusy spring.\u201d'],
 [41,46,ok?'Same machines. The money came back as work.':'From the inside, it all looked like bad luck.']]}
var CAP=[];
function draw(){var w=C.clientWidth,h=C.clientHeight,d=Math.min(2,devicePixelRatio||1);if(C.width!==Math.round(w*d)||C.height!==Math.round(h*d)){C.width=Math.round(w*d);C.height=Math.round(h*d)}
 G.setTransform(d,0,0,d,0,0);G.globalAlpha=1;G.fillStyle='#0b0e16';G.fillRect(0,0,w,h);
 var tall=h>w,top=h*.24,bot=h-88,c='';CAP.forEach(function(q){if(T>=q[0]&&T<q[1]||q[1]===END&&T>=END)c=q[2]});if(c!==capNow){capNow=c;$('fcap').textContent=c}
 var a1=ez((T-2.6)/1.2)*(1-ez((T-18.4)/1)),a2=ez((T-19)/1)*(1-ez((T-28.4)/.9)),a3=ez((T-29)/1)*(1-ez((T-40.6)/.8)),a4=ez((T-41.2)/1);
 if(a1>.01)company(w,h,top,bot,tall,a1);if(a2>.01)flow(w,h,top,bot,tall,a2);if(a3>.01)homes(w,h,top,bot,tall,a3);if(a4>.01)card(w,h,top,bot,tall,a4);G.globalAlpha=1;
 $('fend').hidden=T<END;$('fscr').value=T;$('fpp').textContent=on?'Pause':T>=END?'Replay':'Play'}
function company(w,h,top,bot,tall,al){var y=2022.5+13*cl((T-6)/10.4),cols=tall?10:15,rows=tall?11:7,yh=Math.min(64,h*.08),H=bot-top-yh-10,s=Math.min((w*.9)/cols,H/(rows+1)),x0=w/2-cols*s/2,y0=top+yh+8;
 G.globalAlpha=al;tx(String(Math.min(2035,Math.floor(y))),w/2,top+yh*.8,yh,DIM);
 var gap=s*.35,row=0;[[0,15],[15,75],[75,100]].forEach(function(b,k){for(var i=b[0];i<b[1];i++){var n=i-b[0],cx=x0+(n%cols+.5)*s,cy=y0+(row+Math.floor(n/cols)+.5)*s+k*gap,g=goneAt[i],in_=ez((T-3-rnd(i)*1.6)/.5),out=g==null?0:cl((y-g-rnd(i)*.24)/.35),r=s*.33;
   G.globalAlpha=al*in_;G.strokeStyle='#3a4157';G.lineWidth=1.5;G.beginPath();G.roundRect(cx-r,cy-r,2*r,2*r,s*.08);G.stroke();
   G.globalAlpha=al*in_*(1-out);G.fillStyle=WARM;G.fill();
   if(g!=null&&!calm){var f=(y-g-rnd(i)*.24)/1.5;if(f>0&&f<1){G.globalAlpha=al*(1-f);G.beginPath();G.arc(cx+Math.sin(f*5+i)*s*.2,cy-f*s*3.2,s*.13,0,7);G.fill()}}}
  row+=Math.ceil((b[1]-b[0])/cols)})}
function flow(w,h,top,bot,tall,al){var m=P.m,tot=P.e.saved,p=ez((T-20.5)/6.5),lab=tall?['New pay','Prices','Profits']:['New paychecks','Lower prices','Profits and AI bills'],col=['#7fc1b3','#a9a59b','#e07a86'],cw=Math.min(w*.29,330),fs=tall?17:22,base=bot-fs*2-26,maxh=base-top-(tall?66:84),N=Math.round(tot*3),mm=Math.max(m[0],m[1],m[2],8);
 for(var k=0;k<3;k++){var cx=w/2+(k-1)*cw,v=m[k]*p,bh=Math.max(2,maxh*v/mm),bw=cw*.62;G.globalAlpha=al;G.fillStyle=col[k];G.beginPath();G.roundRect(cx-bw/2,base-bh,bw,bh,[6,6,0,0]);G.fill();tx('$'+Math.round(v),cx,base-bh-14,tall?34:52,INK);tx(lab[k],cx,base+fs*1.5,fs,DIM,'center','m');}
 if(!calm){for(var i=0;i<N;i++){var u=rnd(i+.5)*tot,k=u<m[0]?0:u<m[0]+m[1]?1:2,st=20.3+rnd(i*3.3)*5.6,f=(T-st)/1.3;if(f<=0||f>=1)continue;var cx=w/2+(k-1)*cw+(rnd(i*7.1)-.5)*cw*.5,sx=w*(.2+.6*rnd(i*1.9));G.globalAlpha=al*Math.min(1,f*5);G.fillStyle=WARM;G.beginPath();G.arc(mix(sx,cx,ez(f)),mix(top-10,base-maxh*m[k]*p/mm,f*f),tall?3.5:5,0,7);G.fill()}}
 G.globalAlpha=al*ez((T-26)/1);tx('out of every $100 in salaries',w/2,bot+4,tall?13:16,DIM,'center','m')}
function homes(w,h,top,bot,tall,al){var f=cl((T-31.4)/9),yf=2026+9*f,y=Math.min(2035,Math.floor(yf)),s=street(R,y),cols=tall?4:10,rows=20/cols,yh=Math.min(60,h*.075),cw=Math.min(w*.93/cols,(bot-top-yh)/rows/1.32),x0=w/2-cols*cw/2,hh=cw*1.27,y0=top+yh+Math.max(0,(bot-top-yh-rows*hh)/2);
 G.globalAlpha=al;tx(String(y),w/2,top+yh*.75,yh,DIM);
 for(var i=0;i<20;i++){var z=cw/60*.86,x=x0+(i%cols)*cw+cw*.07,yy=y0+Math.floor(i/cols)*hh,c=Math.min(2,(s.cnt[i]||0)+(s.slow&&LOCAL.indexOf(i)>=0?1:0)),kid=s.kids.indexOf(i)>=0;
  G.save();G.translate(x,yy);G.scale(z,z);G.globalAlpha=al;
  G.fillStyle='#232a42';G.beginPath();G.moveTo(4,34);G.lineTo(30,10);G.lineTo(56,34);G.fill();G.fillStyle=['#39436a','#443f63','#34495f'][i%3];G.fillRect(8,33,44,35);G.fillStyle='#1c2236';G.fillRect(26,50,8,18);
  function win(X,Y0,W0,H0,c,l){G.fillStyle=l?c:'#0b0e16';if(l){G.shadowColor=c;G.shadowBlur=14}G.fillRect(X,Y0,W0,H0);G.shadowBlur=0}
  win(25,21,10,10,COOL,kid);win(12,45,11,12,WARM,c<2);win(37,45,11,12,WARM,c<1);
  if(s.sale.indexOf(i)>=0){G.fillStyle=INK;G.fillRect(49,56,1.6,15);G.fillStyle='#d4566a';G.fillRect(39,50,22,11);tx('SALE',50,58.3,7,'#fff')}G.restore()}}
function card(w,h,top,bot,tall,al){var s=P.s,rows=[[Math.round(100*(1-P.e.n[0]))+'%','of first jobs left'],[s.lost+' of 24','office paychecks stopped'],[s.kids.length+' of 8','graduates back home']],H=(bot-top-70)/3,big=Math.min(H*.62,w*.13,110);
 rows.forEach(function(r,i){G.globalAlpha=al*ez((T-41.6-i*.7)/.7);var y=top+H*(i+.62);if(tall){tx(r[0],w/2,y,big*1.1,i===0?'#e07a86':i===1?WARM:COOL);tx(r[1],w/2,y+26,16,INK,'center','m')}else{tx(r[0],w/2-18,y,big,i===0?'#e07a86':i===1?WARM:COOL,'right');tx(r[1],w/2+18,y-big*.12,Math.min(24,w*.02),INK,'left','m')}})}
function tick(n){if(!on)return;T=Math.min(END,T+Math.min(.1,(n-last)/1000));last=n;if(T>=END)on=false;draw();if(on)requestAnimationFrame(tick)}
function go(){if(T>=END)T=0;on=true;last=performance.now();draw();requestAnimationFrame(tick)}
function openFilm(){stop();view();prep();CAP=story();T=0;capNow='';D.showModal();document.documentElement.style.overflow='hidden';(document.fonts?document.fonts.ready:Promise.resolve()).then(go)}
function closeFilm(){on=false;D.close()}
D.addEventListener('close',function(){on=false;document.documentElement.style.overflow='';$('f-watch').focus({preventScroll:true})});
$('f-watch').onclick=openFilm;$('fx').onclick=closeFilm;$('fchange').onclick=closeFilm;$('fagain').onclick=function(){T=0;go()};
$('fpp').onclick=function(){if(on){on=false;draw()}else go()};
$('fscr').addEventListener('input',function(){on=false;T=+this.value;draw()});
D.addEventListener('keydown',function(e){if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();$('fpp').click()}});
var rw=innerWidth;addEventListener('resize',function(){if(D.open)draw();if(innerWidth!==rw){rw=innerWidth;line();hist()}});
window.__f={set:function(a){a.forEach(function(v,i){o[NAMES[i]]=v});calc()},year:function(y){Y=y;view()},film:function(t){if(!D.open){openFilm()}on=false;T=t;prep();CAP=story();draw()},st:function(y){return street(R,y)},yr:function(y){return yr(R,y)}};
calc();
})();
'''.replace("__KIDS__", str(KIDS))
