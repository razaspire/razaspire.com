const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)]
const reduced=matchMedia('(prefers-reduced-motion: reduce)')
function theme(dark){
 document.documentElement.classList.toggle('dark',dark)
 all('.brand img').forEach(img=>img.src=dark?'logo-night.png':'logo-day.png')
 all('.modes button').forEach((b,i)=>b.setAttribute('aria-pressed',Boolean(i)===dark))
}
let pref
try{pref=localStorage.getItem('razaspire-theme')}catch{}
theme(pref==='dark')
all('.modes button').forEach((b,i)=>b.onclick=()=>{theme(!!i);try{localStorage.setItem('razaspire-theme',i?'dark':'light')}catch{}})
function toggle(on){$('#nav').classList.toggle('open',on);$('#menu').setAttribute('aria-expanded',on)}
$('#menu').onclick=()=>toggle(!$('#nav').classList.contains('open'))
document.addEventListener('click',e=>{if(!e.target.closest('#menu'))toggle(false)})
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('#nav').classList.contains('open')){toggle(false);$('#menu').focus()}})
const views=[
 ['Project overview','Delivery app · Sprint 04',['Shipped',24,'6 this week','In review',9,'3 due today','Blocked',2,'Needs input'],'Completed tasks','+6 this week',[33,50,38,57,52,66,60,79,71,93]],
 ['Release roadmap','Delivery app · Quarter 2',['Planned',18,'This quarter','Started',8,'2 this week','Waiting',1,'Partner API'],'Milestones reached','8 of 10',[10,10,20,30,40,40,50,60,70,80]],
 ['Design review','Delivery app · Rescheduling',['Screens',16,'4 updated','Approved',12,'2 today','Comments',5,'Open threads'],'Screens approved','75% reviewed',[8,16,20,24,32,40,55,55,65,75]],
 ['Device testing','Delivery app · Build 128',['Passed',86,'4 devices','Running',12,'iPhone tests','Failed',2,'Retest today'],'Checks passed','86% passing',[32,40,41,50,49,65,69,73,82,86]],
 ['Release history','Delivery app · Version 1.4',['Builds',14,'This month','Published',4,'Latest 1.4','Hotfixes',1,'Closed'],'Rollout by day','100% live',[5,10,20,20,40,45,55,70,90,100]]
]
if($('.hero')) all('aside button').forEach((b,i)=>b.onclick=()=>{
 const [title,sub,items,metric,trend,heights]=views[i]
 all('aside button').forEach(a=>a.setAttribute('aria-pressed',a===b))
 $('#viewtitle').textContent=title;$('#subtitle').textContent=sub;$('#measure').textContent=metric;$('#trend').textContent=trend
 all('#metrics>div').forEach((el,j)=>{el.firstChild.textContent=items[3*j];el.querySelector('strong').textContent=items[3*j+1];el.querySelector('small').textContent=items[3*j+2]})
 all('.graph i').forEach((el,j)=>el.style.setProperty('--v',heights[j]+'%'))
})
all('.tabs button').forEach((b,i)=>b.onclick=()=>{
 all('.tabs button').forEach(a=>a.setAttribute('aria-pressed',a===b))
 all('.included').forEach(e=>e.hidden=!!i);all('.quote').forEach(e=>e.hidden=!i)
})

if($('.hero')){
const lead=$('.lead'),stage=$('.stage')
let pending=false
function motion(){
 pending=false
 if(reduced.matches||innerWidth<=660){lead.removeAttribute('style');stage.removeAttribute('style');return}
 const y=Math.max(0,scrollY),f=Math.min(1,y/500)
 lead.style.transform='scale('+(1-.025*f)+')'
 lead.style.opacity=1-.25*f
 stage.style.transform='scale('+(0.945+.055*f)+')'
}
function schedule(){if(!pending){pending=true;requestAnimationFrame(motion)}}
addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);reduced.addEventListener('change',schedule);motion()
if('IntersectionObserver' in window){
 const watch=new IntersectionObserver(entries=>entries.forEach(({isIntersecting,target})=>{
 if(!isIntersecting)return
 target.classList.add('visible');watch.unobserve(target)
 if(!reduced.matches)target.querySelectorAll('[data-count]').forEach(el=>{
 const start=performance.now(),end=Number(el.dataset.count)
 const frame=t=>{const f=Math.min(1,Math.max(0,(t-start)/1000));el.textContent=Math.round(end*(1-(1-f)**3));if(f<1)requestAnimationFrame(frame)}
 requestAnimationFrame(frame)
 })
 }),{rootMargin:'0px 0px 40px 0px'})
 all('.statement,.sectionTitle,.grid,.split,.appbox,.briefs,.twins,.cta h2').forEach(el=>{el.classList.add('reveal');watch.observe(el)})
}
}
const phases=[
 ['Test the riskiest assumption','Will a customer choose a class before creating an account?','A clickable booking flow to test with prospective users.','design'],
 ['Choose a complete first task','What should a customer be able to do on day one?','Choose a session, pay and receive a confirmation email.','web'],
 ['Improve one existing flow','Where do customers pause or ask for help?','A tested improvement to sign-in and account recovery.','mobile'],
 ['Prepare for release','Which devices and upgrade paths do you need to support?','A release candidate, test checklist and store submission notes.','launch']]
all('.routegrid button').forEach((b,i)=>b.onclick=()=>{
 all('.routegrid button').forEach(a=>a.setAttribute('aria-pressed',a===b))
 const article=$('.routegrid article'),[h,p,m,s]=phases[i]
 article.querySelector('h3').textContent=h
 article.querySelector('p').textContent=p
 article.querySelector('p:last-of-type').textContent=m
 const a=article.querySelector('a');a.href='/services/'+s+'/';a.textContent='Explore this service'
})
const params=new URLSearchParams(location.search)
all('.inquiry form,.request form').forEach(form=>{
 const service=form.elements.namedItem('service')
 if(service&&params.get('service')&&Array.from(service.options).some(o=>o.value===params.get('service')))service.value=params.get('service')
 if(service&&/^\d{1,7}$/.test(params.get("estimate")))form.elements.namedItem("budget").value="Planning estimate: "+Number(params.get("estimate")).toLocaleString("en-US")+" USD"
 if(service)try{const b=sessionStorage.getItem('brief');if(params.get('plan')&&b){form.elements.namedItem('brief').value=b;sessionStorage.removeItem('brief')}}catch{}
 form.querySelector('.draft').onclick=e=>{if(!form.reportValidity())return;
 e.preventDefault()
 const body=Array.from(new FormData(form)).filter(([k,v])=>v&&k!=='website').map(([k,v])=>k[0].toUpperCase()+k.slice(1)+': '+v).join('\n')
 const address=(service?'hello':'support')+'@razaspire.com'
 location.href='mailto:'+address+'?subject='+encodeURIComponent(service?'New project – '+service.value:'App support')+'&body='+encodeURIComponent(body)
 form.querySelector('[role=status]').textContent='Send your draft in your mail app. If no window opened, contact '+address+'.'
 }
})
const money=n=>'$'+Math.round(n).toLocaleString('en-US')
all('section.budget form').forEach((f,i)=>{
 const ranges=[...f.querySelectorAll('[type=range]')],checks=[...f.querySelectorAll('[type=checkbox]')],sel=f.querySelector('select')
 function update(){
 const [a,b,c]=ranges.map(r=>Number(r.value))
 f.querySelectorAll('.sliderValue').forEach((o,j)=>{o.textContent=ranges[j].value+(i?'':[' h',' USD','%'][j]);ranges[j].setAttribute('aria-valuetext',o.textContent)})
 if(i){const hrs=a*(b-c)/60;$('.hours').textContent=Math.abs(+hrs.toFixed(1))+' hours '+(hrs>=0?'saved':'added');return}
 const h=Math.round(a*(1+(checks[0].checked?.2:0)+(checks[1].checked?.25:0))),cost=h*b
 $('.quote strong').textContent=money(cost*(1+c/100))
 all('.quote dd').forEach((d,j)=>d.textContent=[h+' hours',money(cost),money(cost*c/100)][j])
 $('.meter i').style.width=10000/(100+c)+'%'
 $('.quote a').href='/contact/?service='+encodeURIComponent(sel.selectedOptions[0].text)+'&estimate='+Math.round(cost*(1+c/100))
 }
 if(sel)sel.onchange=()=>{ranges[0].value=[160,200,120,60,80,40,90][sel.selectedIndex];update()}
 if(sel&&/^[0-6]$/.test(params.get('type'))){sel.selectedIndex=Number(params.get('type'));sel.onchange()}
 f.oninput=update;f.onsubmit=e=>e.preventDefault();f.querySelector('.reset').onclick=()=>{f.reset();update()};update()
})
if($('.plan')){
 const groups=all('.plan>div:first-child .choices'),copy=$('.planresult p'),link=$('.planresult a')
 function choose(g,i){[...groups[g].children].forEach((b,j)=>b.setAttribute('aria-pressed',i===j))}
 groups.forEach((group,g)=>{let i=Number(params.get(g?'goal':'type'));choose(g,Number.isInteger(i)&&group.children[i]?i:0)
 Array.from(group.children).forEach((b,i)=>b.onclick=()=>{choose(g,i);update()})})
 function update(){
 const [a,b]=groups.map(g=>g.querySelector('[aria-pressed=true]').textContent)
 const j=Array.from(groups[0].children).findIndex(el=>el.textContent===a)
 const milestone=['A web flow across desktop and mobile browsers.','An installable build covering one task on a device.','A sample set of questions with human-reviewed answers.','A clickable prototype for the most uncertain step.','A test transaction synchronized between two systems.','A tested release candidate and store submission checklist.','A working homepage and a service page with a tested contact form.'][j]
 copy.textContent=[a+' — '+b,$('#task').value.trim(),'First milestone — '+milestone].filter(Boolean).join('\n\n')
 link.href='/contact/?plan=1&service='+encodeURIComponent(a)
 }
 $('#task').oninput=update;update()
 link.onclick=()=>{try{sessionStorage.setItem('brief',copy.textContent)}catch{}}
 $('.planresult button').onclick=async()=>{try{await navigator.clipboard.writeText(copy.textContent);$('.planresult span').textContent='Brief copied.'}catch{$('.planresult span').textContent='Select the brief above to copy it.'}}
}
if($('.elevation')){
 let offline=false,saved=false
 const tog=$('.experiment .tools button'),save=$('.experiment .btn')
 function render(){
 tog.textContent=offline?'Go online':'Go offline';tog.setAttribute('aria-pressed',offline)
 save.textContent=saved?'Remove saved trail':'Save trail'
 save.disabled=offline&&!saved
 $('.experiment strong').hidden=$('.elevation').hidden=offline&&!saved
 $('.experiment p').textContent=offline?(saved?'Offline. Your saved route is available.':'No connection. Go online to save this route.'):(saved?'Saved. Try going offline.':'Save this route before you lose signal.')
 }
 tog.onclick=()=>{offline=!offline;render()};save.onclick=()=>{saved=!saved;render()};render()
}else if($('.experiment')){
 const confirm=$('.experiment .btn'),status=$('.experiment [role=status]')
 let booked=false
 all('.experiment .choices button').forEach(b=>b.onclick=()=>{
 all('.experiment .choices button').forEach(t=>t.setAttribute('aria-pressed',b===t))
 confirm.disabled=b.textContent==='10:00';booked=false;confirm.textContent='Schedule review'
 status.textContent=confirm.disabled?'Conflict with the team standup. Pick another time.':'Available at '+b.textContent+'.'
 })
 confirm.onclick=()=>{booked=!booked;status.textContent=booked?'Review scheduled for Tuesday at '+$('.experiment [aria-pressed=true]').textContent+'.':'Review cancelled.';confirm.textContent=booked?'Cancel review':'Schedule review';all('.experiment .choices button').forEach(b=>b.disabled=booked)}
}

all('#news,#waitlist,.inquiry form,.request form').forEach(form=>{
 const status=form.id==='news'?$('#notice'):form.querySelector('[role=status]')
 const btn=form.querySelector('button:not(.draft)')
 form.onsubmit=async e=>{
  e.preventDefault()
  if(btn.disabled)return
  const d=Object.fromEntries(new FormData(form))
  if(form.id==='news')Object.assign(d,{name:'Studio updates',service:'Studio updates',brief:'Please send a confirmation request for studio updates.'})
  else if(form.id==='waitlist')Object.assign(d,{name:'Waitlist',service:'App waitlist',slug:form.dataset.slug,brief:'Notify me about the launch of '+form.dataset.slug})
  else if(d.product)Object.assign(d,{service:'App support',brief:[d.product,d.device,d.message].join('\n')})
  else d.brief=[d.brief,'Target date: '+(d.date||'Flexible'),'Budget: '+(d.budget||'Undecided')].join('\n')
  btn.disabled=true;status.textContent='Sending…'
  try{
   const res=await fetch('/api/inquiry/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d),signal:AbortSignal.timeout(20000)})
   if(res.status!==204)throw Error(String(res.status))
   status.textContent=form.id==='news'?'Request sent. We’ll ask you to confirm by email.':form.id==='waitlist'?'Request sent. We’ll email you at launch.':'Message sent. Thank you for getting in touch.'
   form.reset()
  }catch(err){
   status.textContent=err.message==='429'?'Please wait ten minutes before trying again.':'Delivery unconfirmed. Please email '+(d.product?'support':'hello')+'@razaspire.com.'
  }finally{btn.disabled=false}
 }
})
$('#notice').textContent='We’ll ask you to confirm by email.'
