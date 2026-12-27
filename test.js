// node test.js : checks the schedule, then watches both channels with a pretend player.
const js=require('fs').readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0];
const calls=[],el={},node=()=>({style:{setProperty(){}},setAttribute(){},append(){},replaceChildren(){}});
global.document={getElementById:i=>el[i]||(el[i]=node()),createElement:node,querySelector:node,documentElement:node()};global.setInterval=()=>{};
const waits=[];global.setTimeout=f=>waits.push(f);global.clearTimeout=()=>{};
Object.assign(global,{el,calls,waits});
global.YT={Player:function(_,o){this.o=o;this.loadVideoById=x=>calls.push(x);this.pauseVideo=()=>{};this.getPlayerState=()=>1;this.getCurrentTime=()=>0;this.seekTo=()=>{}}};
(0,eval)('{'+js+`;onYouTubeIframeAPIReady();player.o.events.onReady();tune('live');
console.log('slide:',el.big.textContent,'| loads before slide ends:',calls.length);waits.pop()();console.log(el.now.textContent,'|',el.ep.textContent,'|',el.next.textContent);
drawGuide();player.o.events.onError();console.log('after error:',el.now.textContent);let fail=0;const say=(what,n)=>{console.log(' ',what+':',n);fail+=n};
for(const k of['live','toon']){const p=plan(k);console.log(k,p.round/2+'h round,',CHANNELS[k].length,'episodes');
 // 90 days, starting before EPOCH: no gaps, on the half hour, the right length, and each show moves on by one episode.
 let time=0,order=0,parts=0,player=0;const last={},seen={},long=[];
 const list=guide(k,EPOCH-5*86400,90*24);list.forEach((g,i)=>{if(g.start%1800||(i&&g.start!==list[i-1].end))time++;
  const all=CHANNELS[k].filter(e=>e[0]===g.name),e=all.findIndex(e=>e[4]===g.ep);if(e<0||(g.name in last&&e!==(last[g.name]+1)%all.length))order++;last[g.name]=e;seen[g.name+e]=1;
  if(g.start===EPOCH&&e)order++;
  const [,id,len,start]=all[e],eps=g.parts.filter(x=>!x.ad),ads=g.parts.filter(x=>x.ad);let at=start;
  eps.forEach(x=>{if(x.id!==id||x.start!==at||x.len-LEAD>900)parts++;at+=x.len-LEAD});if(at!==start+len)parts++;
  if(Math.abs(g.parts.reduce((a,x)=>a+x.len,0)-(g.end-g.start))>.01)parts++;
  ads.forEach(x=>{const v=ADS.find(y=>y[0]===x.id);if(x.len-LEAD<8||x.start<0||x.start+x.len-LEAD>v[1]+.01)parts++});
  if(ads.filter(x=>x.mid&&x.len-LEAD<=62).length<eps.length-1)parts++;long.push(g.parts.at(-1).len/60)});
 // The player agrees with the guide at every moment of the first ten days.
 for(let t=EPOCH;t<EPOCH+864000;t+=61){const a=onAir(k,t),g=list.find(g=>g.start<=t&&g.end>t);if(a.offset<0||a.offset>=a.slot.len+.01||a.slot!==g.parts[a.index%50<0?a.index%50+50:a.index%50])player++}
 say('not on the hour or half hour, or a gap',time);say('episodes out of order',order);say('episodes never shown',CHANNELS[k].length-Object.keys(seen).length);say('bad parts or ads',parts);say('player and guide disagree',player);
 long.sort((a,b)=>a-b);console.log('  closing break, minutes:',long[0].toFixed(1),'to',long.at(-1).toFixed(1)+', usually',long[long.length>>1].toFixed(1))}
if(fail)process.exitCode=1}`);

// Watch each channel for a full round while YouTube adds its own ads (after which the player briefly reports a wrong time):
// every part of every episode and every single ad must start at its first second and play out. Only closing breaks may be shortened.
(0,eval)('{'+js+`;let T=(EPOCH+86400*20)*1000,q=[],V=null,loads=[];Date.now=()=>T;global.setTimeout=(f,m)=>{const o={f,at:T+m};q.push(o);return o};global.clearTimeout=o=>{q=q.filter(x=>x!==o)};
drawGuide=()=>{};let seed=7,seeks=0,bad=0,maxLag=0;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
onYouTubeIframeAPIReady();Object.assign(player,{loadVideoById(x){if(V)loads.push(V);V={id:x.videoId,from:x.startSeconds,pos:x.startSeconds,wait:1+(rnd()<.4?rnd()*110:0),glitch:2,part:current().slot}},getPlayerState:()=>!V?-1:V.wait>0?-1:1,getCurrentTime:()=>!V?0:V.glitch>0?1.3:V.pos,pauseVideo(){if(V)V.stop=1},seekTo(x){if(Math.abs(x-V.pos)>2)seeks++;V.pos=x}});
player.o.events.onReady();
for(const k of['live','toon']){V=null;loads=[];tune(k);const end=T+(plan(k).round/2+1)*3600000;
 for(;T<end;){T+=500;q.filter(x=>x.at<=T).forEach(x=>{q=q.filter(y=>y!==x);x.f()});if(V&&!V.stop){if(V.wait>0)V.wait-=.5;else{V.pos+=.5;V.glitch--}}sync();maxLag=Math.max(maxLag,lag)}
 let n=0;loads.slice(1).forEach(v=>{const s=v.part,closing=s.ad&&!s.mid;if(!closing&&(v.from!==s.start||v.pos<s.start+s.len-LEAD-2)){n++;console.log('  cut:',s.name,s.ep||s.mid||'closing break','from',v.from-s.start,'played',v.pos-v.from,'of',s.len-LEAD)}});
 bad+=n;console.log(k,'watched',loads.length,'clips, not from the start or cut short:',n)}
console.log('forced jumps',seeks,'| furthest behind',Math.round(maxLag)+'s');if(bad||seeks)process.exitCode=1}`);
