"use strict";
const items=[...document.querySelectorAll("#cards [data-profile]")];
const count=document.querySelector("#count"), profile=document.querySelector("#profile");
const query=document.querySelector("#query"), locale=document.documentElement.lang;
function normalized(value) { return value.normalize("NFC").toLocaleLowerCase(locale); }
function render(){
  const term=normalized(query.value.trim());
  let n=0;
  for(const item of items){
    const visible=(!profile.value||profile.value===item.dataset.profile)&&normalized(item.textContent).includes(term);
    item.hidden=!visible;
    if(visible)n++;
  }
  count.textContent=n ? n+" · "+count.dataset.found : count.dataset.empty;
}
document.querySelector(".tools").hidden=false;
profile.addEventListener("change",render);
query.addEventListener("input",render);
render();
