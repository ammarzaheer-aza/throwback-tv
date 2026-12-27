const h=require('fs').readFileSync('index.html','utf8');
const js=h.split('<script>')[1].split('</script>')[0];
const calls=[],el={};global.document={getElementById:i=>el[i]||(el[i]={})};global.setInterval=()=>{};
global.YT={Player:function(_,o){this.o=o;this.loadVideoById=x=>calls.push(x);this.playVideo=()=>{};this.getPlayerState=()=>1;this.getCurrentTime=()=>0;this.seekTo=()=>{}}};
eval(js+`;onYouTubeIframeAPIReady();player.o.events.onReady();tune('live');console.log(el.now.textContent,'|',el.next.textContent,calls.at(-1));
player.o.events.onError();console.log('after error:',el.now.textContent);
for(const k of['live','toon']){const s=build(CHANNELS[k]),tot=s.reduce((a,x)=>a+x.len,0);let bad=0;
for(let t=0;t<tot*2;t+=7){const a=onAir(k,t+EPOCH);if(a.offset<0||a.offset>=a.slot.len||a.next.ad)bad++}
console.log(k,(tot/3600).toFixed(1)+'h loop','bad',bad)}`);
