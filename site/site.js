
(function(){
function hdr(){var h=document.querySelector('header.site');if(h)document.documentElement.style.setProperty('--hdr',h.offsetHeight+'px')}hdr();addEventListener('resize',hdr);addEventListener('load',hdr);

var L=[].slice.call(document.querySelectorAll('[data-px]'));var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function px(){var y=scrollY;L.forEach(function(e){e.style.transform='translate3d(0,'+(y*parseFloat(e.dataset.px))+'px,0)'})}
if(!rm){addEventListener('scroll',function(){requestAnimationFrame(px)},{passive:true});px()}
var t=document.querySelector('.mtog'),n=document.querySelector('nav.main');if(t)t.onclick=function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)};
/* docked header shows the short company name */
var hd=document.querySelector('header.site');
function brand(){
if(!hd)return;var b=hd.querySelector('.brand'),f=b&&b.querySelector('.bfull'),s=b&&b.querySelector('.bshort');
if(f&&s){b.style.width=(scrollY>40?s.offsetWidth:f.offsetWidth)+'px'}
hd.classList.toggle('shrink',scrollY>40)}
if(hd){addEventListener('scroll',brand,{passive:true});brand();addEventListener('resize',brand);addEventListener('load',brand);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(brand)}
/* on a phone the menu is a panel: close it once a link is tapped, so it cannot hang over the next page or jump while the page scrolls */
if(n)n.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a')){n.classList.remove('open');if(t)t.setAttribute('aria-expanded','false')}});
/* one panel open at a time. The closed panel collapses while the new one expands, so the move reverses smoothly. */
function openFold(id,scroll){var nx=document.getElementById(id);if(!nx)return;
document.querySelectorAll('.fold').forEach(function(f){if(f!==nx)f.classList.remove('open')});
nx.classList.add('open');nx.querySelectorAll('.rv').forEach(function(e){e.classList.add('in')});
/* scroll after the panels have resized, so the opened panel lands under the top nav line */
if(scroll){var go=function(){var y=nx.getBoundingClientRect().top+scrollY-64;window.scrollTo({top:y<0?0:y,behavior:rm?'auto':'smooth'})};
setTimeout(go,rm?0:480);
if(!rm)setTimeout(function(){var y=nx.getBoundingClientRect().top+scrollY-64;document.documentElement.scrollTop=y<0?0:y},1000)}}
function closeFold(f){if(!f)return;f.classList.remove('open');var s=document.getElementById('start');if(s)s.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});history.replaceState(null,'','#start')}
document.querySelectorAll('[data-open]').forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();var id=b.dataset.open,t=document.getElementById(id);if(t&&t.classList.contains('open')){closeFold(t);return}openFold(id,true);history.replaceState(null,'','#'+id)})});
document.querySelectorAll('[data-close]').forEach(function(b){b.addEventListener('click',function(){closeFold(document.getElementById(b.dataset.close))})});
if(location.hash){var h=document.getElementById(location.hash.slice(1));if(h&&h.classList.contains('fold'))openFold(h.id,true)}
if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.fig,.take,.tldr,.way,.chap,.video,.pcard').forEach(function(e){e.classList.add('rv');io.observe(e)})}
document.querySelectorAll('form.interest').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();
var lines=[].slice.call(f.elements).filter(function(e){return e.name}).map(function(e){return e.name+': '+e.value});
var box=f.querySelector('.sent');box.querySelector('pre').textContent='Subject: '+f.dataset.subject+'\n\n'+lines.join('\n');box.classList.add('on')})});
})();
