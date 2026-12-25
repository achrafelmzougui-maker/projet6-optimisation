const vm=require('vm'),fs=require('fs'),assert=require('node:assert/strict');
const read=f=>fs.readFileSync(f,'utf8');
const html=read('index.html');
const cache={};
function element(){return {classList:{toggle(){}},setAttribute(){},focus(){},append(...children){this.children=children},appendChild(c){this.input=c},children:[]}}
const document={getElementById(id){return cache[id]??=element()},createElement:element};
cache.tabs={children:[element(),element(),element()]};cache.filter={value:'all'};
function Option(t,v){this.text=t;this.value=v}
let csv='';
const context=vm.createContext({document,Option,innerWidth:1200,window:{scrollTo(){}},assert,read,console,Blob:function(arr){csv=arr[0]},URL:{createObjectURL(){return 'data:'}},setTimeout(){}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],context);
vm.runInContext(`
const expected=read('resultats/predictions.csv').trim().split(/\\r?\\n/).slice(1).sort();
const actual=cases.map(c=>[c.id,c.y,c.a,c.b,+(c.a===c.y),+(c.b===c.y),c.d].join(',')).sort();
assert.equal(actual.length,171);assert.equal(actual.join('|'),expected.join('|'));
assert.equal(chosen.id,5);assert.equal(chosen.d,1);
for (let [k,t] of [['diff',10],['wrong',3],['ok',158],['all',171]]){$('filter').value=k;list();assert.equal(visible.length,t)}
$('next').onclick();$('prev').onclick();
$('simulate').onclick();$('inputs').children[0].input.value='13,23';$('inputs').children[0].input.oninput();run();assert.match($('results').innerHTML,/Simulation sans/);
$('clear').onclick();run();assert.match($('error').textContent,/30 valeurs/);$('back').onclick();$('report').onclick();$('disagreements').onclick();assert.equal(visible.length,10);
assert.equal(ca,167);assert.equal(cb,159);assert.match($('stats').innerHTML,/0,0215/);
console.log('OK 342 predictions, 171 scores D, 4 filters, simulation, validation, comparison');
`,context)
