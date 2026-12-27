import json
# name|video id|length   (name|id|length|start offset for marathon slices)
L="""Suite Life on Deck|6rRIF01z-t0|22:47
Hannah Montana|rM5PVkQIB0M|23:47
Wizards of Waverly Place|ShMlaWwLDio|22:34
iCarly|A8Rqa2-wQeo|22:21
Lab Rats|ACP_eDBmIdg|22:04
Austin & Ally|Gqgh7WQYKDw|26:02
Big Time Rush|D38h9yNzkW0|22:23
Girl Meets World|3lOpF6Sm4nU|22:18
Liv and Maddie|LDv4SxlAO9k|23:19
K.C. Undercover|9KxxI9niey8|29:03
Dog with a Blog|It-DH5EKpSM|21:16
Stuck in the Middle|1WKZtToh-fk|23:33
Suite Life on Deck|3NN2jkbfP-0|22:34
Wizards of Waverly Place|RjiBgXzqNi4|22:32
Hannah Montana|xvj-fNOVJbo|45:43
iCarly|oKTEPSD0m0U|21:07
Lab Rats|ju8_YZcaLj4|21:36
Austin & Ally|yf4by_mdDSM|24:34
Big Time Rush|ymvXxyPf2aI|21:34
Liv and Maddie|WuOpfQ9idPs|23:18
K.C. Undercover|WBiRbqfosuk|25:21
Dog with a Blog|5ddlr3bK67g|22:35
Stuck in the Middle|WMha3o0MI5A|21:49"""
A="""Phineas and Ferb|fLWBx37eKBM|22:31
Gravity Falls|o2E2wLm_LlY|21:03
Ultimate Spider-Man|_879X68fBL4|22:06
Kick Buttowski|FzcJEXuS_go|22:04
Transformers Prime|dGERPeMDFT0|22:03
American Dragon: Jake Long|X168JZOhZe4|22:35
Ben 10|XqqgXszuxDs|21:40
Teen Titans|AoIaElLldhM|22:46
Adventure Time|35uAzkqTyp4|22:00|0
SpongeBob|DWcL4yEx2Cs|46:28
Phineas and Ferb|NNOkMRw78t8|22:31
Gravity Falls|vvgGISTij8Q|21:32
Ultimate Spider-Man|Q1yPLkQJ8m0|22:07
Transformers Prime|Idp-4r7MoSY|22:02
Ben 10|rgZnPtTz9UA|21:46
Adventure Time|35uAzkqTyp4|22:00|1320"""
def secs(t):
    m,s=map(int,t.split(":"));return m*60+s
def parse(block):
    out=[]
    for line in block.split("\n"):
        f=line.split("|");out.append([f[0],f[1],secs(f[2]),int(f[3]) if len(f)>3 else 0])
    return out
# Single ads cut from the four videos below, one per mid-episode break: name|video id|start|end (seconds)
C="""Beethoven's 3rd|m-xaEYyszgs|5.5|35
Suite Life on Deck website|m-xaEYyszgs|170.5|215
Brian O'Brian|m-xaEYyszgs|248|277
Radio Disney: Camp Rock, Tuesday|m-xaEYyszgs|277.5|292
My Date with the President's Daughter|m-xaEYyszgs|302.5|332
Totally New Year|m-xaEYyszgs|332.5|362
Hannah Montana, Next Monday|rIfw32Rpieo|15.5|60
Phineas and Ferb, Fridays|rIfw32Rpieo|165.5|180
Wizards on mobile|rIfw32Rpieo|181|225
Zack and Cody website|rIfw32Rpieo|236|280.5
Radio Disney: Camp Rock, Tomorrow|rIfw32Rpieo|411|425.5
Beethoven's Big Break|rIfw32Rpieo|426|455.5
Suite Life on Deck, Friday|SJVFOyMG9oM|15.5|45
Minutemen|SJVFOyMG9oM|165.5|180
Sonny with a Chance premiere|SJVFOyMG9oM|180.5|225
Dadnapped website|SJVFOyMG9oM|236|265.5
Toon Disney Big Movie Weekend|SJVFOyMG9oM|396|410.5
Hannah Montana, Every Day|SJVFOyMG9oM|411|440.5
Disney Channel photos|SJVFOyMG9oM|446|455.5
Triple Crown of Comedy|qWchYUPlibA|15.5|60
Aaron Stone|qWchYUPlibA|150.5|180
Wizards of Waverly Place, Next Sunday|qWchYUPlibA|190.5|220
Sonny with a Chance, Sundays|qWchYUPlibA|231|275
Hannah Montana, February 16|qWchYUPlibA|276|305.5
Jonas Brothers 3D|qWchYUPlibA|306|365.5
State Farm|qWchYUPlibA|406|420.5
Night of Stars|qWchYUPlibA|421|450.5
Phineas and Ferb: Perry|qWchYUPlibA|583|627.5
Narnia on Disney XD|qWchYUPlibA|628|657.5
Princess Diaries 2|qWchYUPlibA|658|687.5
Sonny with a Chance, Next Sunday|qWchYUPlibA|698.5|728
Hatching Pete|qWchYUPlibA|728.5|758"""
def num(t):
    return float(t) if "." in t else int(t)
def clips(block):
    return [[f[1],num(f[2]),num(f[3])] for f in (line.split("|") for line in block.split("\n"))]
ADS=[["m-xaEYyszgs",368],["rIfw32Rpieo",461],["SJVFOyMG9oM",457],["qWchYUPlibA",930]]
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta name="robots" content="noindex"><meta name="theme-color" content="#0a1440"><title>Throwback TV</title>
<style>
:root{--navy:#0a1440;--panel:#14296f;--live:#1f4bb0;--toon:#6a2c91;--sun:#ffcb05;--pale:#c9d6ff}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;min-height:100vh;min-height:100dvh;height:100dvh;display:flex;flex-direction:column;background:var(--navy);color:#fff;font:16px/1.35 "Trebuchet MS","Segoe UI",system-ui,sans-serif}
#screen{position:relative;overflow:hidden;flex:0 1 56.25vw;min-height:200px;background:#000}
#screen iframe{display:block;width:100%;height:100%;border:0}
#off{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;overflow:hidden;padding:0 7%;background:linear-gradient(160deg,#27a4ff,#1348d6 70%)}
#off i{position:absolute;border-radius:50%;aspect-ratio:1}
#off .a{width:62%;right:-14%;top:-30%;background:var(--sun)}#off .b{width:34%;right:22%;bottom:-32%;background:#8a3cc2}#off .c{width:13%;right:8%;bottom:9%;background:#fff}
#small,#big{position:relative;margin:0;max-width:62%;font-weight:700;text-shadow:0 2px 0 #0a144066}
#small{order:2;font-size:clamp(15px,2.2vw,26px)}#big{font-size:clamp(30px,6.4vw,84px);line-height:1.02;letter-spacing:-.02em;margin-bottom:.2em}
#off.go{animation:slide 2.6s both}#off.go .a{animation:roll 1s .05s cubic-bezier(.2,1.3,.4,1) both}#off.go .b{animation:roll 1s .2s cubic-bezier(.2,1.3,.4,1) both}#off.go .c{animation:roll 1s .35s cubic-bezier(.2,1.3,.4,1) both}
#off.go p{animation:roll .7s .25s cubic-bezier(.2,1.1,.4,1) both}
@keyframes slide{0%{transform:translateX(100%)}14%,88%{transform:none}100%{transform:translateX(-100%)}}
@keyframes roll{from{transform:translateX(110vw)}}
@media(prefers-reduced-motion:reduce){#off.go,#off.go *{animation:none!important}}
#bar{flex:none;display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between;padding:12px 16px;background:var(--panel);border-top:3px solid var(--sun)}
#info{flex:1 1 240px;min-width:0}#now{margin:0;font-size:20px;font-weight:700}#next{margin:2px 0 0;color:var(--pale)}
#track{height:4px;margin:6px 0;background:var(--navy);max-width:420px}#fill{height:100%;width:0;background:var(--sun)}
#keys{display:flex;flex-wrap:wrap;gap:8px}
button{font:inherit;font-size:15px;font-weight:700;line-height:1.2;color:#fff;background:var(--navy);border:2px solid var(--pale);border-radius:6px;padding:10px 14px;cursor:pointer}
button:hover{border-color:var(--sun)}button:focus-visible,#scroll:focus-visible{outline:3px solid #fff;outline-offset:2px}
button[aria-pressed=true],button[aria-expanded=true]{background:var(--sun);border-color:var(--sun);color:#0a1440}
#guide{flex:none;padding:10px 0 12px;background:var(--navy)}
#head{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 16px 8px}#head p{margin:0;font-weight:700}#head div{display:flex;gap:8px}
#head button{padding:6px 12px}
#scroll{overflow-x:auto;scrollbar-color:var(--pale) var(--panel)}
.row{display:flex;width:max-content;margin-bottom:3px}
.ch{position:sticky;left:0;z-index:2;flex:none;width:104px;padding:0 8px;border-radius:0;border-width:0 3px 0 0;border-color:var(--navy);background:var(--panel);text-align:left;font-size:14px}
.ch[aria-pressed=true]{border-color:var(--navy)}
.line{position:relative;flex:none;height:62px}.axis .line{height:24px}
.tick{position:absolute;top:0;padding-left:6px;border-left:2px solid var(--sun);font-size:14px;white-space:nowrap;color:var(--sun)}
.show{position:absolute;top:0;bottom:0;overflow:hidden;padding:6px 8px;font-size:14px;line-height:1.2;border:2px outset #ffffff55;background:var(--live)}
.toon .show{background:var(--toon)}.show span{display:block;margin-bottom:2px;color:#ffe37a;font-size:13px}
.show.on{border:3px solid var(--sun);padding:5px 7px;font-weight:700}
.mark{position:absolute;bottom:0;height:9px;width:4px;background:#fff;z-index:1}.axis .mark{height:100%}
@media(max-width:600px){#off .a{width:54%;right:-22%}#keys{width:100%}#keys button{flex:1 1 40%}.ch{width:78px}}
</style></head><body>
<div id="screen"><div id="player"></div><div id="off"><i class="a"></i><i class="b"></i><i class="c"></i><p id="big">Throwback TV</p><p id="small">Pick a channel to start watching</p></div></div>
<div id="bar"><div id="info"><p id="now">Throwback TV</p><div id="track"><div id="fill"></div></div><p id="next">Two channels, always on</p></div>
<div id="keys"><button id="ch-live" aria-pressed="false" onclick="tune('live')">1 Live action</button><button id="ch-toon" aria-pressed="false" onclick="tune('toon')">2 Cartoons</button>
<button id="guide-btn" aria-expanded="false" aria-controls="guide" onclick="toggleGuide()">TV guide</button><button id="full" onclick="fullScreen()">Full screen</button></div></div>
<section id="guide" aria-label="TV guide" hidden><div id="head"><p>Next 24 hours, in your local time</p><div><button aria-label="Earlier" onclick="page(-1)">&#9664;</button><button aria-label="Later" onclick="page(1)">&#9654;</button></div></div>
<div id="scroll" tabindex="0"></div></section>
<script>
const CHANNELS={live:__L__,toon:__A__},ADS=__ADS__,CLIPS=__CLIPS__,BREAK=180,PART=600,LEAD=3,EPOCH=Date.UTC(2026,0,1)/1000;
// The schedule depends only on the clock, so everyone sees the same thing at once.
// Each show is split into parts of about PART seconds with one ad between them, then a longer break follows.
// Every slot starts with LEAD spare seconds for the slide, so no part of an episode or ad is skipped.
const built={};
function build(key){if(built[key])return built[key];const s=[];let c=key==="toon"?CLIPS.length/2|0:0;
 CHANNELS[key].forEach(([name,id,len,start],show)=>{const n=Math.max(1,Math.round(len/PART)),cut=k=>Math.round(len*k/n),first=s.length;let from=0;
  const put=x=>{s.push({show,from,...x,len:x.len+LEAD});from+=x.len+LEAD};
  for(let k=0;k<n;k++){put({name,id,len:cut(k+1)-cut(k),start:start+cut(k),part:k});
   if(k<n-1){const [ad,a,b]=CLIPS[c++%CLIPS.length];put({name:"Commercial break",id:ad,len:b-a,start:a,ad:true,mid:name})}}
  for(let k=first;k<s.length;k++)s[k].span=from;
  const [ad,adLen]=ADS[show%ADS.length];from=0;
  put({name:"Commercial break",id:ad,len:BREAK,start:(Math.floor(show/ADS.length)*BREAK)%(adLen-BREAK),ad:true});s[s.length-1].span=from});
 return built[key]=s}
function onAir(key,t){const s=build(key),total=s.reduce((a,x)=>a+x.len,0);let p=(((t-EPOCH)%total)+total)%total,i=0;
 while(p>=s[i].len){p-=s[i].len;i++}
 let n=(i+1)%s.length;while(s[n].part!==0)n=(n+1)%s.length;
 return{slot:s[i],index:i,offset:p,next:s[n]}}
// Shows from the one on air at t until `hours` later. Each entry includes its ads and the break after it.
function guide(key,t,hours){const s=build(key),a=onAir(key,t),out=[];let i=a.index,at=t-a.offset;
 while(s[i].part!==0){i--;at-=s[i].len}
 while(at<t+hours*3600){const name=s[i].name;let end=at;do{end+=s[i].len;i=(i+1)%s.length}while(s[i].part!==0);out.push({name,start:at,end});at=end}
 return out}
const $=id=>document.getElementById(id),nowSecs=()=>Date.now()/1000,PX=6;
const clock=t=>new Date(t*1000).toLocaleTimeString([],{hour:"numeric",minute:"2-digit"});
let channel=null,player=null,loaded="",bumped="",timer=0,ready=false,drawn=0;const dead=new Set();
// This viewer's clock. It falls behind the schedule while YouTube shows its own ads, so an episode is never
// cut into or skipped ahead; the longer break between shows is shortened to catch up again.
let lag=0,tick=0,at0=null;const MAXLAG=900,view=()=>nowSecs()-lag;
function current(){const a=onAir(channel,view());
 if(dead.has(a.slot.id)){const ok=ADS.filter(x=>!dead.has(x[0])),[id,len]=(ok.length?ok:ADS)[a.index%(ok.length||ADS.length)];
  a.slot={...a.slot,name:a.slot.name+(a.slot.ad?"":" (unavailable, showing ads)"),id,start:0};a.wrap=len}return a}
// Playback can only fall behind by the time since the last check. Right after YouTube's own ad the player can report
// a wrong time; then hold this viewer's place, and sync() moves the player back to it.
function follow(state,gap){if(at0.wrap)return;
 if(state===1){const behind=view()-at0.begin-LEAD-(player.getCurrentTime()-at0.start);if(behind>1)lag+=behind<=gap+2?behind:gap}
 else if(state!==0)lag+=Math.min(gap,2);
 if(lag>MAXLAG)lag=0}
function sync(){if($("guide-btn").open&&nowSecs()-drawn>30)drawGuide();
 if(!ready||!channel)return;const now=nowSecs(),gap=now-tick;tick=now;
 const state=player.getPlayerState();if(!timer&&loaded&&at0)follow(state,gap);
 let a=current();const spot=channel+a.index;
 if(spot!==bumped&&at0&&at0.channel===channel&&a.index===(at0.index+1)%build(channel).length){
  if(a.slot.ad&&!a.slot.mid)lag-=Math.max(0,Math.min(lag,BREAK-30));else lag+=a.offset;
  if(lag>MAXLAG)lag=0;a=current()}
 const run=Math.max(0,a.offset-LEAD),at=a.slot.start+(a.wrap?run%a.wrap:run),key=channel+a.index+a.slot.id,next=guide(channel,view(),2)[1];
 $("now").textContent=a.slot.name;$("fill").style.width=Math.min(100,(a.slot.from+a.offset)/a.slot.span*100)+"%";
 $("next").textContent=a.slot.mid?"Back in a moment: "+a.slot.mid:"Next at "+clock(next.start)+": "+next.name;
 if(channel+a.index!==bumped){bump(!bumped?"You're watching Throwback TV":a.slot.part?"Now back to the show":"Now on Throwback TV",a.slot.ad?"We'll be right back":a.slot.name);bumped=channel+a.index;
  at0={channel,index:a.index};loaded=""}
 if(timer)return;
 if(key!==loaded||(state===0&&a.slot.len-a.offset>15)){loaded=key;at0={channel,index:a.index,id:a.slot.id,start:a.slot.start,begin:view()-a.offset,wrap:a.wrap};
  player.loadVideoById({videoId:a.slot.id,startSeconds:at})}
 else if(state===1&&Math.abs(player.getCurrentTime()-at)>5)player.seekTo(at,true)}
// A short slide between programmes. The video is paused behind it and loads when it ends.
function bump(small,big){const o=$("off");$("small").textContent=small;$("big").textContent=big;player.pauseVideo();
 o.hidden=false;o.className="";void o.offsetWidth;o.className="go";
 clearTimeout(timer);timer=setTimeout(()=>{timer=0;o.hidden=true;sync()},2600)}
function tune(c){channel=c;loaded=bumped="";lag=0;at0=null;
 for(const k in CHANNELS)$("ch-"+k).setAttribute("aria-pressed",k===c);
 if($("guide-btn").open)drawGuide();
 sync()}
function add(parent,tag,cls,text){const e=document.createElement(tag);e.className=cls;if(text)e.textContent=text;parent.append(e);return e}
function drawGuide(){const box=$("scroll"),left=box.scrollLeft,t=nowSecs(),d=new Date(t*1000);d.setMinutes(d.getMinutes()<30?0:30,0,0);
 const base=d/1000,end=t+86400,x=s=>(s-base)/60*PX;drawn=t;box.replaceChildren();
 const axis=add(box,"div","row axis");add(axis,"div","ch");const ticks=add(axis,"div","line");ticks.style.width=x(end)+"px";add(ticks,"div","mark").style.left=x(t)+"px";
 for(let s=base;s<end-900;s+=1800){const h=new Date(s*1000),day=h.getHours()+h.getMinutes()===0?h.toLocaleDateString([],{weekday:"short"})+" ":"";
  add(ticks,"div","tick",day+clock(s)).style.left=x(s)+"px"}
 for(const k in CHANNELS){const row=add(box,"div","row "+k),b=add(row,"button","ch",k==="live"?"1 Live action":"2 Cartoons");
  b.onclick=()=>tune(k);b.setAttribute("aria-pressed",k===channel);
  const line=add(row,"div","line");line.style.width=x(end)+"px";add(line,"div","mark").style.left=x(t)+"px";
  guide(k,t,24).forEach((g,i)=>{const from=Math.max(g.start,base),e=add(line,"div","show"+(i?"":" on"));
   e.style.left=x(from)+"px";e.style.width=x(Math.min(g.end,end))-x(from)-3+"px";
   add(e,"span","",i?clock(g.start):"On now");e.append(g.name);e.title=g.name+", "+clock(g.start)})}
 box.scrollLeft=left}
function toggleGuide(){const b=$("guide-btn");b.open=!b.open;b.setAttribute("aria-expanded",b.open);$("guide").hidden=!b.open;if(b.open)drawGuide()}
function page(dir){const b=$("scroll");b.scrollBy({left:dir*b.clientWidth*.7,behavior:"smooth"})}
function fullScreen(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
$("full").hidden=!document.documentElement.requestFullscreen;
document.onfullscreenchange=()=>{$("full").textContent=document.fullscreenElement?"Exit full screen":"Full screen"};
function onYouTubeIframeAPIReady(){player=new YT.Player("player",{playerVars:{controls:0,disablekb:1,rel:0,playsinline:1},
 events:{onReady:()=>{ready=true;sync()},onError:()=>{if(!channel)return;dead.add(current().slot.id);loaded="";sync()}}})}
setInterval(sync,500);
</script><script src="https://www.youtube.com/iframe_api"></script></body></html>'''
html=html.replace("__L__",json.dumps(parse(L))).replace("__A__",json.dumps(parse(A))).replace("__ADS__",json.dumps(ADS)).replace("__CLIPS__",json.dumps(clips(C)))
open("index.html","w",encoding="utf-8",newline="\n").write(html)
