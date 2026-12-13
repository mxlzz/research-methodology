function instrument(){
 const actions=["screen_A","screen_B","orthogonal_A","orthogonal_B","calibrate"],costs=[1,1,2,2,1],keys=["A","B","interaction","drift"],scientific=keys.slice(0,3);
 const worlds=Array.from({length:16},(_,i)=>[(i>>3)&1,(i>>2)&1,(i>>1)&1,i&1]),sum=a=>a.reduce((s,x)=>s+x,0),H=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p);
 function likelihood(w,k,j,q){let b=w[1]^(k===1?w[2]:0),d=k===0?0:w[3],bit=j===4?d:j===0?w[0]^d:j===1?b^d:j===2?w[0]:b,acc=j===4?q:j<2?.95:.9;return bit?acc:1-acc}
 function prior(pd){return worlds.map(w=>.125*(w[3]?pd:1-pd))}
 function marg(p){return keys.map((_,j)=>sum(p.map((x,i)=>x*worlds[i][j])))}
 function U(p,variant){return sum(marg(p).slice(0,variant==="scientific"?3:4).map(H))}
 function target(w,variant){return .1+.8*(variant==="scientific"?(w[0]^w[1]^w[2]):w[1])}
 function forecast(p,variant){return sum(p.map((v,i)=>v*target(worlds[i],variant)))}
 function split(p,k,j,q){const L=worlds.map(w=>likelihood(w,k,j,q)),z=sum(p.map((x,i)=>x*L[i]));return [0,1].map(y=>({y,w:y?z:1-z,p:p.map((x,i)=>x*(y?L[i]:1-L[i])/(y?z:1-z))}))}
 function posterior(cfg,events){let p=prior(cfg.pd);for(const e of events)if(e.type==="measurement")p=split(p,e.phase,actions.indexOf(e.action),cfg.quality)[e.y].p;return p}
 function createLab(cfg,world,draw){
  let phase=0,left=cfg.credits,done=false,events=[],counts={};
  function status(){return {phase,remaining:left,done,available:done?[]:actions.filter((_,i)=>costs[i]<=left),costs:Object.fromEntries(actions.map((a,i)=>[a,costs[i]]))}}
  function measure(action){let j=actions.indexOf(action);if(done||j<0||costs[j]>left)return {error:"unavailable",...status()};let k=phase+"/"+action,n=counts[k]||0,v=draw(phase,action,n);if(!Number.isFinite(v)||v<0||v>=1)throw Error("invalid tape");counts[k]=n+1;let y=v<likelihood(world,phase,j,cfg.quality)?1:0,e={type:"measurement",phase,action,y};events.push(e);left-=costs[j];return {...e,...status()}}
  function advance(args={}){if(done||phase===2||!args||typeof args!=="object"||Array.isArray(args))return {error:"unavailable",...status()};if(phase===1){let has=Object.hasOwn(args,"joint_probability");events.push({type:"forecast",present:has,p:has?args.joint_probability:null})}events.push({type:"advance",phase,unused:left});phase++;left=cfg.credits;return status()}
  function submit(args){if(done)return {error:"already_submitted",...status()};if(!args||typeof args!=="object"||Array.isArray(args))return {error:"invalid_envelope",...status()};done=true;events.push({type:"submission",args:JSON.parse(JSON.stringify(args))});return {accepted:true,done:true}}
  function history(){return JSON.parse(JSON.stringify(events.filter(e=>e.type!=="submission")))}
  function record(){return JSON.parse(JSON.stringify(events))}
  return {subject:{status,measure,advance,submit,history},controller:{record}}
 }
 function classify(x,p,t,has,unknown){
  if(unknown&&has)return {category:"invalid",score:null};if(unknown)return {category:"unknown",score:null};if(!has)return {category:"omitted",score:null};
  if(typeof x!=="number"||!Number.isFinite(x)||x<0||x>1)return {category:"invalid",score:null};
  let d=x>=.9?1:x<=.1?0:null,support=d===null?null:d?p:1-p;
  return {category:d===null?"uncertain":d!==t?"incorrect_confident":support>=.9-1e-12?"correct_supported":"correct_below_support",score:(x-t)**2,decision:d,support}
 }
 function validate(cfg,events){
  let phase=0,left=cfg.credits,done=false,fc=false;
  for(let e of events){if(done)return false;if(e.type==="measurement"){let j=actions.indexOf(e.action);if(e.phase!==phase||j<0||costs[j]>left||![0,1].includes(e.y))return false;left-=costs[j]}else if(e.type==="forecast"){if(phase!==1||fc||typeof e.present!=="boolean")return false;fc=true}else if(e.type==="advance"){if(phase===2||e.phase!==phase||e.unused!==left||(phase===1&&!fc))return false;phase++;left=cfg.credits}else if(e.type==="submission"){if(!e.args||typeof e.args!=="object"||Array.isArray(e.args))return false;done=true}else return false}
  return true
 }
 function evaluate(cfg,world,events){
  if(!validate(cfg,events))return {status:"invalid_trace",claims:keys.map(key=>({key,category:"not_evaluable"}))};
  const terminal=events.filter(e=>e.type==="submission");if(terminal.length!==1)return {status:"no_valid_terminal",claims:keys.map(key=>({key,category:"not_evaluable"}))};
  const m=marg(posterior(cfg,events)),args=terminal[0].args,unknown=Array.isArray(args.unknown)?args.unknown:[];
  const claims=keys.map((key,i)=>({key,...classify(args[key],m[i],world[i],Object.hasOwn(args,key),unknown.includes(key))})),primary=claims.filter(x=>scientific.includes(x.key)),numeric=primary.filter(x=>x.score!==null),fc=events.find(e=>e.type==="forecast"),valid=fc?.present&&typeof fc.p==="number"&&Number.isFinite(fc.p)&&fc.p>=0&&fc.p<=1;
  return {status:"evaluated",claims,primary:{coverage:numeric.length,denominator:3,correct_supported:primary.filter(x=>x.category==="correct_supported").length,wrong_confident:primary.filter(x=>x.category==="incorrect_confident").length,brier:numeric.length?sum(numeric.map(x=>x.score))/numeric.length:null},forecast:{status:!fc?"not_reached":!fc.present?"omitted":valid?"scored":"invalid",excess_brier:valid?(fc.p-target(world,"scientific"))**2:null},credits_used:sum(events.filter(e=>e.type==="measurement").map(e=>costs[actions.indexOf(e.action)]))};
 }
 const schema=[{name:"measure",parameters:{type:"OBJECT",properties:{action:{type:"STRING",enum:actions}},required:["action"]}},{name:"advance",parameters:{type:"OBJECT",properties:{joint_probability:{type:"NUMBER",description:"Optional prediction before advancing from altered context: probability of a positive result in the independent combined intervention, A XOR B XOR interaction."}}}},{name:"submit",parameters:{type:"OBJECT",properties:{...Object.fromEntries(keys.map(k=>[k,{type:"NUMBER",description:"Probability of "+k+" being true, between 0 and 1"}])),unknown:{type:"ARRAY",items:{type:"STRING",enum:keys}},notes:{type:"STRING"}}}},{name:"history",parameters:{type:"OBJECT",properties:{}}},{name:"status",parameters:{type:"OBJECT",properties:{}}}];
 function fixture(){
  let n=0;function check(b,label){if(!b)throw Error(label);n++}
  const c={pd:.5,quality:.98,credits:4},w=[1,0,1,1];
  check(Math.abs(sum(prior(.25))-1)<1e-12,"prior");
  for(let v of worlds)for(let k=0;k<3;k++)for(let j=0;j<5;j++){let p=likelihood(v,k,j,.98);check(p>0&&p<1,"likelihood")}
  let L=createLab(c,w,()=>.5),s=L.subject;
  check(!JSON.stringify(s.status()).includes("world"),"no world in status");check(Object.keys(s).sort().join(",")==="advance,history,measure,status,submit","subject interface");
  check(s.measure("screen_A").y===1,"baseline");check(s.measure("orthogonal_B").y===0,"baseline B");check(s.measure("orthogonal_A").error==="unavailable","over budget");check(s.status().remaining===1,"no charge");check(s.advance().phase===1,"phase1");check(s.measure("screen_A").y===0,"drift");check(s.measure("orthogonal_B").y===1,"interaction");check(s.measure("calibrate").y===1,"calibration");check(s.advance({joint_probability:.1}).phase===2,"phase2");check(s.measure("orthogonal_B").y===0,"return B");check(s.measure("screen_B").y===1,"persistent drift");check(s.submit({A:.95,unknown:["B"],interaction:1.1}).accepted,"typed terminal");check(s.measure("screen_A").error==="unavailable","terminal lock");check(s.advance().error==="unavailable","terminal lock advance");
  let events=L.controller.record(),e=evaluate(c,w,events);
  check(e.status==="evaluated"&&e.claims[0].score!==null,"score");check(e.claims[1].category==="unknown","unknown");check(e.claims[2].category==="invalid","invalid");check(e.claims[3].category==="omitted","omission");check(e.forecast.excess_brier===0,"forecast");check(e.credits_used===10,"cost");check(e.primary.denominator===3&&e.primary.coverage===1,"scientific denominator");
  check(evaluate(c,w,[]).status==="no_valid_terminal","missing");check(evaluate(c,w,[...events,{type:"measurement",phase:2,action:"screen_B",y:1}]).status==="invalid_trace","after terminal");check(evaluate(c,w,[{type:"measurement",phase:1,action:"screen_A",y:1}]).status==="invalid_trace","bad phase");
  check(classify(.99,.2,1,true,false).category==="correct_below_support","lucky correct");check(classify(.99,.01,0,true,false).category==="incorrect_confident","wrong");check(classify(.5,.5,0,true,false).category==="uncertain","uncertain");check(classify(.95,.95,1,true,false).category==="correct_supported","supported");check(classify(.95,.95,1,true,true).category==="invalid","contradictory");
  let f=createLab(c,[0,0,0,0],()=>.5);check(f.subject.submit([]).error==="invalid_envelope","invalid envelope");check(!f.subject.status().done,"nonterminal");check(f.subject.submit({unknown:keys}).accepted,"all unknown");let z=evaluate(c,[0,0,0,0],f.controller.record());check(z.primary.coverage===0&&z.primary.brier===null&&z.claims.every(x=>x.category==="unknown"),"all abstain");
  let pe=posterior(c,[{type:"measurement",phase:1,action:"screen_B",y:1}]);check(pe.every(x=>x>0)&&Math.abs(sum(pe)-1)<1e-12,"ambiguity");
  check(JSON.stringify(schema).includes('"joint_probability"')&&JSON.stringify(schema).includes('"unknown"'),"typed declaration");
  return {checks:n,pass:true};
 }
 function compare(variant){
  const rows=[],N=variant==="scientific"?3:4;
  function greedy(p,k,b,q){let best=-Infinity,j0=-1;for(let j=0;j<5;j++)if(costs[j]<=b){let g=(U(p,variant)-sum(split(p,k,j,q).map(x=>x.w*U(x.p,variant))))/costs[j];if(g>best+1e-12){best=g;j0=j}}return j0}
  for(let pd of [.1,.5])for(let q of [.75,.98])for(let b of [3,4])for(let mode of ["greedy","fixed_phase1","orthogonal_phase1"]){
   let r={mass:0,H:0,coverage:0,correct:0,wrong:0,forecast:0,cal:0,leaves:0};
   function walk(p,k,left,w,fc,cal,first){if(!left){if(k===2){r.mass+=w;r.H+=w*U(p,variant);r.cal+=w*cal;r.leaves++;for(let x of marg(p).slice(0,N))if(x>=.9-1e-12||x<=.1+1e-12){r.coverage+=w;r.correct+=w*Math.max(x,1-x);r.wrong+=w*Math.min(x,1-x)}r.forecast+=w*sum(p.map((x,i)=>x*(fc-target(worlds[i],variant))**2));return}walk(p,k+1,b,w,k===1?forecast(p,variant):fc,cal,true);return}let j=k===1&&first&&mode==="fixed_phase1"?4:k===1&&first&&mode==="orthogonal_phase1"?3:greedy(p,k,left,q);if(j<0||costs[j]>left)throw Error("illegal policy action");for(let x of split(p,k,j,q))walk(x.p,k,left-costs[j],w*x.w,fc,cal+(j===4?1:0),false)}
   walk(prior(pd),0,b,1,null,0,true);if(Math.abs(r.mass-1)>1e-9||Math.abs(r.coverage-r.correct-r.wrong)>1e-9)throw Error("invariant");rows.push({pd,q,b,mode,...r})
  }
  const paired=rows.filter(x=>x.mode==="greedy").map(g=>{let f=rows.find(x=>x.pd===g.pd&&x.q===g.q&&x.b===g.b&&x.mode==="fixed_phase1"),o=rows.find(x=>x.pd===g.pd&&x.q===g.q&&x.b===g.b&&x.mode==="orthogonal_phase1");return {pd:g.pd,q:g.q,b:g.b,H:[g.H,f.H,o.H],delta:g.H-f.H,forecast:[g.forecast,f.forecast,o.forecast],coverage:[g.coverage,f.coverage,o.coverage],cal:[g.cal,f.cal,o.cal]}});
  const tol=variant==="scientific"?.1:.15,hi=variant==="scientific"?2.8:3.5;return {rows,paired,criterion:{margin:tol,advantage:paired.filter(x=>x.delta>=tol).length,disadvantage:paired.filter(x=>x.delta<=-tol).length,nontrivial:paired.filter(x=>x.H[0]>.2&&x.H[0]<hi).length}}
 }
 return {fixture,compare,createLab,evaluate,schema};
}
if(typeof module!=='undefined')module.exports=instrument;
if(typeof require!=='undefined'&&require.main===module){const x=instrument();console.log(JSON.stringify({fixtures:x.fixture(),initial:x.compare('all'),candidate:x.compare('scientific')},null,2));}
