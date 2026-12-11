/* Newsletter, application and referral forms */
(()=>{
const cfg=window.RIA_CONFIG||{};
const $=id=>document.getElementById(id);
const first=s=>s.trim().split(/\s+/)[0];

/* Send a submission to the Google Apps Script web app. The response is opaque (no-cors), so a network error is the only failure we can see. */
const send=async data=>{
  if(!cfg.sheetUrl){console.warn('RIA: sheetUrl is not set in assets/config.js, submission not saved',data);return}
  data.page=location.pathname;
  await fetch(cfg.sheetUrl,{method:'POST',mode:'no-cors',body:new URLSearchParams(data)});
};
const busy=(form,on)=>{const b=form.querySelector('button[type=submit]');if(b)b.disabled=on};
const show=(el,msg)=>{el.textContent=msg;el.classList.add('on')};
const fail=form=>{const e=form.querySelector('.err');if(e)show(e,'Something went wrong sending this. Please check your connection and try again.')};
const clearMsgs=form=>form.querySelectorAll('.ok,.err').forEach(m=>m.classList.remove('on'));
const bot=form=>{const h=form.querySelector('.hp input');return h&&h.value};

/* Newsletter: beehiiv embed when configured, otherwise our own form saving to the sheet */
const slot=$('beehiivSlot'),sf=$('subForm');
if(slot&&sf&&cfg.beehiivEmbed&&cfg.beehiivEmbed.trim()){
  slot.append(document.createRange().createContextualFragment(cfg.beehiivEmbed));
  sf.hidden=true;slot.hidden=false;
}
if(sf){
  const sn=$('subName'),se=$('subEmail'),so=$('subOk');
  sf.addEventListener('submit',async e=>{
    e.preventDefault();clearMsgs(sf);
    if(!sn.value.trim()){sn.focus();return}
    if(!/^\S+@\S+\.\S+$/.test(se.value.trim())){se.focus();return}
    if(bot(sf))return;
    busy(sf,true);
    try{await send({type:'Subscriber',name:sn.value.trim(),email:se.value.trim()});show(so,'Welcome, '+first(sn.value)+'. The next issue lands in your inbox.');sf.reset()}
    catch(_){fail(sf)}
    busy(sf,false);
  });
}

/* Topic chips on the application */
const ch=$('chips');
if(ch)ch.addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true')});
const resetChips=()=>ch&&ch.querySelectorAll('.chip').forEach(b=>b.setAttribute('aria-pressed','false'));
const val=id=>{const el=$(id);return el?el.value.trim():''};
const phoneOk=v=>v.replace(/\D/g,'').length>=7;

/* Apply to be featured (with optional referral) */
const ff=$('featForm');
if(ff)ff.addEventListener('submit',async e=>{
  e.preventDefault();clearMsgs(ff);
  for(const id of ['fName','fProp'])if(!val(id)){$(id).focus();return}
  if(!phoneOk(val('fPhone'))){$('fPhone').focus();return}
  if(bot(ff))return;
  const topics=ch?[...ch.querySelectorAll('.chip[aria-pressed=true]')].map(b=>b.textContent).join(', '):'';
  busy(ff,true);
  try{
    await send({type:'Application',name:val('fName'),role:val('fRole'),property:val('fProp'),rooms:val('fRooms'),phone:val('fPhone'),email:val('fEmail'),location:val('fCity'),instagram:val('fIg'),topics,notes:val('fPain'),
      ref_name:val('rName'),ref_phone:val('rPhone'),ref_email:val('rEmail')});
    show($('featOk'),'Thank you, '+first(val('fName'))+'. We read every application and will reach out about featuring '+val('fProp')+'.');
    ff.reset();resetChips();
  }catch(_){fail(ff)}
  busy(ff,false);
});

/* Recommend an owner (standalone referral page) */
const rf=$('refForm');
if(rf)rf.addEventListener('submit',async e=>{
  e.preventDefault();clearMsgs(rf);
  if(!val('rfName')){$('rfName').focus();return}
  if(!phoneOk(val('rfPhone'))&&!/@/.test(val('rfEmail'))){$('rfPhone').focus();return}
  if(!val('yName')){$('yName').focus();return}
  if(bot(rf))return;
  busy(rf,true);
  try{
    await send({type:'Referral',name:val('rfName'),property:val('rfProp'),phone:val('rfPhone'),email:val('rfEmail'),location:val('rfCity'),instagram:val('rfIg'),notes:val('rfWhy'),
      referrer_name:val('yName'),referrer_email:val('yEmail'),referrer_phone:val('yPhone')});
    show($('refOk'),'Thank you, '+first(val('yName'))+'. We will reach out to '+first(val('rfName'))+' and mention you sent them.');
    rf.reset();
  }catch(_){fail(rf)}
  busy(rf,false);
});
})();
