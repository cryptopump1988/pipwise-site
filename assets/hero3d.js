{
const star='<svg viewBox="0 0 24 24" fill="none" stroke="#8FA8FF" stroke-width="1.8" stroke-linejoin="round"><path d="m12 3 2.8 5.8 6.2.9-4.5 4.4 1.1 6.3L12 17.4l-5.600 3 1.100-6.300L3 9.700l6.200-.9z"/></svg>';
const F=[
 ['Websites','/build/','<img src="/img/barber-sm.jpg" alt="" draggable="false">'],
 ['AI phone agent','/ai/','<div class="bd3"><div class="bb">Hi, can I book a boiler service this week?</div><div class="bb me">Yes. Thursday 10:00 or Friday 14:30?</div><div class="bb">Thursday please</div><div class="bb me">You\'re booked.</div></div>'],
 ['Dashboards','/bi/','<div class="bd3"><span>Weekly bookings, sample</span><b class="big3">215</b><div class="brs">'+[38,45,42,54,51,63,60,72,84,96].map(h=>`<i style="height:${h}%"></i>`).join('')+'</div></div>'],
 ['Online booking','/build/','<div class="bd3"><span>Pick a time</span><div class="cal"><i class="no">9:00</i><i>9:30</i><i>10:00</i><i>10:30</i><i class="on">11:00</i><i class="no">11:30</i><i>12:00</i><i>14:00</i><i>14:30</i></div><div class="ctaq">Confirm 11:00</div></div>'],
 ['Google reviews','/growth/','<div class="bd3"><b class="big3" style="font-size:20px;line-height:1.15">How was your visit?</b><span>Sent by text after every job</span><div class="st">'+star.repeat(5)+'</div><div class="ctaq">Review us on Google</div></div>'],
 ['Automation','/ai/','<div class="bd3"><div class="fl">New enquiry</div><div class="fl">Quote sent</div><div class="fl">Reminder at 24 h</div><div class="fl">Added to your sheet</div></div>']];
const $=i=>document.getElementById(i),st=$('stage'),sp=$('spin'),cap=$('hcap'),calm=matchMedia('(prefers-reduced-motion:reduce)');
const list=F,step=360/F.length;let ang=0,vel=0,goal=null,hold=0,drag=null,seen=true,sh=[],cur=-1;
function build(){
 const m=st.clientWidth<460;
 const w=m?150:206,h=m?256:300,r=w/2/Math.tan(Math.PI/6)+14;
 sp.innerHTML=list.map((f,i)=>`<div class="pn" style="width:${w}px;height:${h}px;left:${-w/2}px;top:${-h/2}px;transform:rotateY(${i*step}deg) translateZ(${r}px)"><div class="fc"><div class="hd">${f[0]}</div>${f[2]}<div class="sh"></div></div><div class="bk">pipwise/labs</div></div>`).join('');
 if(m)sp.querySelectorAll('.bd3').forEach(e=>{e.style.fontSize='11px';e.style.padding='10px';e.style.gap='6px'});
 sh=[...sp.querySelectorAll('.sh')];cur=-1;draw()}
function draw(){
 sp.style.transform=`translateZ(-120px) rotateX(-10deg) rotateY(${ang}deg)`;
 sh.forEach((e,i)=>{const c=Math.cos((ang+i*step)*Math.PI/180);e.style.opacity=Math.min(.78,(1-c)*.62).toFixed(3)});
 const n=((Math.round(-ang/step)%list.length)+list.length)%list.length;
 if(n!==cur){cur=n;cap.textContent=list[n][0]+' →';cap.href=list[n][1]}}
let last=0;
function tick(t){const d=Math.min(50,t-last)/1000;last=t;
 if(seen&&!drag){
  if(goal!==null){ang+=(goal-ang)*(1-Math.exp(-6*d));if(Math.abs(goal-ang)<.05){ang=goal;goal=null;hold=t+1400}}
  else if(Math.abs(vel)>12){ang+=vel*d;vel*=Math.exp(-2.500*d)}
  else if(!calm.matches&&t>hold)ang-=20*d
  draw()}
 requestAnimationFrame(tick)}
const go=k=>{vel=0;goal=(Math.round((goal??ang)/step)+k)*step;if(calm.matches){ang=goal;goal=null;draw()}};
$('hprev').onclick=()=>go(1);$('hnext').onclick=()=>go(-1);
st.addEventListener('pointerdown',e=>{drag={x:e.clientX,t:e.timeStamp};vel=0;goal=null;st.setPointerCapture(e.pointerId)});
st.addEventListener('pointermove',e=>{if(!drag)return;const dx=(e.clientX-drag.x)*.35,dt=Math.max(8,e.timeStamp-drag.t)/1000;ang+=dx;vel=Math.max(-500,Math.min(500,dx/dt));drag={x:e.clientX,t:e.timeStamp};draw()});
const up=()=>{if(drag){drag=null;if(calm.matches)vel=0}};
st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);
new IntersectionObserver(e=>{seen=e[0].isIntersecting}).observe(st);
let pw=0;const rs=new ResizeObserver(()=>{if(st.clientWidth!==pw){pw=st.clientWidth;build()}});rs.observe(st);
build();requestAnimationFrame(tick);
}
