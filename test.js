const h=require('fs').readFileSync('index.html','utf8');
const js=h.split('<script>')[1].split('</script>')[0];
const calls=[],el={},node=()=>({style:{},attrs:{},setAttribute(k,v){this.attrs[k]=v},append(){},replaceChildren(){}});
global.document={getElementById:i=>el[i]||(el[i]=node()),createElement:node,documentElement:{}};global.setInterval=()=>{};
const waits=[];global.setTimeout=f=>waits.push(f);global.clearTimeout=()=>{};
global.YT={Player:function(_,o){this.o=o;this.loadVideoById=x=>calls.push(x);this.pauseVideo=()=>{};this.getPlayerState=()=>1;this.getCurrentTime=()=>0;this.seekTo=()=>{}}};
eval(js+`;onYouTubeIframeAPIReady();player.o.events.onReady();tune('live');console.log('slide:',el.big.textContent,'| loads before slide ends:',calls.length);waits.pop()();console.log(el.now.textContent,'|',el.next.textContent,calls.at(-1));
toggleGuide();player.o.events.onError();console.log('after error:',el.now.textContent);let fail=0;
for(const k of['live','toon']){const s=build(CHANNELS[k]),tot=s.reduce((a,x)=>a+x.len,0);let bad=0,badGuide=0;
for(let t=0;t<tot*2;t+=7){const a=onAir(k,t+EPOCH);if(a.offset<0||a.offset>=a.slot.len||a.next.ad)bad++}
// The guide must cover 24 hours without gaps and agree with what the player would show.
for(let t=EPOCH;t<EPOCH+tot;t+=301){const g=guide(k,t,24);if(g[0].start>t||g[0].end<=t||g.at(-1).end<t+86400)badGuide++;
g.forEach((x,i)=>{if((i&&x.start!==g[i-1].end)||onAir(k,x.start+1).slot.name!==x.name)badGuide++})}
fail+=bad+badGuide;console.log(k,(tot/3600).toFixed(1)+'h loop','bad',bad,'bad guide',badGuide)}
process.exitCode=fail?1:0`);
