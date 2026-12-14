const assert=require('node:assert/strict');
const fs=require('node:fs'), vm=require('node:vm');
const langs=['en','tr','de','ar','ku','es','ja','zh-Hans'];
for(const lang of langs){
 const folder=lang==='en'?'':'lang/'+lang+'/';
 const html=fs.readFileSync(folder+'index.html','utf8');
 assert.match(html,new RegExp('<html lang="'+lang+'" dir="'+(lang==='ar'?'rtl':'ltr')+'"'));
 assert.match(html,/hreflang="x-default"/);
 assert.ok(html.includes('href="https://github.com/human-centered-computing">Human-Centered Computing'));
 assert.ok(html.includes('href="https://huggingface.co/human-centered-computing">Hugging Face'));
 assert.equal((html.match(/data-profile="/g)||[]).length,9);
 for (const target of langs) assert.ok(html.includes('hreflang="'+target+'"'));
 const data=JSON.parse(fs.readFileSync(folder+'models.json','utf8'));
 const items=data.map(([title,profile,license,note])=>({textContent:[title,license,note].join(' '),dataset:{profile}}));
 const make=(values={})=>({value:'',events:{},addEventListener(event,fn){this.events[event]=fn},...values});
 const nodes={'#count':make({dataset:{found:'found',empty:'empty'}}),'#profile':make(),'#query':make(),'.tools':make({hidden:true})};
 vm.runInNewContext(fs.readFileSync('site.js','utf8'),{document:{documentElement:{lang},querySelectorAll:()=>items,querySelector:s=>nodes[s]}});
 assert.equal(nodes['.tools'].hidden,false);
 nodes['#profile'].value='cpu';nodes['#profile'].events.change();
 assert.equal(items.filter(x=>!x.hidden).length,1);
 nodes['#query'].value='NO_MATCH_HCC';nodes['#query'].events.input();
 assert.equal(nodes['#count'].textContent,'empty');
}
console.log('8 static editions, links, RTL, 72 model cards, and filters verified.');
