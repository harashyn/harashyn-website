/* Cookie consent for harashyn.com on vanilla-cookieconsent (vendor.js). Loaded with defer; its styles load from here, so the page never waits for them.
   Nothing optional is requested, sent or stored until the visitor allows its category. */
(()=>{
const {ga:GA,ph:PH,phHost}=document.body.dataset,CC=CookieConsent,gpc=!!navigator.globalPrivacyControl;
/* Change this number when a category, a service or a purpose changes: every visitor is asked again */
const REVISION=1;
/* Only the live domain is counted: staging and local copies send nothing to analytics */
const live=/(^|\.)harashyn\.com$/.test(location.hostname);
const add=(src,done)=>{const t=document.createElement('script');t.async=true;t.src=src;if(done)t.onload=done;document.head.append(t)};
const drop=(s,re)=>{try{Object.keys(s).filter(k=>re.test(k)).forEach(k=>s.removeItem(k))}catch{}};

/* Google Consent Mode v2: denied by default. The Google script itself is requested only after consent to analytics */
window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){dataLayer.push(arguments)};
/* No advertising service is connected, so the ad signals stay denied whatever the visitor allows: otherwise Google Analytics also calls doubleclick.net. Turn on together with a real marketing service */
const ADS=false;
const signals=()=>{const g=c=>CC.acceptedCategory(c)?'granted':'denied',m=ADS?g('marketing'):'denied',f=g('functional');return {analytics_storage:g('analytics'),ad_storage:m,ad_user_data:m,ad_personalization:m,functionality_storage:f,personalization_storage:f}};
gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',functionality_storage:'denied',personalization_storage:'denied',security_storage:'granted'});

let loaded=false,counting=false;
const phOpts={api_host:`https://${phHost}.i.posthog.com`,defaults:'2026-08-30',person_profiles:'identified_only',disable_session_recording:true,disable_surveys:true,capture_exceptions:false,autocapture:{dom_event_allowlist:['click'],element_allowlist:['a','button']},loaded:p=>{if(!counting)p.opt_out_capturing()}};
function start(){
  if(counting||!live)return;counting=true;window['ga-disable-'+GA]=false;
  if(loaded){if(window.posthog&&posthog.__loaded){posthog.set_config({disable_persistence:false});posthog.opt_in_capturing({captureEventName:false})}return}
  loaded=true;
  if(GA){gtag('js',new Date());gtag('config',GA,{allow_google_signals:false,allow_ad_personalization_signals:false});add('https://www.googletagmanager.com/gtag/js?id='+GA)}
  if(PH){drop(localStorage,/^__ph_opt_in_out_/);add(`https://${phHost}-assets.i.posthog.com/static/array.js`,()=>posthog.init(PH,phOpts))}
}
function stop(){
  counting=false;window['ga-disable-'+GA]=true;
  if(window.posthog&&posthog.__loaded){posthog.opt_out_capturing();posthog.set_config({disable_persistence:true})}
  drop(localStorage,/^ph_/);drop(sessionStorage,/^ph_/);
  document.cookie.split('; ').map(c=>c.split('=')[0]).filter(n=>/^(_ga(_|$)|ph_)/.test(n)).forEach(n=>['','; domain=.harashyn.com'].forEach(d=>document.cookie=n+'=; path=/; max-age=0'+d));
}
/* Services by category. Marketing and functional have none today: load a new one here, after consent, and raise REVISION */
function apply(){gtag('consent','update',signals());CC.acceptedCategory('analytics')?start():stop();note()}
const remember=()=>{CC.setCookieData({value:{gpc},mode:'update'});apply()};
const note=()=>{const n=document.getElementById('consent-note');if(n)n.textContent=(CC.acceptedCategory('analytics')?'Analytics is on in this browser.':'Analytics is off in this browser.')+(gpc?' Your browser sends a Global Privacy Control signal.':'')};

const signal={en:'Your browser sends a Global Privacy Control signal, so everything optional is off unless you turn it on here.',ru:'Ваш браузер передаёт сигнал Global Privacy Control, поэтому всё необязательное выключено, пока вы не включите это здесь.'};
const cat=(title,description,linkedCategory)=>({title,description,linkedCategory});
const text=(l,t)=>({
  consentModal:{title:t.title,description:`${t.text} <a class="cc__link" href="legal.html#cookies">${t.policy}</a>`,acceptAllBtn:t.yes||t.accept,acceptNecessaryBtn:t.no||t.reject,showPreferencesBtn:t.prefs},
  preferencesModal:{title:t.dialog,acceptAllBtn:t.accept,acceptNecessaryBtn:t.reject,savePreferencesBtn:t.save,closeIconLabel:t.close,
    sections:[...(gpc?[{description:signal[l]}]:[]),cat(t.c[0],t.c[1],'necessary'),cat(t.c[2],t.c[3],'analytics'),cat(t.c[4],t.c[5],'marketing'),cat(t.c[6],t.c[7],'functional'),
      {description:`<a class="cc__link" href="legal.html#cookies">${t.policy}</a> · <a class="cc__link" href="legal.html#privacy">${t.privacy}</a>`}]}});
const translations={
  en:text('en',{title:'Your privacy matters',text:'We use cookies to improve your experience, understand website usage, and support relevant marketing. You can accept, reject, or manage your preferences.',accept:'Accept all',reject:'Reject all',prefs:'Preferences',save:'Save preferences',close:'Close',dialog:'Cookie preferences',policy:'Cookie Policy',privacy:'Privacy Policy',
    c:['Essential','Required for core website functionality and security. Always enabled.','Analytics','Website performance, visitor behavior and conversion measurement. Google Analytics and PostHog.','Marketing','Advertising, remarketing and campaign attribution. Not used on this website today.','Functional','Optional functionality and third-party integrations. Not used on this website today.']}),
  ru:text('ru',{title:'Ваша приватность важна',text:'Мы используем cookies, чтобы улучшать сайт, понимать, как им пользуются, и показывать уместный маркетинг. Вы можете принять их, отклонить или настроить.',accept:'Принять все',reject:'Отклонить все',yes:'Принять',no:'Отклонить', /* shorter in the banner, to fit a phone */
    prefs:'Настройки',save:'Сохранить выбор',close:'Закрыть',dialog:'Настройки cookies',policy:'О cookies',privacy:'Приватность',
    c:['Необходимые','Нужны для работы и безопасности сайта. Всегда включены.','Аналитика','Работа сайта, поведение посетителей и измерение конверсий. Google Analytics и PostHog.','Маркетинг','Реклама, ремаркетинг и оценка кампаний. Сейчас на сайте не используется.','Функциональные','Дополнительные функции и сторонние сервисы. Сейчас на сайте не используются.']})};

/* The page stays usable while the banner is open, so it must not claim to be modal. Category texts start open. Clicks here are never counted */
function ready({modalName,modal}){
  modal.classList.add('ph-no-capture');
  if(modalName==='consentModal'){modal.removeAttribute('aria-modal');setTimeout(wait)}
  else modal.querySelectorAll('.pm__section-title[aria-expanded=false]').forEach(b=>b.click());
  setTimeout(()=>{const m=document.getElementById('cc-main');if(m)m.lang=pick()});
}
/* On a small screen the banner could cover the main buttons of the page: then it waits until they are scrolled away */
function wait(){
  const main=document.getElementById('cc-main'),cm=main&&main.querySelector('.cm');if(!cm)return;
  const first=[...document.querySelectorAll('main section:first-of-type .btn')],covers=()=>{const q=cm.getBoundingClientRect(),top=innerHeight-q.height-24;return first.some(b=>{const r=b.getBoundingClientRect();return r.width&&r.bottom>top&&r.top<innerHeight&&r.right>q.left&&r.left<q.right})};
  const check=()=>{const c=covers();main.classList.toggle('cm-wait',c);if(!c){removeEventListener('scroll',check);removeEventListener('resize',check)}};
  addEventListener('scroll',check,{passive:true});addEventListener('resize',check);check();
}
const pick=()=>/^ru\b/i.test(navigator.language||'')?'ru':'en';

const css=document.createElement('link');css.rel='stylesheet';css.href=document.currentScript.src.replace('consent.js','consent.css');
let begun=false;
css.onload=css.onerror=()=>{if(begun)return;begun=true;run()};document.head.append(css);

async function run(){
  /* The previous banner kept its answer here. A refusal still counts, an old "yes" is asked again because the categories are new */
  let old;try{old=localStorage.getItem('hp-analytics');localStorage.removeItem('hp-analytics')}catch{}
  /* Global Privacy Control switched on after an earlier yes: the signal wins until the visitor chooses again */
  if(gpc)try{const c=JSON.parse(localStorage.getItem('hp_consent'));if(c&&!(c.data||{}).gpc&&c.categories.length>1)localStorage.removeItem('hp_consent')}catch{}
  await CC.run({
    mode:'opt-in',revision:REVISION,autoShow:!gpc&&old!=='no',disablePageInteraction:false,manageScriptTags:false,
    cookie:{name:'hp_consent',useLocalStorage:true,expiresAfterDays:182},
    guiOptions:{consentModal:{layout:'box inline',position:'bottom right',equalWeightButtons:true,flipButtons:false},preferencesModal:{layout:'box',equalWeightButtons:true,flipButtons:false}},
    categories:{necessary:{enabled:true,readOnly:true},analytics:{},marketing:{},functional:{}},
    language:{default:'en',autoDetect:'browser',translations},
    onModalReady:ready,onFirstConsent:remember,onConsent:apply,onChange:remember});
  if(old==='no'&&!CC.validConsent())CC.acceptCategory([]);
  if(!CC.validConsent())stop();
  note();
}
document.addEventListener('click',e=>{const a=e.target.closest('[data-cookie-settings]');if(!a)return;e.preventDefault();if(begun)CC.showPreferences()});
})();
