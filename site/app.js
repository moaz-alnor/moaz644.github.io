'use strict';
const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
function closeMenu() { navigation.classList.remove('open'); menuButton.setAttribute('aria-expanded','false'); }
menuButton.addEventListener('click', () => { const open = menuButton.getAttribute('aria-expanded') !== 'true'; menuButton.setAttribute('aria-expanded',String(open)); navigation.classList.toggle('open',open); });
navigation.querySelectorAll('a').forEach(link => link.addEventListener('click',closeMenu));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&navigation.classList.contains('open')){closeMenu();menuButton.focus();}});
document.addEventListener('click',e=>{if(!e.target.closest('.site-header'))closeMenu();});
document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{
  document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  let count=0; document.querySelectorAll('.project-card').forEach(card=>{const show=button.dataset.filter==='all'||card.dataset.category.split(' ').includes(button.dataset.filter);card.hidden=!show;if(show)count++;});
  document.querySelector('#project-count').textContent=count+' project'+(count===1?'':'s');
}));
const featured={
  'robotic-arm':{image:'robotic-arm.jpg',title:'Articulated robotic arm',caption:'Joint layout · Mechanical assembly',alt:'Red articulated robotic arm CAD assembly'},
  'fixed-wing-uav':{image:'fixed-wing-uav.jpg',title:'Fixed-wing UAV',caption:'Surface geometry · Component integration',alt:'Fixed-wing UAV CAD assembly with red and silver surfaces'},
  'quadcopter':{image:'truss-quadcopter.jpg',title:'Truss-frame quadcopter',caption:'Structural layout · Electronics packaging',alt:'Quadcopter CAD model with truss arms and central housing'}
};
document.querySelectorAll('[data-hero]').forEach(button=>button.addEventListener('click',()=>{
  const key=button.dataset.hero, project=featured[key];
  document.querySelectorAll('[data-hero]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  const img=document.querySelector('#hero-image');img.src='assets/'+project.image;img.alt=project.alt;
  document.querySelector('#hero-title').textContent=project.title;document.querySelector('#hero-caption').textContent=project.caption;
  const link=document.querySelector('#hero-project-link');link.href=key+'.html';link.setAttribute('aria-label','Explore the '+project.title+' project');
}));
const copyButton=document.querySelector('#copy-email');
if(copyButton)copyButton.addEventListener('click',async()=>{
  const status=document.querySelector('.copy-status');
  try{await navigator.clipboard.writeText('abdelgadermoaz@gmail.com');status.textContent='Email copied';}
  catch{status.textContent='Select the email address above to copy it.';}
});
const dialog=document.querySelector('.image-dialog');
document.querySelectorAll('[data-zoom]').forEach(button=>button.addEventListener('click',()=>{
  const image=dialog.querySelector('img');image.src=button.dataset.zoom;image.alt=button.querySelector('img').alt;
  dialog.querySelector('.dialog-caption').textContent=button.dataset.caption;dialog.showModal();
}));
dialog.querySelector('.close-dialog').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
