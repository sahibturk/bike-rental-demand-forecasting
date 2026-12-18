// Exercise the built dashboard with a lightweight DOM stub in Node 20+.
const fs=require('node:fs'), assert=require('node:assert/strict');
class Item {
 children=[];
 append(child){this.children.push(child)}
 setAttribute(){}
 add(){}
 replaceChildren(){this.children=[]}
 insertCell(){const c=new Item();this.append(c);return c}
 insertRow(){return this.insertCell()}
 click(){}
}
const elements={};
const document={querySelector:s=>elements[s]??=new Item(),createElement:()=>new Item(),querySelectorAll:()=>elements.nav.children};
class Option {}
let exported;
URL.createObjectURL=b=>{exported=b;return 'blob:test'};
eval(fs.readFileSync('dashboard.html','utf8').split('<script>')[1].split('</script>')[0]);
(async()=>{
for(const btn of elements.nav.children){
 btn.onclick();
 assert.equal(elements.table.children.length,13);
 const field=elements.table.children[1].children[4].children[0];
 field.value='cleared';field.oninput();
 elements['#save'].onclick();
 assert.match(await exported.text(),/cleared/);
 console.log(btn.textContent,'passed');
}
})();
