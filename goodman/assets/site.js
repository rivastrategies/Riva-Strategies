const toggle=document.querySelector('.menu-toggle');
const nav=document.querySelector('#primary-nav');
if(toggle&&nav){
 toggle.addEventListener('click',()=>{const open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){toggle.setAttribute('aria-expanded','false');nav.classList.remove('open');toggle.focus();}});
}

// Leave both constants empty until a verified delivery URL is configured for this preview.
// Parts Inquiry Only posts to PARTS_FORM_ENDPOINT. Every other inquiry posts to SUPPORT_FORM_ENDPOINT.
const SUPPORT_FORM_ENDPOINT="";
const PARTS_FORM_ENDPOINT="";

const form=document.querySelector('#service-form');
if(form){
 const selected=new URLSearchParams(location.search).get('service');
 if(selected&&[...form.elements.service.options].some(o=>o.value===selected))form.elements.service.value=selected;
 const status=document.querySelector('#form-status');
 const pendingText=document.querySelector('#form-pending-message').textContent.trim();
 const button=form.querySelector('button[type="submit"]');
 const buttonLabel=button.innerHTML;
 form.addEventListener('submit',async e=>{
  e.preventDefault();
  if(!form.reportValidity())return;
  status.hidden=false;
  status.className='form-status';
  status.textContent='';
  const data=Object.fromEntries(new FormData(form));
  const inquiry=form.elements.service.value;
  const inquiryLabel=form.elements.service.selectedOptions[0].textContent.trim();
  const parts=inquiry==='parts-inquiry';
  const endpoint=(parts?PARTS_FORM_ENDPOINT:SUPPORT_FORM_ENDPOINT).trim();
  if(!endpoint){
   status.classList.add('error');
   status.textContent=pendingText;
   return;
  }
  const email=data.email.trim();
  const payload={
   name:data.name.trim(),
   company:(data.company||'').trim(),
   email,
   _replyto:email,
   reply_to:email,
   phone:(data.phone||'').trim(),
   location:data.location.trim(),
   inquiry_type:inquiry,
   inquiry_label:inquiryLabel,
   details:data.details.trim(),
   _subject:(parts?'Parts inquiry':'Service request')+' — '+inquiryLabel
  };
  button.disabled=true;
  button.textContent='Sending…';
  try{
   const response=await fetch(endpoint,{
    method:'POST',
    headers:{'Content-Type':'application/json','Accept':'application/json'},
    body:JSON.stringify(payload)
   });
   if(response.ok){
    status.classList.add('success');
    status.textContent=parts
     ?'Your parts inquiry was received. GEI will reply to the email address you entered.'
     :'Your service request was received. GEI will reply to the email address you entered.';
    form.reset();
    if(selected&&[...form.elements.service.options].some(o=>o.value===selected))form.elements.service.value=selected;
   }else{
    status.classList.add('error');
    const desk=parts?'parts@goodmanenvironmental.com':'support@goodmanenvironmental.com';
    status.textContent='The request was not accepted (HTTP '+response.status+'). Nothing was confirmed as delivered. Please email '+desk+' directly.';
   }
  }catch{
   status.classList.add('error');
   status.textContent='The request could not be delivered. Please email support@goodmanenvironmental.com, or parts@goodmanenvironmental.com for a parts-only inquiry.';
  }finally{
   button.disabled=false;
   button.innerHTML=buttonLabel;
  }
 });
}
