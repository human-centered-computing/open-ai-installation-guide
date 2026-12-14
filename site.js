"use strict";
const cards=document.querySelector("#cards"), count=document.querySelector("#count");
const profile=document.querySelector("#profile"), query=document.querySelector("#query");
const labels={cpu:"Docker / CPU",mac:"Kişisel bilgisayar",server:"GPU sunucusu"};
fetch("models.json").then(r=>{if(!r.ok)throw Error();return r.json()}).then(models=>{
 const render=()=>{
   const term=query.value.trim().toLocaleLowerCase("tr");
   const results=models.filter(([name,kind,license,note])=>(!profile.value||profile.value===kind)&&[name,license,note].join(" ").toLocaleLowerCase("tr").includes(term));
   cards.replaceChildren();
   for (const [name,kind,license,note,url] of results) {
     const card=document.createElement("article");
     for(const [tag,value] of [["h3",name],["p",labels[kind]+" · "+license],["p",note],["a","Resmî model kartı"]]){
       const el=document.createElement(tag);el.textContent=value;
       if(tag==="a")el.href=url;else if(value.includes(" · "))el.className="tag";
       card.append(el);
     }
     cards.append(card);
   }
   count.textContent=results.length?results.length+" model gösteriliyor.":"Eşleşen model yok. Filtreyi veya aramayı değiştirin.";
 };
 profile.addEventListener("change",render);query.addEventListener("input",render);render();
}).catch(()=>{count.textContent="Katalog yüklenemedi. Sayfayı yenileyin.";});
