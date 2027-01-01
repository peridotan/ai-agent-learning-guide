const ids=Array.from(document.querySelectorAll("article"),a=>a.id);
const index=JSON.parse(document.querySelector('#search-index').textContent);
const selector=document.querySelector("#topic-select");
const form=document.querySelector("#search-form"),query=document.querySelector("#query");
const views=[...document.querySelectorAll('[data-view]')];
function updateHeader(){document.documentElement.style.setProperty('--header-height',document.querySelector('header').offsetHeight+'px')}
updateHeader();window.addEventListener('resize',updateHeader);
if('ResizeObserver' in window)new ResizeObserver(updateHeader).observe(document.querySelector('header'));
function showSearch(q){
 query.value=q;const container=document.querySelector('#results');container.replaceChildren();
 const results=SearchCore.find(index,q);
 document.querySelector('#result-count').textContent=q.trim()?(results.length?results.length+'件の教材が見つかりました。':'該当する教材がありません。別の用語でお試しください。'):'キーワードを入力してください。例：MCP、認可、リスク、09-04';
 for(const x of results){
  const li=document.createElement('li'),a=document.createElement('a'),p=document.createElement('p'),small=document.createElement('small');
  a.href='#'+x.id;a.textContent=x.id+' '+x.title;p.textContent=x.goal;small.textContent=x.part+' ／ '+x.level;
  li.append(small,a,p);container.append(li);
 }
}
function route(){
 const r=SearchCore.route(location.hash,ids);
 if(r.view==='keep')return;
 views.forEach(x=>x.hidden=x.dataset.view!==r.view||(r.view==='lesson'&&x.id!==r.id));
 document.querySelectorAll('.topicnav a').forEach(a=>{
  if(r.view==='lesson'&&a.dataset.topic===r.id){a.setAttribute('aria-current','page');a.closest('details').open=true}
  else a.removeAttribute('aria-current');
 });
 selector.value=r.view==='lesson'?r.id:'';
 document.querySelectorAll('[data-nav]').forEach(a=>{if(a.dataset.nav===r.view)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
 if(r.view==='search')showSearch(r.q);
 else query.value='';
 const heading=document.querySelector('[data-view]:not([hidden]) h1');
 document.title=heading.textContent+' | AI Agent Learning Guide';
 const anchor=r.anchor&&r.anchor!==r.id?document.getElementById(r.anchor):null;
 if(anchor&&!anchor.closest('[hidden]')){if(!anchor.hasAttribute('tabindex'))anchor.setAttribute('tabindex','-1');anchor.focus({preventScroll:true});anchor.scrollIntoView();}
 else {heading.focus({preventScroll:true});window.scrollTo(0,0)}
}
selector.addEventListener('change',()=>{if(selector.value)location.hash=selector.value});
form.addEventListener('submit',e=>{
 e.preventDefault();const hash='search?q='+encodeURIComponent(query.value.trim());
 if(location.hash==='#'+hash)route();else location.hash=hash;
});
document.querySelector('.skip').addEventListener('click',e=>{e.preventDefault();const main=document.querySelector('#main');main.focus({preventScroll:true});main.scrollIntoView();});
window.addEventListener('hashchange',route);
route();
