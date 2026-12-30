{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const keep={set(k,v){try{sessionStorage.setItem(k,v)}catch{}},take(k){try{const v=sessionStorage.getItem(k);sessionStorage.removeItem(k);return v}catch{return null}}};
const esc=v=>String(v).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const MAIL='sergio@harashyn.com';

/* mobile menu, footer groups */
const nav=o=>{$('#nav').classList.toggle('open',o);$('#menu').setAttribute('aria-expanded',o);$('#menu').textContent=o?'Close':'Menu'};
$('#menu').onclick=()=>nav(!$('#nav').classList.contains('open'));$('#nav').onclick=e=>{if(e.target.closest('a'))nav(false)};
addEventListener('keydown',e=>{if(e.key=='Escape'&&$('#nav').classList.contains('open')){nav(false);$('#menu').focus()}});
document.addEventListener('click',e=>{if(!e.target.closest('.bar'))nav(false)});
const small=matchMedia('(max-width:900px)'),fold=()=>$$('.fg details').forEach(d=>d.open=!small.matches);fold();small.addEventListener('change',fold);

/* hero concept: the workflow lights up step by step, then the platform; a video on phones */
if($('.stage')){
  const scenes=$$('.scene'),frames=[[0,1],[0,2],[0,3],[0,4],[0,4],[1,1],[1,2],[1,3]];let f=calm?4:0,timer=null;
  const draw=()=>{const [s,n]=frames[f];scenes.forEach((x,i)=>{x.classList.toggle('on',i==s);[...x.querySelectorAll('li')].forEach((l,j)=>l.classList.toggle('lit',i==s&&(s?j==n-1:j<n)))})};
  const clip=$('#clip'),phone=matchMedia('(max-width:760px)');
  const button=()=>{const on=phone.matches?!clip.paused:timer;$('#play').innerHTML=`<svg class="ic"><use href="#i-${on?'pause':'play'}"/></svg>`;$('#play').setAttribute('aria-label',on?'Pause preview':'Play preview')};
  /* phones show the video, wider screens the drawn scenes; only the visible one runs */
  const run=on=>{clearInterval(timer);timer=on&&!phone.matches?setInterval(()=>{f=(f+1)%frames.length;draw()},1400):null;if(on&&phone.matches){clip.muted=true;clip.play().catch(button)}else clip.pause();button()};
  clip.onplay=clip.onpause=button;phone.addEventListener('change',()=>run(!calm));
  $('#play').onclick=()=>run(phone.matches?clip.paused:!timer);draw();run(!calm);
}

/* factory demo: three steps run, the last one waits for a person */
if($('#run-flow')){
  const steps=$$('.board li'),state=$('.state'),note=$('#flow-note'),ask=$('.ask'),go=$('#run-flow'),names={running:'Running',done:'Done',waiting:'Review',skipped:'Skipped'};let t;
  const set=(i,s)=>{steps[i].dataset.s=s;steps[i].querySelector('em').textContent=names[s]||''};
  const end=(s,text,label)=>{set(3,s);state.textContent=label;note.textContent=text;go.disabled=false;go.textContent='Run again'};
  go.onclick=()=>{clearTimeout(t);steps.forEach((_,i)=>set(i,''));ask.hidden=true;go.disabled=true;state.textContent='Running';note.textContent='Processing a simulated incoming lead.';
    const next=i=>{set(i,'running');t=setTimeout(()=>{set(i,'done');if(i<2)return next(i+1);set(3,'waiting');state.textContent='Awaiting approval';ask.hidden=false;note.textContent='Human approval is required before the booking step.'},700)};next(0)};
  $('#yes').onclick=()=>{ask.hidden=true;set(3,'running');state.textContent='Running';t=setTimeout(()=>end('done','Demo complete. A meeting proposal was prepared. No real meeting was booked.','Completed'),700)};
  $('#no').onclick=()=>{ask.hidden=true;end('skipped','Demo stopped at human review. No booking action was performed.','Declined')};
}

/* work filter */
$$('.chips button').forEach(b=>b.onclick=()=>{$$('.chips button').forEach(x=>x.setAttribute('aria-pressed',x==b));$$('.work .card').forEach(c=>c.hidden=b.dataset.f!='All'&&c.dataset.cat!=b.dataset.f)});

/* recommendations */
if($('#rail')){const r=$('#rail'),go=d=>r.scrollBy({left:d*r.firstElementChild.offsetWidth,behavior:calm?'auto':'smooth'});$('#rp').onclick=()=>go(-1);$('#rn').onclick=()=>go(1);r.onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d){e.preventDefault();go(d)}}}

const copy=async(text,out)=>{try{await navigator.clipboard.writeText(text);out.textContent='Copied.'}catch{out.textContent='Copying is blocked in this browser. Select the text and copy it by hand.'}};

/* partnership audit: local rules, nothing leaves the page */
const options=[
{title:'White-label AI and product delivery',types:['Agency or consultancy','Professional services'],goals:['revenue','clients'],assets:['clients','expertise','distribution'],k:/agency|consult|design|marketing|client|service/i,reason:'Combine your customer relationships and domain knowledge with H&P product design, AI implementation and workflow delivery.',model:'Project delivery fee or white-label service package; agreed margin and responsibilities.',pilot:'Choose one customer need and define a joint proposal with a clear scope and delivery owner.'},
{title:'Co-develop a vertical AI product',types:['Software or SaaS','Startup or founder','Enterprise or operations'],goals:['product','revenue'],assets:['expertise','tech','capital'],k:/software|saas|platform|product|industry|app|data/i,reason:'Combine your domain insight or technology with H&P product strategy, AI workflows and experience design.',model:'Joint development fee, licensing, subscription or negotiated revenue share.',pilot:'Validate one narrow use case with target users and agree IP, commercial terms and success criteria before building.'},
{title:'Referral and co-selling partnership',types:['Agency or consultancy','Professional services','E-commerce or retail'],goals:['clients','revenue'],assets:['clients','distribution'],k:/sales|lead|customer|distribution|partner|network/i,reason:'Use complementary offerings to introduce qualified prospects and pursue opportunities together.',model:'Written referral fee, reseller margin or project-specific co-selling agreement.',pilot:'Identify a shared ideal customer profile and test one qualified introduction with mutual permission.'},
{title:'AI operations and automation pilot',types:['Enterprise or operations','E-commerce or retail','Professional services'],goals:['automation','explore'],assets:['expertise','capital','tech'],k:/process|workflow|operation|logistic|automat|manual|support/i,reason:'Pair your operational expertise with H&P workflow discovery, integration and human-supervised agent solutions.',model:'Paid workflow discovery and pilot, followed by implementation or ongoing managed services.',pilot:'Map one repetitive workflow, establish a baseline and test a limited automation with review controls.'},
{title:'Content and growth automation package',types:['E-commerce or retail','Agency or consultancy','Startup or founder'],goals:['clients','revenue','automation'],assets:['distribution','clients','expertise'],k:/content|social|ecommerce|retail|creative|brand|market|growth/i,reason:'Combine your audience and market knowledge with H&P design and review-ready AI content workflows.',model:'Co-branded monthly service package, with defined scope, cost and revenue allocation.',pilot:'Create a controlled test campaign for one segment and measure qualified engagement, effort and conversion.'},
{title:'Joint discovery and strategy engagement',types:['Other','Startup or founder'],goals:['explore','product'],assets:['expertise','capital'],k:/strateg|idea|launch|discov|opportunit/i,reason:'Explore a specific business challenge using your market insight and H&P product and AI strategy.',model:'A fixed-scope paid discovery or workshop; agree separately on follow-on delivery.',pilot:'Run a structured discovery session, compare three use cases and choose a feasible next experiment.'}];
if($('#audit-form'))$('#audit-form').onsubmit=e=>{
  e.preventDefault();const form=e.target,d=new FormData(form),get=k=>(d.get(k)||'').trim(),company=get('company'),type=get('type'),goal=get('goal'),text=get('offering')+' '+get('context'),assets=d.getAll('assets'),goalText=form.goal.selectedOptions[0].textContent;
  const top=options.map(o=>{const why=[];let score=0;if(o.types.includes(type)){score+=3;why.push('business type')}if(o.goals.includes(goal)){score+=5;why.push('partnership goal')}const n=o.assets.filter(a=>assets.includes(a)).length;if(n){score+=n*2;why.push('available resources')}if(o.k.test(text)){score+=2;why.push('description')}return{...o,score,why}}).sort((a,b)=>b.score-a.score).slice(0,3);
  const report=[`Partnership audit for ${company}`,`Business type: ${type}`,`Goal: ${goalText}`,`Company offering: ${get('offering')}`,...(get('website')?[`Website: ${get('website')}`]:[]),...(get('context')?[`Context: ${get('context')}`]:[]),'',...top.map((o,i)=>`${i+1}. ${o.title}\n${o.reason}\nRevenue model: ${o.model}\nPilot: ${o.pilot}\n`),'Preliminary rules-based suggestions. Validate commercial fit, costs, legal terms, IP, privacy and capacity together.'].join('\n');
  const out=$('#audit-result');out.innerHTML=`<h3 tabindex="-1">Partnership opportunities for ${esc(company)}</h3><p>${esc(type)} · ${esc(goalText)}</p><p class="small" style="margin-bottom:20px">Three suggested directions based on your answers, ranked by relevance. These are not verified deals or revenue forecasts.</p>`+top.map((o,i)=>`<article class="match"><span class="tag">${i?'Alternative '+i:'Top match'}</span><h4>${o.title}</h4><p>${o.reason}</p><p class="small">Matched on ${o.why.join(', ')||'general collaboration potential'}.</p><dl><dt>Revenue model</dt><dd>${o.model}</dd><dt>First joint pilot</dt><dd>${o.pilot}</dd></dl></article>`).join('')+`<div class="nx"><h4>Next steps</h4><ol><li>Confirm shared customer needs and value proposition.</li><li>Agree ownership, costs, commercial terms and pilot metrics.</li><li>Prepare a joint pilot proposal and review it together.</li></ol><div class="row"><a class="btn dark" id="a-go" href="contact.html#partnership-audit">Discuss partnership</a><button class="btn" id="a-copy">Copy report</button><button class="btn" id="a-edit">Edit answers</button></div><p class="small" id="a-note" role="status"></p></div>`;
  $('#audit-input').hidden=true;out.hidden=false;const see=n=>{$('#audit').scrollIntoView();n.focus({preventScroll:true})};see(out.querySelector('h3'));
  $('#a-copy').onclick=()=>copy(report,$('#a-note'));$('#a-go').onclick=()=>{keep.set('hp-company',company);keep.set('hp-message',report)};
  $('#a-edit').onclick=()=>{out.hidden=true;$('#audit-input').hidden=false;see(form.company)};
};

/* subscription request: chosen services go to the contact form */
if($('#calc')){const c=$('#calc'),on=()=>[...c.querySelectorAll(':checked')].map(x=>x.value),draw=()=>{$('#mods').innerHTML=(on().length?on():['No services selected yet']).map(x=>`<li>${x}</li>`).join('')};
  c.oninput=draw;draw();c.onsubmit=e=>{e.preventDefault();keep.set('hp-message',`I would like a subscription proposal.\nSelected services: ${on().join(', ')||'not decided yet'}.`);location.href='contact.html#subscription'}}

/* consultation request: sent through Web3Forms; if that fails, the visitor can send the same text from their own mail app */
if($('#lead')){const l=$('#lead'),slug=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,'-');
  const choose=()=>{const o=[...l.interest.options].find(o=>o.value&&slug(o.value)==location.hash.slice(1));if(o)l.interest.value=o.value};choose();addEventListener('hashchange',choose);
  const m=keep.take('hp-message'),co=keep.take('hp-company');if(m)l.message.value=m;if(co)l.company.value=co;
  const status=$('#lead-status'),send=l.querySelector('button'),v=k=>l.elements[k].value.trim(),
    swap=id=>{l.parentElement.hidden=true;$(id).hidden=false;$(id+' h3').focus()};
  const byMail=subject=>{const text=`Name: ${v('name')}\nEmail: ${v('email')}\n${v('company')?`Company: ${v('company')}\n`:''}${v('interest')?`Interested in: ${v('interest')}\n`:''}\n${v('message')}`;
    $('#lead-text').value=text;$('#lead-mail').href=`mailto:${MAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`;swap('#lead-done')};
  const sent=()=>{$('#lead-to').textContent=v('email');swap('#lead-sent');l.reset()};
  l.onsubmit=async e=>{e.preventDefault();if(send.disabled)return;
    if(l.elements.website.value)return sent();
    const subject='Consultation request'+(v('company')?' from '+v('company'):'');
    send.disabled=true;status.textContent='Sending your request…';
    try{if(!l.dataset.key)throw 0;
      const body={access_key:l.dataset.key,subject,from_name:'harashyn.com',name:v('name'),email:v('email'),company:v('company')||'-',interest:v('interest')||'-',message:v('message')};
      const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(body),signal:AbortSignal.timeout(20000)}),d=await r.json();
      if(!r.ok||!d.success)throw 0;sent()}
    catch{byMail(subject)}
    finally{send.disabled=false;status.textContent=''}};
  $('#lead-copy').onclick=()=>copy($('#lead-text').value,$('#lead-note'));$('#lead-edit').onclick=()=>{$('#lead-done').hidden=true;l.parentElement.hidden=false;l.elements.name.focus()}}

/* Google Analytics and PostHog: visitors in Europe are asked first, others can turn it off on the Legal page; only the live domain is counted */
const {ga:GA,ph:PH,phHost}=document.body.dataset;
if(GA||PH){
  const KEY='hp-analytics',gpc=navigator.globalPrivacyControl,store={get(){try{return localStorage.getItem(KEY)}catch{return null}},set(v){try{localStorage.setItem(KEY,v)}catch{}}};
  const zone=Intl.DateTimeFormat().resolvedOptions().timeZone||'',ask=!zone||/^(Europe\/|Arctic\/|UTC|Etc\/|GMT|Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe|Faeroe)|Asia\/(Nicosia|Famagusta)|Africa\/Ceuta|Indian\/(Reunion|Mayotte)|America\/(Cayenne|Guadeloupe|Martinique))/.test(zone);
  const live=/(^|\.)harashyn\.com$/.test(location.hostname);let on=false;
  const add=(src,done)=>{const t=document.createElement('script');t.async=true;t.src=src;if(done)t.onload=done;document.head.append(t)};
  const posthogOn=()=>add(`https://${phHost}-assets.i.posthog.com/static/array.js`,()=>posthog.init(PH,{api_host:`https://${phHost}.i.posthog.com`,defaults:'2026-08-30',person_profiles:'identified_only',disable_session_recording:true,disable_surveys:true,capture_exceptions:false,autocapture:{dom_event_allowlist:['click'],element_allowlist:['a','button']},loaded:p=>{if(!allowed())p.opt_out_capturing();else if(p.has_opted_out_capturing())p.opt_in_capturing()}}));
  const start=()=>{window['ga-disable-'+GA]=false;if(window.posthog&&posthog.has_opted_out_capturing&&posthog.has_opted_out_capturing())posthog.opt_in_capturing();if(on||!live)return;on=true;
    if(PH)posthogOn();if(!GA)return;
    window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
    gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
    gtag('js',new Date());gtag('config',GA,{allow_google_signals:false,allow_ad_personalization_signals:false});
    add('https://www.googletagmanager.com/gtag/js?id='+GA)};
  const stop=()=>{window['ga-disable-'+GA]=true;if(window.posthog&&posthog.opt_out_capturing)posthog.opt_out_capturing();try{Object.keys(localStorage).filter(k=>k.startsWith('ph_')).forEach(k=>localStorage.removeItem(k))}catch{}document.cookie.split('; ').map(c=>c.split('=')[0]).filter(n=>/^(_ga(_|$)|ph_)/.test(n)).forEach(n=>['','; domain=.harashyn.com'].forEach(d=>document.cookie=n+'=; path=/; max-age=0'+d))};
  const bot='cookiebot' in document.body.dataset;
  const allowed=()=>{if(bot)return !!(window.Cookiebot&&Cookiebot.consent&&Cookiebot.consent.statistics);const c=store.get();return c?c=='yes':!ask&&!gpc};
  const note=()=>{const n=$('#ga-note');if(n)n.textContent=allowed()?'Analytics is on in this browser.':'Analytics is off in this browser.'};
  const choose=v=>{store.set(v);v=='yes'?start():stop();const b=$('.ask-ga');if(b)b.remove();note()};
  $$('[data-ga-set]').forEach(b=>b.onclick=()=>choose(b.dataset.gaSet));note();
  if(bot){ /* Cookiebot asks and remembers; nothing is counted until it reports consent to statistics */
    const sync=()=>{allowed()?start():stop();note()};
    ['ConsentReady','Accept','Decline'].forEach(e=>addEventListener('CookiebotOn'+e,sync));if(window.Cookiebot&&(Cookiebot.consented||Cookiebot.declined))sync();
    $$('[data-cookie-settings]').forEach(b=>b.onclick=()=>{if(window.Cookiebot&&Cookiebot.renew)Cookiebot.renew();else $('#ga-note').textContent='The cookie window did not load. A content blocker may have stopped it. Analytics is off.'})}
  else if(allowed())start();
  else if(!store.get()&&!gpc){
    document.body.insertAdjacentHTML('beforeend','<section class="ask-ga" aria-label="Analytics cookies"><p>May we use analytics cookies to see how this website is used? <a href="legal.html#cookies">Cookie Notice</a></p><div><button class="btn" data-v="yes">Allow</button><button class="btn" data-v="no">Decline</button></div></section>');
    $$('.ask-ga button').forEach(b=>b.onclick=()=>choose(b.dataset.v))}
}

/* Sentry: nothing is loaded or sent until an error happens in our own scripts; then the library is fetched and reports it */
const DSN=document.body.dataset.sentry;
if(DSN&&/(^|\.)harashyn\.com$/.test(location.hostname)){
  let lib,n=0;const ours=s=>String(s||'').includes(location.origin);
  const load=()=>lib=lib||new Promise((ok,no)=>{const t=document.createElement('script');t.src='https://browser.sentry-cdn.com/11.30.0/bundle.min.js';t.integrity='sha384-ROyaPPtQdDprb0gT8ICw+C29QE0AlkGQsI23WU9s1DP7hTusWkOJjpF07+r+uR59';t.crossOrigin='anonymous';t.onerror=no;
    t.onload=()=>{Sentry.init({dsn:DSN,defaultIntegrations:false,integrations:[Sentry.linkedErrorsIntegration(),Sentry.dedupeIntegration()],dataCollection:{userInfo:false,cookies:false,httpHeaders:false,httpBodies:[],urlQueryParams:false},beforeSend(e){e.request={url:location.origin+location.pathname};e.tags={...e.tags,browser_agent:navigator.userAgent.slice(0,190)};return e}});ok()};document.head.append(t)});
  const report=e=>{if(!e||n++>=5)return;load().then(()=>Sentry.captureException(e)).catch(()=>{})};
  addEventListener('error',e=>{if(e.error&&(ours(e.filename)||ours(e.error.stack)))report(e.error)});
  addEventListener('unhandledrejection',e=>{if(e.reason instanceof Error&&ours(e.reason.stack))report(e.reason)});
}
}
