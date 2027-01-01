const SearchCore=(()=>{
 const norm=s=>String(s??'').normalize('NFKC').toLowerCase().trim();
 const tokens=s=>norm(s).split(/\s+/).filter(Boolean);
 function find(index,q){
   const ts=tokens(q);if(!ts.length)return [];
   return index.map(x=>{
     const fields=[norm(x.id+' '+x.title),norm(x.aliases||''),norm(x.goal),norm(x.text)];
     let score=0;
     for(const t of ts){const i=fields.findIndex(f=>f.includes(t));if(i<0)return null;score+=[12,8,5,1][i]}
     return {...x,score};
   }).filter(Boolean).sort((a,b)=>b.score-a.score||a.id.localeCompare(b.id));
 }
 function route(hash,ids){
   const h=String(hash||'').replace(/^#/,'');
   if(!h||h==='toc')return {view:'toc'};
   if(h==='main')return {view:'keep'};
   if(h==='glossary')return {view:'glossary'};
   if(h==='search'||h.startsWith('search?'))return {view:'search',q:new URLSearchParams(h.split('?').slice(1).join('?')).get('q')||''};
   const id=ids.find(id=>h===id||h.startsWith(id+'-'));
   return id?{view:'lesson',id,anchor:h}: {view:'toc'};
 }
 return {norm,find,route};
})();
if(typeof module!=='undefined')module.exports=SearchCore;
