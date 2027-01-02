const $=s=>document.querySelector(s)
const en=document.documentElement.lang==='en'
const t=(a,b)=>en?b:a
const lessons=[
['AI入門','Basics','認識生成式AI','Generative AI','找一件每天重複做的事，寫下哪些步驟可以交給AI，哪些要自己確認。','Map a daily task. Which steps can AI handle, and which need your review?'],
['提示詞','Prompts','把需求說清楚','Clear prompts','把「幫我整理」改成包含讀者、目的和格式的指令，比較兩次的回答。','Rewrite “Summarize this” with an audience, goal and format. Compare both replies.'],
['工具選擇','Tools','挑選適合的AI工具','Choosing tools','用同一段公開資料測試兩個工具，記錄哪一個更容易查證。','Try two tools on the same public text. Which answer is easier to verify?'],
['教學設計','Teaching','設計一堂課','Lesson design','選一個學習目標，請AI設計活動，再寫下如何判斷學生學會了。','Choose a learning goal. Ask AI for an activity and decide how to assess it.'],
['學術研究','Research','回到文獻查證','Checking sources','選一段AI生成的文獻摘要，回查原文，標出一項有證據支持的說法。','Check an AI summary against the paper. Highlight one supported claim.'],
['雲端整合','Cloud','畫出工作流程','Cloud workflows','畫出報名表到通知信的流程，標出送出前需要人工核對的欄位。','Map a signup form to an email. Mark fields to check before sending.'],
['智慧代理','Agents','設計聊天機器人','Design a chatbot','設計三組課程問答，另寫一個機器人應轉交真人的問題。','Draft three course FAQs and one question to pass to a human.'],
['倫理風險','Ethics','建立發布前檢查表','Review before sharing','檢查一份AI教材的個資、來源和使用權限，列出發布前要修改的地方。','Review a teaching aid for personal data, sources and permissions. List needed edits.']]
const points=[[16,18],[49,15],[83,20],[72,50],[30,49],[16,81],[49,80],[83,81]]
const colors=['#ea7048','#6778b9','#ecae38','#398e90','#ba6284','#4989cf','#e2743e','#559857']
function island(i){
 const color=colors[i]
 const tower=(x,y,h)=>`<g transform="translate(${x} ${y})"><path fill="#ffefce" d="M-17 0v-${h}h34v${h}l-17 7z"/><path fill="#d3b498" d="M0 7v-${h}l17 -7v${h}z"/><path fill="${color}" d="M-23 -${h}l23 -${16+i%3*6} 23 ${16+i%3*6} -23 10z"/><path stroke="#264859" stroke-width="6" d="M-8 -2v-11M8 -6v-8"/></g>`
 const tree=x=>`<g transform="translate(${x} ${85+x%11})"><path stroke="#764d36" stroke-width="5" d="M0 0v-22"/><path fill="#126857" d="M-11 -8L0 -40 11 -8z"/><path fill="#42ac70" d="M-11 -8L0 -40V-6z"/></g>`
 return `<svg viewBox="0 0 200 135" aria-hidden="true"><ellipse cx="100" cy="99" rx="94" ry="31" fill="none" stroke="var(--foam)" stroke-width="2"/><path fill="#aa7149" d="M14 83L36 111 97 126 166 110 186 83Z"/><ellipse cx="100" cy="86" rx="86" ry="31" fill="#ffdf96"/><ellipse cx="100" cy="80" rx="80" ry="28" fill="#a6d96c"/>${tree(45)}${tree(155)}${tower(119,78,19+i%3*7)}${tower(87,88,26+i%4*6)}${tree(57)}<path stroke="#21465a" stroke-width="2" d="M138 89V29"/><path fill="${color}" d="M139 29l26 7 -26 8Z"/><path stroke="#a96e47" stroke-width="5" stroke-dasharray="7 2" d="M105 102l32 19"/></svg>`
}
let current=0,done=new Set()
try{done=new Set(JSON.parse(localStorage.getItem('shih-islands-v1')||'[]'))}catch{}
$('strong').textContent=t('施育廷｜AI實作群島','AI Practice Islands')
$('#language').href=t('islands_en.html','islands.html')
$('#language').textContent=t('EN','中文')
$('#home').href=t('index.html','index_en.html')
$('#home').textContent=t('教材首頁','Course')
$('label span').textContent=t('我完成了這項練習','Practice complete')
$('.go').textContent=t('開啟單元教材 ↗','Open lesson ↗')
$('#prev').textContent=t('← 上一站','← Back')
$('#next').textContent=t('下一站 →','Next →')
$('polyline').setAttribute('points',points.map(([x,y])=>[x*8,y*6].join(',')).join(' '))
const buttons=points.map(([x,y],i)=>{
 const el=document.createElement('button')
 el.className='stop'
 el.style.left=x+'%'
 el.style.top=y+'%'
 el.innerHTML=island(i)+'<span></span>'
 el.onclick=()=>select(i)
 $('#sea').append(el)
 return el
})
function select(i){
 current=i
 const l=lessons[i]
 buttons.forEach((b,j)=>{
  b.setAttribute('aria-pressed',i===j)
  b.querySelector('span').textContent=(done.has(j)?'✓ ':j+1+' ')+lessons[j][+en]
 })
 $('small').textContent=t('第 '+(i+1)+' 站 · 實作任務','UNIT 0'+(i+1)+' / PRACTICE')
 $('h1').textContent=l[2+Number(en)]
 $('aside p').textContent=l[4+Number(en)]
 $('input').checked=done.has(i)
 $('.go').href='units/unit0'+(i+1)+t('.html','_en.html')
 $('#language').hash=String(i+1)
 $('progress').value=done.size
 $('output').textContent=t('已完成 ','Completed ')+done.size+' / 8'
}
$('input').onchange=e=>{
 if(e.target.checked)done.add(current);else done.delete(current)
 try{localStorage.setItem('shih-islands-v1',JSON.stringify([...done]))}catch{}
 select(current)
}
$('#prev').onclick=()=>select((current+7)%8)
$('#next').onclick=()=>select((current+1)%8)
$('#view').textContent=t('清單','List')
$('#light').textContent=t('夜晚','Night')
$('#view').onclick=()=>$('#view').textContent=$('#sea').classList.toggle('list')?t('地圖','Map'):t('清單','List')
$('#light').onclick=()=>$('#light').textContent=document.body.classList.toggle('night')?t('白天','Day'):t('夜晚','Night')
select(/^[#][1-8]$/.test(location.hash)?Number(location.hash.slice(1))-1:0)
