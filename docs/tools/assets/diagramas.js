const m=document.getElementById('modal'),mc=document.getElementById('mc');
document.querySelectorAll('.zoom').forEach(b=>b.onclick=()=>{mc.innerHTML=document.getElementById('fig-'+b.dataset.z).innerHTML;m.classList.add('on')});
document.getElementById('cl').onclick=()=>m.classList.remove('on');
document.addEventListener('keydown',e=>{if(e.key==='Escape')m.classList.remove('on')});
