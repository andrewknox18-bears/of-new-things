# "Run the street": 20 houses, three questions, 2026-2035. Fixed rules, no randomness.
# Jobs math comes from the full model (umE in the main script). The street rules are illustrative and listed in the drawer.
from html import escape as e
# (who, kind, note)  kind: d = two desk paychecks, l = local business, o = other work or retired
H = [
 ("The Nguyens","d","Two office paychecks. Bought at the top of the market.",0),
 ("A retired couple","o","Paid off the house years ago.",0),
 ("A nurse and a teacher","o","Neither job is done at a desk.",1),
 ("The deli owner","l","Opens at 5 a.m. for the train crowd.",0),
 ("Mark's house","d","In 2026, Mark runs a nine-person finance team at an insurance company. His wife has an office job too. Sophie is their daughter.",1),
 ("The Okafors","d","Two office paychecks. Bought two years ago, at 6.8%.",0),
 ("The Millers","d","Two office paychecks, one in marketing.",1),
 ("A plumber","o","Booked three weeks out.",0),
 ("Simon's house","d","Two office paychecks. Simon is a year older than Sophie, same major, same kind of school.",1),
 ("A young couple","d","Two office paychecks. First house, thirty-year loan.",0),
 ("The Russos","d","Two office paychecks, one in accounting.",1),
 ("The contractor","l","Does kitchens for half the street.",0),
 ("The Patels","d","Two office paychecks. Bought last spring.",1),
 ("A widow","o","Has lived here since 1981.",0),
 ("The Cohens","d","Two office paychecks, one in legal.",1),
 ("The Garcias","d","Two office paychecks. Stretched to get into the school district.",0),
 ("A firefighter's family","o","City job, city pension.",0),
 ("The Walshes","d","Two office paychecks, one in HR.",1),
 ("A new family","d","Two office paychecks. Moved out from the city.",0),
 ("Two teachers","o","They work at the school up the road.",0),
]
KIDS = [4,8,10,6,12,14,17,2]              # order in which graduates end up back home (Sophie first)
LOSS = [0,4,5,8,9,10,12,6,15,14,18,17]    # order in which office paychecks stop
RECENT = [0,5,9,12,15,18]                 # bought recently on two office salaries
OUT = "#10141f"

def house(i):
    n,k,note,kid = H[i]
    hue = ["#333c5c","#3b3a58","#2f4256"][i%3]
    lw = lambda x,c: f'<rect class="w {c}" x="{x}" y="45" width="11" height="12"/>'
    return (f'<button type="button" class="hs tipon" id="hs{i}" data-h="{e(n)}" data-s="" data-b="{e(note)}">'
      f'<svg viewBox="0 0 60 74" aria-hidden="true"><path d="M4 34 30 10 56 34z" fill="#1c2236"/><rect x="8" y="33" width="44" height="35" fill="{hue}"/>'
      f'<rect class="w up" x="25" y="21" width="10" height="10"/>{lw(12,"a")}{lw(37,"b")}<rect x="26" y="50" width="8" height="18" fill="#1c2236"/>'
      f'<g class="sale"><path d="M50 56v15" stroke="#f1ece0" stroke-width="1.6"/><rect x="40" y="51" width="20" height="10" rx="1" fill="#d4566a"/><text x="50" y="58.4" text-anchor="middle" font-size="6.4" font-weight="700" fill="#fff">SALE</text></g></svg></button>')

QS = [
 ("a","How much of an office job can AI do?",["A third","Half","Most of it"]),
 ("b","When one company cuts, do the others follow?",["Slowly","Steadily","They have to"]),
 ("c","Does cheaper work create new jobs?",["Plenty","Some","Hardly any"]),
]

def html(model):
    qs = "".join(f'<div class="stq"><p id="stl-{k}">{q}</p><div class="seg" role="group" aria-labelledby="stl-{k}">' +
                 "".join(f'<button type="button" data-q="{k}" data-v="{j}">{t}</button>' for j,t in enumerate(o)) + '</div></div>' for k,q,o in QS)
    cards = "".join(f'<div class="stc" id="stc-{k}"><b>{n}</b><span></span></div>' for k,n in [("sophie","Sophie"),("mark","Mark"),("deli","The deli"),("school","The school budget")])
    return f'''<div class="um-wide" id="street">
<h2 id="model">Run the street</h2>
<p class="um-intro">This is the street from the essay: twenty houses, one deli, one school. Answer three questions, then watch it for nine years. It isn't a forecast. It shows what your own answers add up to.</p>
<div class="lab-panel">
<div class="stqs">{qs}</div>
<div class="stp"><span>Or pick a street:</span><button type="button" data-p="1,1,0">It turns out fine</button><button type="button" data-p="1,1,1">Somewhere in between</button><button type="button" data-p="2,2,2">The one in this essay</button></div>
<div class="scene"><div class="sth"><div class="yr" id="st-yr">2026</div><div class="say2"><p id="st-say"></p><p id="st-real"></p></div></div>
<div class="hss">{"".join(house(i) for i in range(20))}</div>
<div class="stkey"><span><i class="k1"></i>Upstairs light: a graduate is back home</span><span><i class="k2"></i>Downstairs lights: paychecks coming in</span><span><i class="k3"></i>Dark: a paycheck stopped</span></div></div>
<div class="sty"><button type="button" id="st-play" class="pri">Play</button><input type="range" id="st-t" min="2026" max="2035" step="1" value="2026" aria-label="Year"><span id="st-t2">2026</span></div>
<div class="stcs">{cards}</div>
<p class="stend" id="st-end" aria-live="polite"></p>
<p class="note">Hover or tap a house to see who lives there. The street and the people on it are made up.</p>
<details class="um-why"><summary>The rules this street runs on</summary>
<p>Nothing here is random, and AI doesn't decide any of it. <b>The first rule comes from the full model below. The rest are assumptions I chose</b> to make the chain visible, not measurements.</p>
<ul>
<li><b>First jobs</b> rise or fall with your three answers. AI's speed is set at METR's latest pace, doubling every 3.6 months. I didn't make it a question because it barely changes the result. What companies do with it matters far more.</li>
<li><b>Graduates:</b> eight on the street. Even in a normal year one of them is back home. As first jobs shrink, more are.</li>
<li><b>Paychecks:</b> twelve houses live on two office paychecks each. Experienced jobs follow first jobs two years later, and move half as much.</li>
<li><b>For sale:</b> six of those houses were bought recently on two salaries. If one of the paychecks stops, the house goes on the market the next year.</li>
<li><b>The deli:</b> 70% of its business is office commuters. When it's down enough, the deli owner and the contractor each lose a paycheck too.</li>
<li><b>The school:</b> each house for sale takes 1.5% off what the town can raise.</li>
</ul>
<p>The third question does most of the work. If cheaper work creates plenty of new jobs, this street is fine no matter how you answer the other two. That's the optimists' whole case, and it's a fair one.</p><p>What it leaves out: people who retrain, move, start something, or get help from the government. Any of those would make the bad street better.</p></details>
</div>
<p class="bridge">Switch from “It turns out fine” to “Somewhere in between.” The AI is exactly as good in both. <b>The only thing that changed is whether cheaper work turned into new jobs.</b> People decide that.</p>
<details class="deeper" id="fullmodel"><summary>Go deeper: the full model, with every setting, the math, and what a degree is worth</summary>
{model}
</details>
</div>'''

CSS = '''
#street .um-wide{margin:0;padding:0;max-width:none}
.stqs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.stq{display:flex;flex-direction:column;justify-content:space-between}
.stq p{font-family:var(--display);font-size:18px;line-height:1.25;font-weight:600;margin:0 0 10px}
.stq .seg{display:flex;width:100%} .stq .seg button{flex:1;padding-left:4px;padding-right:4px}
.stp{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:baseline;margin:18px 0 14px;font-family:var(--mono);font-size:13px;color:var(--mute)}
.stp button{font:inherit;background:none;border:0;padding:4px 0;color:var(--ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.stp button[aria-pressed=true]{color:var(--red);font-weight:500}
.scene{background:#10141f;color:#ece6d8;border-radius:6px;padding:20px 22px 16px}
.sth{display:flex;gap:24px;align-items:flex-start;min-height:92px}
.yr{font-family:var(--display);font-weight:800;font-size:58px;line-height:1}
.say2 p{margin:0} #st-say{font-family:var(--display);font-size:25px;line-height:1.2} #st-real{font-size:16.5px;line-height:1.4;color:#b9b3a6;margin-top:6px}
.hss{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:14px 6px;margin:10px 0 14px}
.hs{background:none;border:0;padding:0;margin:0;cursor:pointer;display:block} .hs svg{display:block;width:100%;overflow:visible}
.hs:focus-visible{outline:2px solid #ffd27a;outline-offset:2px}
.w{fill:#ffcf70;transition:fill .45s} .w.up{fill:#10141f} .hs.kid .up{fill:#8fd6ff} .hs.x1 .b,.hs.x2 .b,.hs.x2 .a{fill:#10141f}
.sale{opacity:0;transition:opacity .45s} .hs.fs .sale{opacity:1}
.stkey{display:flex;flex-wrap:wrap;gap:4px 20px;font-family:var(--mono);font-size:12px;color:#b9b3a6}
.stkey i{display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:-1px} .k1{background:#8fd6ff}.k2{background:#ffcf70}.k3{background:#10141f;box-shadow:inset 0 0 0 1px #b9b3a6}
.sty{display:flex;align-items:center;gap:14px;margin:16px 0 18px;font-family:var(--mono);font-size:14px}
.sty input{flex:1;min-width:0;accent-color:var(--red)}
.sty button{font-family:var(--mono);font-size:14px;min-width:92px;padding:9px 16px;border-radius:4px;border:1px solid var(--red);background:var(--red);color:var(--paper);cursor:pointer}
.stcs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.stc{border-top:1px solid var(--strong);padding-top:9px} .stc b{display:block;font-size:17px} .stc span{display:block;font-size:16px;line-height:1.38;color:var(--soft);min-height:4.2em}
.stend{font-family:var(--display);font-size:20px;line-height:1.35;margin:14px 0 8px}.stend:empty{display:none}
@media (max-width:760px){.stqs{grid-template-columns:1fr;gap:16px}.stcs{grid-template-columns:1fr 1fr;gap:14px 18px}
.scene{padding:16px 14px 14px}.hss{grid-template-columns:repeat(5,minmax(0,1fr))}
.sth{display:block;min-height:150px}.yr{font-size:42px;margin-bottom:6px}#st-say{font-size:21px}.stc span{min-height:5.6em}}
@media (prefers-reduced-motion:reduce){.w,.sale{transition:none}}
'''

JS = '''
(function(){
var KIDS=%s,LOSS=%s,RECENT=%s,LOCAL=[3,11],OFFICE=24;
var A=[.35,.5,.75],B=[[2030.5,0],[2028.5,0],[2028.5,1]],C=[1.4,.54,.2];
var q={a:1,b:1,c:1},yr=2026,timer=null,$=function(i){return document.getElementById(i)};
var base=[].map.call(document.querySelectorAll('.hs'),function(h){return h.dataset.b});
function opt(){return {dbl:3.6,ceil:A[q.a],adopt:B[q.b][0],trap:B[q.b][1],eps:C[q.c],pass:1}}
function jobs(t,o){return umE(t,o,.5)/umE(2026,o,.5)}
function senior(t,o){return 1+.5*(jobs(Math.max(2026,t-2),o)-1)}
function lostAt(t,o){var m=0;for(var y=2026;y<=t;y++)m=Math.max(m,Math.round(OFFICE*(1-senior(y,o))));return m}
function state(t){var o=opt(),J=jobs(t,o),land=.82*J,kids=KIDS.filter(function(k,i){return 1-(i+1.5)/8>=0?land<1-(i+.5)/8-(i<2?0:0):land<1-(i+.5)/8}),
 S=senior(t,o),lost=lostAt(t,o),prev=t>2026?lostAt(t-1,o):0,cnt={},pc={};
 for(var i=0;i<lost;i++)cnt[LOSS[i%%12]]=(cnt[LOSS[i%%12]]||0)+1;
 for(i=0;i<prev;i++)pc[LOSS[i%%12]]=1;
 var sale=RECENT.filter(function(h){return pc[h]});
 return {t:t,J:J,S:S,kids:kids,lost:lost,cnt:cnt,sale:sale,deli:.3+.7*(lost?(OFFICE-lost)/OFFICE:S),cut:1.5*sale.length}}
var W=['No','One','Two','Three','Four','Five','Six','Seven','Eight'];
function n(k,one,many){return (W[k]||k)+' '+(k===1?one:many)}
function kidsOf(s,i){return s.kids.indexOf(i)>=0}
function text(s){
 var k=s.kids.length,back=kidsOf(s,4),mark=s.cnt[4]||0,say;
 if(s.t===2026)say='“Big year for the kids.”';
 else if(s.sale.length>=3)say='“It\\'s been a slow spring.”';
 else if(s.lost>=2)say='“Bad luck about Mark.”';
 else if(k>=2)say='“It\\'s just a tough market.”';
 else if(s.t<2030)say='“Sophie got an offer!”';
 else say='“Remember when everyone was panicking?”';
 var real=s.t===2026?'Sophie is about to graduate. Every paycheck is coming in.':
  (k===1?'One of the street\\'s eight graduates is':k===0?'None of the street\\'s eight graduates are':W[k]+' of the street\\'s eight graduates are')+' back home. '+
  (s.lost?n(s.lost,'office paycheck has','office paychecks have')+' stopped.':'Every office paycheck is still coming in.')+(s.sale.length?' '+n(s.sale.length,'house is','houses are')+' for sale.':'');
 $('st-yr').textContent=s.t;$('st-say').textContent=say;$('st-real').textContent=real;
 var c={sophie:s.t===2026?'A senior in college. Good grades, good school.':back?(s.lost>=2?'Still in her old bedroom, still applying. She thinks it\\'s her.':'Back in her old bedroom. Two hundred applications in.'):s.t<2029?'Got the job. She\\'s bad at it, and someone older is showing her how.':'Has her own place. Now she\\'s the one showing the new hire.',
  mark:mark?'His team shrank from nine to three, and nobody needs a manager for three. He\\'s looking.':s.S>1.03?'Still running his team, and hiring for it.':s.J<.85&&s.t>2026?'Still has his job. People are leaving his team, and nobody replaces them.':'Running his team of nine.',
  deli:s.deli<.8?'One person behind the counter instead of three. The contractor is slow too.':s.deli<.95?'Quieter in the mornings.':s.deli>1.04?'Put in a second register.':'A line out the door at 7 a.m.',
  school:s.cut>=4?'Short about '+Math.round(s.cut)+'%%. The town is fighting over which teachers to keep.':s.cut>0?'Tight. No new hires this year.':'Fully funded.'};
 for(var x in c)$('stc-'+x).lastChild.textContent=c[x];
 $('st-end').textContent=s.t<2035?'':s.lost>=2?'Every one of those looked like bad luck from the inside. It was the same thing the whole time.':s.kids.length<=1?'Same machines. Same street. The new work showed up, and most people never had to think about it.':'Nobody on this street lost a job. The kids just never got one.';
}
function draw(){
 var s=state(yr);
 base.forEach(function(b,i){var h=$('hs'+i),c=s.cnt[i]||0,loc=LOCAL.indexOf(i)>=0&&s.deli<.8,f=s.sale.indexOf(i)>=0,kid=kidsOf(s,i),x=Math.min(2,c+(loc?1:0));
  h.classList.toggle('kid',kid);h.classList.toggle('x1',x===1);h.classList.toggle('x2',x===2);h.classList.toggle('fs',f);
  h.dataset.s=yr+' · '+([kid?'graduate back home':'',x===2?'both paychecks stopped':x===1?(loc?'business is slow':'one paycheck stopped'):'',f?'for sale':''].filter(Boolean).join(', ')||'doing fine');
  h.setAttribute('aria-label',h.dataset.h+', '+h.dataset.s)});
 text(s);$('st-t').value=yr;$('st-t2').textContent=yr;$('st-play').textContent=timer?'Pause':yr===2035?'Replay':'Play';
 document.querySelectorAll('.stq button').forEach(function(b){b.setAttribute('aria-pressed',q[b.dataset.q]===+b.dataset.v)});
 document.querySelectorAll('.stp button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.p===[q.a,q.b,q.c].join())});
}
function stop(){clearInterval(timer);timer=null}
function play(){stop();if(yr===2035)yr=2026;timer=setInterval(function(){yr++;if(yr>=2035){yr=2035;stop()}draw()},1500);draw()}
$('st-play').onclick=function(){if(timer){stop();draw()}else play()};
$('st-t').addEventListener('input',function(){stop();yr=+this.value;draw()});
document.querySelectorAll('.stq button').forEach(function(b){b.onclick=function(){q[b.dataset.q]=+b.dataset.v;if(yr===2026&&!timer)play();else draw()}});
document.querySelectorAll('.stp button').forEach(function(b){b.onclick=function(){var v=b.dataset.p.split(',');q={a:+v[0],b:+v[1],c:+v[2]};yr=2026;play()}});
window.streetState=function(a,b,c,t){q={a:a,b:b,c:c};yr=t;draw();return state(t)};
draw();
})();
''' 
JS = JS.replace("return 1-(i+1.5)/8>=0?land<1-(i+.5)/8-(i<2?0:0):land<1-(i+.5)/8", "return land<TH[i]")
JS = JS.replace("LOCAL=[3,11]", "TH=[.8125,.6875,.5625,.4375,.3125,.1875,.0625,.9375],LOCAL=[3,11]") % (KIDS, LOSS, RECENT)
