// A fingerprint of the game: many games, bot and random keys, every state and some pictures.
// node tools/golden.mjs [file.wasm]  -  the same numbers mean the same game.
import fs from 'fs';import {createHash} from 'crypto';
const mod=new WebAssembly.Module(fs.readFileSync(process.argv[2]||new URL('../leash.wasm',import.meta.url)));
const N=11200,L=1216008;
for(const [name,start] of [['town','leash_init'],['house','leash_home'],['walk','walk']]){const h=createHash('sha256');let steps=0;
  for(let sd=1;sd<=10;sd++){const e=new WebAssembly.Instance(mod).exports;e.__wasm_call_ctors?.();const S=e.blood_alloc(N*4,16)>>>0,P=e.blood_alloc(L*4,16)>>>0,st=()=>new Int32Array(e.memory.buffer,S,N);
    st()[3146]=400;if(start==='walk'){e.leash_home(S,N,sd*31,300);e.leash_walk(S,N,sd*77)}else e[start](S,N,sd*977,300);st()[40]=sd%2*3;let r=sd*7919;const rnd=()=>r=(r*1103515245+12345)&0x7fffffff;let key=0;
    for(let t=0;t<6000;t++){let a;if(sd%2)a=e.leash_bot(S,N,1)>>>0;else{if(t%23===0)key=((rnd()>>8)%255+1)<<8|((rnd()>>8)%255+1)<<16|(rnd()>>9&1)*4;a=key|((rnd()>>7)%40===0?8:0)|((rnd()>>7)%150===0?128|64:0)|((rnd()>>7)%200===0?32:0)|((rnd()>>7)%170===0?2:0)}
      h.update(String(e.leash_step(S,N,a)>>>0));steps++;if(t%50===0)h.update(new Uint8Array(e.memory.buffer,S,N*4));if(t%600===300){e.leash_draw(S,N,P,L,300);h.update(new Uint8Array(e.memory.buffer,P,300*400*4))}}}
  console.log(name,steps,h.digest('hex').slice(0,24))}
