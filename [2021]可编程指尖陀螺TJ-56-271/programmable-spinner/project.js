var lb=document.getElementById('lb'),lbi=document.getElementById('lbi'),lbc=document.getElementById('lbc');
document.querySelectorAll('.photos img').forEach(function(img){
  img.addEventListener('click',function(){
    lbi.src=img.src;
    var c=img.parentElement.querySelector('.cap'); lbc.textContent=c?c.textContent:img.alt;
    lb.classList.add('on');
  });
});
document.getElementById('lbx').onclick=function(){lb.classList.remove('on');};
lb.onclick=function(e){if(e.target===lb)lb.classList.remove('on');};
document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('on');});
var v=document.getElementById('v'); if(v) v.addEventListener('play',function(){document.getElementById('vid').classList.add('playing');});
