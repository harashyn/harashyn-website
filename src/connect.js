/* Counts the links of /connect: Google Analytics gets an event connect_<id>, PostHog gets connect_click with the id. Only after consent to analytics */
document.addEventListener('click',e=>{
  const a=e.target.closest('[data-link]');if(!a)return;
  try{if(!CookieConsent.acceptedCategory('analytics'))return}catch{return}
  const link=a.dataset.link,url=a.href.split('?')[0];
  gtag('event','connect_'+link,{link_id:link,link_url:url,transport_type:'beacon'});
  if(window.posthog&&posthog.__loaded)posthog.capture('connect_click',{link,url},{transport:'sendBeacon'});
});
