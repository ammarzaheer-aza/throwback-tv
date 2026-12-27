const h=require('fs').readFileSync('index.html','utf8');
const js=h.split('<script>')[1].split('</script>')[0];
const calls=[],el={},node=()=>({style:{},attrs:{},setAttribute(k,v){this.attrs[k]=v},append(){},replaceChildren(){}});
global.document={getElementById:i=>el[i]||(el[i]=node()),createElement:node,documentElement:{}};global.setInterval=()=>{};
const waits=[];global.setTimeout=f=>waits.push(f);global.clearTimeout=()=>{};
global.YT={Player:function(_,o){this.o=o;this.loadVideoById=x=>calls.push(x);this.pauseVideo=()=>{};this.getPlayerState=()=>1;this.getCurrentTime=()=>0;this.seekTo=()=>{}}};
eval(js+`;onYouTubeIframeAPIReady();player.o.events.onReady();tune('live');console.log('slide:',el.big.textContent,'| loads before slide ends:',calls.length);waits.pop()();console.log(el.now.textContent,'|',el.next.textContent,calls.at(-1));
toggleGuide();player.o.events.onError();console.log('after error:',el.now.textContent);let fail=0;
for(const k of['live','toon']){const s=build(k),tot=s.reduce((a,x)=>a+x.len,0);let bad=0,badGuide=0;
for(let t=0;t<tot*2;t+=7){const a=onAir(k,t+EPOCH);if(a.offset<0||a.offset>=a.slot.len||a.next.ad)bad++}
// The guide must cover 24 hours without gaps and agree with what the player would show.
for(let t=EPOCH;t<EPOCH+tot;t+=301){const g=guide(k,t,24);if(g[0].start>t||g[0].end<=t||g.at(-1).end<t+86400)badGuide++;
g.forEach((x,i)=>{if((i&&x.start!==g[i-1].end)||onAir(k,x.start+1).slot.name!==x.name)badGuide++})}
// Episodes must play in full, in order, with an ad at least every 13 minutes; each ad must sit inside its video.
let badParts=0,mids=0;CHANNELS[k].forEach(([name,id,len,start],i)=>{const p=s.filter(x=>x.show===i&&!x.ad);let at=start;
p.forEach(x=>{if(x.start!==at||x.len-LEAD>780)badParts++;at+=x.len-LEAD});if(at!==start+len)badParts++;
const m=s.filter(x=>x.show===i&&x.mid);mids+=m.length;if(m.length!==p.length-1)badParts++});
for(const [id,a,b] of CLIPS){const v=ADS.find(x=>x[0]===id);if(!v||a<0||b>v[1]||b-a<8||b-a>62)badParts++}
console.log(k,'mid-episode ads',mids,'bad parts',badParts);fail+=bad+badGuide+badParts;console.log(k,(tot/3600).toFixed(1)+'h loop','bad',bad,'bad guide',badGuide)}
process.exitCode=fail?1:0`);

// Watch each channel for a full loop with YouTube adding its own ads (after which the player briefly reports a wrong time): every part must start at its first second and play out.
{const run=js+`;let T=(EPOCH+86400*200)*1000,q=[],V=null,loads=[];Date.now=()=>T;global.setTimeout=(f,m)=>{const o={f,at:T+m};q.push(o);return o};global.clearTimeout=o=>{q=q.filter(x=>x!==o)};
let seed=7;guide=()=>[{},{start:0,name:''}];const rnd=()=>(seed=seed*16807%2147483647)/2147483647;let seeks=0;
onYouTubeIframeAPIReady();Object.assign(player,{loadVideoById(x){if(V)loads.push(V);V={id:x.videoId,from:x.startSeconds,pos:x.startSeconds,wait:1+(rnd()<.4?rnd()*110:0),glitch:2}},getPlayerState:()=>!V?-1:V.wait>0?-1:1,getCurrentTime:()=>!V?0:V.glitch>0?1.3:V.pos,getVideoData:()=>({video_id:V?V.id:''}),pauseVideo(){if(V)V.stop=1},seekTo(x){if(Math.abs(x-V.pos)>2)seeks++;V.pos=x}});
player.o.events.onReady();let bad=0,maxLag=0;
for(const k of['live','toon']){V=null;loads=[];tune(k);const slots=build(k),total=slots.reduce((a,x)=>a+x.len,0);
for(let e=0;e<total+3600;e+=.5){T+=500;q.filter(x=>x.at<=T).forEach(x=>{q=q.filter(y=>y!==x);x.f()});if(V&&!V.stop){if(V.wait>0)V.wait-=.5;else{V.pos+=.5;V.glitch--}}sync();maxLag=Math.max(maxLag,lag)}
loads.slice(1).forEach(v=>{const s=slots.find(x=>x.id===v.id&&x.start===v.from&&!(x.ad&&!x.mid));if(s){if(v.pos<s.start+s.len-LEAD-2)bad++}else if(!slots.some(x=>x.ad&&!x.mid&&x.id===v.id))bad++});
console.log(k,'watched through',loads.length,'clips, not from the start or cut short:',bad)}
console.log('forced jumps',seeks,'| furthest behind',Math.round(maxLag)+'s');if(bad||seeks)process.exitCode=1`;(0,eval)('{'+run+'}')}
