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
ADS=[["m-xaEYyszgs",368],["rIfw32Rpieo",461],["SJVFOyMG9oM",457],["qWchYUPlibA",930]]
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin"><title>Throwback TV</title>
<style>body{margin:0;background:#0b0b14;color:#fff;font:16px system-ui;text-align:center}
#screen{width:100%;max-width:1100px;aspect-ratio:16/9;margin:auto}#screen iframe{width:100%;height:100%;border:0}
button{font:700 16px system-ui;margin:8px;padding:10px 18px;border-radius:20px;border:0;background:#ffcb05;cursor:pointer}
p{margin:6px}</style></head><body><div id="screen"><div id="player"></div></div>
<button onclick="tune('live')">CH 1 · Live Action</button><button onclick="tune('toon')">CH 2 · Cartoons</button>
<p id="now">Pick a channel</p><p id="next"></p>
<script>
const CHANNELS={live:__L__,toon:__A__},ADS=__ADS__,BREAK=180,EPOCH=Date.UTC(2026,0,1)/1000;
// The schedule depends only on the clock, so everyone sees the same thing at once.
function build(list){const s=[];list.forEach(([name,id,len,start],i)=>{s.push({name,id,len,start});
 const [ad,adLen]=ADS[i%ADS.length];
 s.push({name:"Commercial break",id:ad,len:BREAK,start:(Math.floor(i/ADS.length)*BREAK)%(adLen-BREAK),ad:true});});return s}
function onAir(key,t){const s=build(CHANNELS[key]),total=s.reduce((a,x)=>a+x.len,0);let p=(((t-EPOCH)%total)+total)%total,i=0;
 while(p>=s[i].len){p-=s[i].len;i++}
 let n=(i+1)%s.length;while(s[n].ad)n=(n+1)%s.length;
 return{slot:s[i],index:i,offset:p,next:s[n]}}
let channel=null,player=null,loaded="",ready=false;const dead=new Set();
function current(){const a=onAir(channel,Date.now()/1000);
 if(dead.has(a.slot.id)){const [id,len]=ADS[a.index%ADS.length];a.offset%=len;
  a.slot={name:a.slot.name+" (unavailable, showing ads)",id,len,start:0}}return a}
function sync(){if(!ready||!channel)return;const a=current(),at=a.slot.start+a.offset,key=channel+a.index+a.slot.id;
 document.getElementById("now").textContent="Now: "+a.slot.name;
 document.getElementById("next").textContent="Up next: "+a.next.name;
 const state=player.getPlayerState();
 if(key!==loaded||state===0){loaded=key;player.loadVideoById({videoId:a.slot.id,startSeconds:at})}
 else if(state===1&&Math.abs(player.getCurrentTime()-at)>15)player.seekTo(at,true)}
function tune(c){channel=c;loaded="";if(ready){sync();player.playVideo()}}
function onYouTubeIframeAPIReady(){player=new YT.Player("player",{playerVars:{controls:0,disablekb:1,rel:0,playsinline:1},
 events:{onReady:()=>{ready=true;sync()},onError:()=>{if(!channel)return;dead.add(current().slot.id);loaded="";sync()}}})}
setInterval(sync,3000);
</script><script src="https://www.youtube.com/iframe_api"></script></body></html>'''
html=html.replace("__L__",json.dumps(parse(L))).replace("__A__",json.dumps(parse(A))).replace("__ADS__",json.dumps(ADS))
open("index.html","w").write(html)
