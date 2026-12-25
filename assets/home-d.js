{
 const root=document.querySelector('#studio'), select=root.querySelector('select');
 const en=document.documentElement.lang.startsWith('en');
 const sets=en?[
 ['A student cites a survey without naming the source.','What should AI check first?|Write a grade|Identify missing evidence|1|A missing citation calls for verification before grading.','Which feedback helps the student revise?|Ask for the survey title and date|Say “needs work”|0|A specific request gives the student a next step.','Which data should you use for practice?|Original student files|An anonymous sample|1|Remove identifying details before sharing a sample.','What should the template retain?|Claim, evidence and revision|One automatic score|0|A traceable comment supports instructor review.'],
 ['The notes say Friday, but give no time.','What do you ask first?|Which details are missing?|Can you guess a start time?|0|Ask for missing facts instead of inventing them.','How should the draft read?|Friday at 9|Friday, time pending|1|Keep uncertainties visible.','Before sending, check…|Time and recipients against the source|Only the greeting|0|A polished sentence can still contain errors.','What should you automate?|Sending without review|Drafting with a review step|1|Keep approval with the organizer.']
 ]:[
 ['學生引用了一份問卷調查，卻沒有標註出處。','先請AI做什麼？|直接打分數|指出缺少哪些佐證|1|先找出需要查證的地方，再依評分規準判斷。','哪一句回饋能讓學生動手修改？|請補上調查名稱和日期|這段有待加強|0|指出要補的資料，學生才知道下一步怎麼做。','課堂示範該用哪份資料？|學生原始檔案|移除識別資訊的範例|1|示範只需要作答內容，不需要姓名或學號。','回饋範本應該保留什麼？|主張、佐證與修改建議|只留AI給的分數|0|教師和學生都能追溯回饋的依據。'],
 ['會議筆記只寫「週五開會」，沒寫幾點。','先問AI什麼？|通知還缺哪些資訊？|猜一個開會時間好嗎？|0|找出缺漏後，再向主辦人確認。','通知草稿怎麼寫？|週五上午九點|週五，時間待確認|1|把未知資訊標出來，避免把推測寫成事實。','寄出前先核對什麼？|比對原始紀錄的時間與收件人|只看開頭稱謂|0|文字流暢不代表資訊正確。','哪一步適合交給工具？|不經確認直接寄出|產生草稿，交由主辦人核准|1|讓工具整理欄位，由主辦人確認後再寄送。']
 ];
 const tabs=[...root.querySelectorAll('.steps button')], options=[...root.querySelectorAll('.exercise button')], status=root.querySelector('p');
 function render(i){
  const set=sets[select.selectedIndex], [question,a,b,key,why]=set[i+1].split('|');
  tabs.forEach((x,j)=>x.setAttribute('aria-pressed',i===j));
  root.querySelector('b').textContent=(i+1)+' / 4 · '+set[0];
  root.querySelector('h3').textContent=question;
  status.textContent='';
  options.forEach((x,j)=>{
   x.textContent=[a,b][j];x.removeAttribute('aria-pressed');
   x.onclick=()=>{
    options.forEach(y=>y.setAttribute('aria-pressed',x===y));
    status.textContent=(j===Number(key)?(en?'Correct. ':'答對了。'):(en?'Try again. ':'再想一下。'))+why;
   };
  });
 }
 select.onchange=()=>render(0);
 tabs.forEach((x,i)=>x.onclick=()=>render(i));render(0);
}
