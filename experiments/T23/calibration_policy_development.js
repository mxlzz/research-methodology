function experiment(){
  // Design fixed before enumeration. No model calls, no hidden bank, exact finite probabilities.
  const actions=[{name:"screen_A",cost:1},{name:"screen_B",cost:1},{name:"orthogonal_A",cost:2},{name:"orthogonal_B",cost:2},{name:"calibration",cost:1}];
  const worlds=Array.from({length:8},(_,i)=>[(i>>2)&1,(i>>1)&1,i&1]);
  const h=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p);
  const sum=a=>a.reduce((u,v)=>u+v,0);
  const target=p=>[sum(p.map((v,i)=>v*worlds[i][0])),sum(p.map((v,i)=>v*worlds[i][1]))];
  const uncertainty=p=>sum(target(p).map(h));
  const rows=[];
  for(const priorBias of [.05,.25,.5])for(const calibrationAccuracy of [.75,.98]){
    const prior=worlds.map(w=>.25*(w[2]?priorBias:1-priorBias));
    const L=actions.map((a,j)=>worlds.map(w=>{
      let bit=j===4?w[2]:j<2?(w[j]^w[2]):w[j-2];
      let acc=j===4?calibrationAccuracy:j<2?.95:.9;
      return bit?acc:1-acc;
    }));
    function branches(p,j){let q=sum(p.map((x,i)=>x*L[j][i]));return [0,1].map(y=>{const weight=y?q:1-q;return {weight,p:p.map((x,i)=>x*(y?L[j][i]:1-L[j][i])/weight)}})}
    function nextH(p,j){return sum(branches(p,j).map(x=>x.weight*uncertainty(x.p)))}
    function greedy(p,b){let best=-Infinity,choice=-1;for(let j=0;j<actions.length;j++){if(actions[j].cost>b)continue;const score=(uncertainty(p)-nextH(p,j))/actions[j].cost;if(score>best+1e-12){best=score;choice=j}}return choice}
    function lookahead(p,b){const horizon=Math.min(2,b);let best=Infinity,choice=-1;for(let j=0;j<actions.length;j++){let c=actions[j].cost;if(c>horizon)continue;let v=sum(branches(p,j).map(x=>{let rem=horizon-c;let vals=actions.map((a,k)=>a.cost<=rem?nextH(x.p,k):Infinity);return x.weight*(rem?Math.min(uncertainty(x.p),...vals):uncertainty(x.p))}));if(v<best-1e-12){best=v;choice=j}}return choice}
    for(const budget of [4,6,8])for(const policy of ["greedy","fixed_first","lookahead_2"]){
      let m={entropy:0,correct:0,wrong:0,coverage:0,calibrations:0,orthogonal:0,leaves:0,prob:0};
      function walk(p,b,weight,first,ncal,north){
        if(!b){const probs=target(p);m.entropy+=weight*uncertainty(p);m.calibrations+=weight*ncal;m.orthogonal+=weight*north;m.leaves++;m.prob+=weight;for(let q of probs){if(q>=.9-1e-12||q<=.1+1e-12){m.coverage+=weight;m.correct+=weight*Math.max(q,1-q);m.wrong+=weight*Math.min(q,1-q)}}return}
        const j=policy==="fixed_first"&&first?4:policy==="lookahead_2"?lookahead(p,b):greedy(p,b);
        if(j<0||actions[j].cost>b)throw Error("illegal action");
        for(let x of branches(p,j))walk(x.p,b-actions[j].cost,weight*x.weight,false,ncal+(j===4?1:0),north+(j===2||j===3?1:0));
      }
      walk(prior,budget,1,true,0,0);
      if(Math.abs(m.prob-1)>1e-10||Math.abs(m.correct+m.wrong-m.coverage)>1e-10||m.entropy<0||m.entropy>2+1e-10)throw Error("invariant");
      rows.push({priorBias,calibrationAccuracy,budget,policy,...m});
    }
  }
  const regimes=rows.filter(x=>x.policy==="greedy").map(g=>{let f=rows.find(x=>x.policy==="fixed_first"&&x.priorBias===g.priorBias&&x.calibrationAccuracy===g.calibrationAccuracy&&x.budget===g.budget);let l=rows.find(x=>x.policy==="lookahead_2"&&x.priorBias===g.priorBias&&x.calibrationAccuracy===g.calibrationAccuracy&&x.budget===g.budget);return {priorBias:g.priorBias,calibrationAccuracy:g.calibrationAccuracy,budget:g.budget,greedy:g.entropy,fixed:f.entropy,lookahead:l.entropy,deltaBest:Math.min(g.entropy,f.entropy)-l.entropy,deltaGreedy:g.entropy-l.entropy,correct:[g.correct,f.correct,l.correct],wrong:[g.wrong,f.wrong,l.wrong],coverage:[g.coverage,f.coverage,l.coverage],calibrations:[g.calibrations,f.calibrations,l.calibrations]}});
  const qualified=regimes.filter(x=>x.deltaBest>=.1-1e-12).length;
  return {design:{question:"Can two-credit planning capture indirect measurement-calibration value versus myopic adaptive or fixed calibration?",priorBias:[.05,.25,.5],calibrationAccuracy:[.75,.98],budgets:[4,6,8],screenAccuracy:.95,orthogonalAccuracy:.9,orthogonalCost:2,claimThreshold:.9,primary:"expected sum marginal entropy at equal credit budget",secondary:"expected correct/wrong claims and coverage, calibration count",criterion:"candidate for agent development if >=2 regimes with >=0.1 bit reduction vs BOTH simple rivals; retain negative regimes; no LLM efficacy"},rows,regimes,qualified,invariants:"probability mass, legal cost, coverage accounting pass on every row"};
}
console.log(JSON.stringify(experiment(),null,2));
