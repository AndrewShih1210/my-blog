
(()=>{
const data=JSON.parse(document.querySelector('#lesson-data').textContent);
const en=document.documentElement.lang.startsWith('en');
const root=document.querySelector('.demo'),q=s=>root.querySelector(s),buttons=root.querySelectorAll('.switches button'),c=q('canvas'),ctx=c.getContext('2d');
const motion=()=>window.gsap&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
const cursor={step:0};
function draw(){
 const w=c.clientWidth,h=c.clientHeight,r=Math.min(devicePixelRatio,2);
 c.width=w*r;c.height=h*r;ctx.scale(r,r);
 const x=t=>w*(.12+.76*t/3),y=t=>h-52+12*Math.cos(t*2);
 ctx.strokeStyle='#74cbff80';ctx.beginPath();
 for(let j=0;j<=150;j++)ctx.lineTo(x(j/50),y(j/50));ctx.stroke();
 for(const t of [0,1,2,3,cursor.step]){ctx.beginPath();ctx.arc(x(t),y(t),t===cursor.step?8:4,0,Math.PI*2);ctx.fillStyle=t===cursor.step?'#ffce7a':'#9addff';ctx.fill()}
}
new ResizeObserver(draw).observe(c);
q('.copy').onclick=async()=>{
 const target=q('.sample p');
 try{await navigator.clipboard.writeText(target.textContent);q('.copy').textContent=en?'Copied':'已複製'}
 catch{const selection=window.getSelection();selection.selectAllChildren(target);q('.copy').textContent=en?'Selected. Copy manually.':'已選取，請手動複製'}
};
q('.draft').onclick=()=>q('.sample p').textContent=en?'Correct. The notes say “draft”. Please bring a draft of your poster, not a finished poster.':'答對了！原始筆記寫的是「草稿」。通知應改成「請帶海報草稿」，避免同事誤以為必須提前完稿。';
q('.final').onclick=()=>q('.sample p').textContent=en?'Look again at the original notes. The AI added a deadline by asking for a final version. Try again.':'再看一次原始筆記。AI把討論中的作品改成了完成品，請再選一次。';
buttons.forEach((button,i)=>button.onclick=()=>{
 buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 q('.quiz').hidden=i!==2;
 q('.copy').hidden=i!==3;
 q('.copy').textContent=en?'Copy prompt':'複製提示詞';
 const [label,title,body,example]=data[i];
 q('small').textContent='0'+(i+1)+' / 04　'+label;q('h3').textContent=title;q('.lesson p').textContent=body;q('.sample p').innerText=example;
 if(motion()){gsap.to(cursor,{step:i,duration:.55,onUpdate:draw,overwrite:true});gsap.fromTo(q('.sample div'),{opacity:.3,y:10},{opacity:1,y:0,duration:.35,overwrite:true})}
 else{cursor.step=i;draw()}
});
if(motion()){
 gsap.from('.hero .identity,.hero h1,.hero .lead,.hero figure',{y:14,opacity:0,duration:.55,stagger:.08});
 const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){observer.unobserve(e.target);gsap.from(e.target,{y:20,opacity:.25,duration:.55})}}));
 document.querySelectorAll('.section-head').forEach(el=>observer.observe(el));
}
})();

