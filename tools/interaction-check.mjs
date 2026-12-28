// Synthetic DOM contract, not actual browser or visual execution.
import assert from 'node:assert/strict';
class El{
 constructor(dataset={}){this.dataset={...dataset};this.attributes={};this.listeners={};this.hidden=false;this.disabled=false;this.value='';this.textContent='';this.children=[];this.options=[]}
 setAttribute(k,v){this.attributes[k]=String(v)}
 getAttribute(k){return this.attributes[k]??null}
 addEventListener(k,f){(this.listeners[k]??=[]).push(f)}
 dispatch(k,extra={}){const e={key:'',target:this,preventDefault(){},...extra};for(const f of this.listeners[k]||[])f(e)}
 append(...els){this.children.push(...els)}
 replaceChildren(...els){this.children=els}
 querySelector(s){return this.selectors?.[s]??null}
 querySelectorAll(s){return this.collections?.[s]??[]}
 focus(){this.focused=true}
 closest(s){return this.closestMap?.[s]??null}
}
const nav=new El(),menu=new El(),status=new El(),badge=new El(),total=new El(),agenda=new El(),emptyAgenda=new El(),clear=new El(),emptyLink=new El();
const a=new El({sessionToggle:'fri-rhythm'}),b=new El({sessionToggle:'fri-colour'}),c=new El({sessionToggle:'fri-fold'}),d=new El({sessionToggle:'sun-letter'});
for(const el of [a,b,c,d])el.closestMap={'[data-session-toggle]':el};
const region=new El(),scope=new El({filterScope:'schedule'}),search=new El(),count=new El(),empty=new El(),reset=new El(),emptyReset=new El(),category=new El({filter:'category'}),day=new El({filter:'date'}),level=new El({filter:'level'});
for(const [select,values] of [[category,['all','Paper','Colour']],[day,['all','2027-02-05','2027-02-07']],[level,['all','Intro','Practice']]]){select.options=values.map(value=>({value}));select.value='all'}
const rows=[new El({category:'Paper',date:'2027-02-05',level:'Intro',search:'Paper Rhythm'}),new El({category:'Colour',date:'2027-02-05',level:'Intro',search:'Colour Index'}),new El({category:'Paper',date:'2027-02-07',level:'Intro',search:'Fold Study'})];
const firstDay=new El(),secondDay=new El();firstDay.collections={'[data-filter-item]':rows.slice(0,2)};secondDay.collections={'[data-filter-item]':rows.slice(2)};
region.closestMap={'[data-filter-scope]':scope};region.collections={'select':[category,day,level]};region.selectors={'[data-filter-count]':count,'[data-search]':search,'[data-filter-reset]':reset};
scope.collections={'[data-filter-item]':rows,'[data-day-group]':[firstDay,secondDay]};scope.selectors={'[data-filter-empty]':empty};empty.selectors={'[data-empty-reset]':emptyReset};
const doc=new El();doc.documentElement=new El();doc.documentElement.classList={add(){}};doc.createElement=()=>new El();
doc.selectors={'[data-agenda-status]':status,'[data-menu-toggle]':menu,'#main-nav':nav,'[data-agenda-empty]':emptyAgenda,'[data-agenda-clear]':clear,'[data-agenda-list]':agenda,'[data-agenda-empty] a':emptyLink};
doc.collections={'[data-session-toggle]':[a,b,c,d],'[data-agenda-count]':[badge],'[data-agenda-total]':[total],'[data-filters]':[region]};
const win=new El(),stores=new Map([['atelier-hours-agenda-v1','["fri-rhythm","fri-colour","bad"]']]);
globalThis.document=doc;globalThis.window=win;globalThis.location={href:'https://example.invalid/schedule/?category=Paper'};
globalThis.localStorage={getItem:k=>stores.get(k)??null,setItem:(k,v)=>stores.set(k,v)};
globalThis.history={replaceState(a,b,url){location.href=String(url)}};globalThis.matchMedia=()=>({addEventListener(){}});
await import('../site/assets/app.mjs');
assert.equal(badge.textContent,'1');assert.equal(total.textContent,'1h 30m');assert.match(status.textContent,/discarded/);
assert.equal(a.getAttribute('aria-pressed'),'true');assert.equal(count.textContent,'2 of 3 example sessions');
doc.dispatch('click',{target:b});assert.match(status.textContent,/overlaps Paper Rhythm/);assert.equal(badge.textContent,'1');assert.equal(b.getAttribute('aria-pressed'),'false');
doc.dispatch('click',{target:c});assert.equal(c.getAttribute('aria-pressed'),'true');assert.equal(badge.textContent,'2');assert.equal(total.textContent,'2h 45m');
doc.dispatch('click',{target:d});assert.equal(badge.textContent,'3');assert.equal(total.textContent,'4h 15m');assert.deepEqual(JSON.parse(stores.get('atelier-hours-agenda-v1')),['fri-rhythm','fri-fold','sun-letter']);
doc.dispatch('click',{target:a});assert.equal(badge.textContent,'2');assert.equal(a.getAttribute('aria-pressed'),'false');clear.dispatch('click');assert.equal(badge.textContent,'0');assert.deepEqual(JSON.parse(stores.get('atelier-hours-agenda-v1')),[]);assert.equal(emptyLink.focused,true);
search.value='Colour';search.dispatch('input');assert.equal(count.textContent,'0 of 3 example sessions');assert.equal(empty.hidden,false);assert.equal(firstDay.hidden,true);assert.equal(secondDay.hidden,true);emptyReset.dispatch('click');assert.equal(count.textContent,'3 of 3 example sessions');assert.equal(search.focused,true);
day.value='2027-02-07';day.dispatch('change');assert.equal(count.textContent,'1 of 3 example sessions');assert.equal(firstDay.hidden,true);assert.equal(secondDay.hidden,false);
menu.dispatch('click');assert.equal(menu.getAttribute('aria-expanded'),'true');doc.dispatch('keydown',{key:'Escape'});assert.equal(menu.getAttribute('aria-expanded'),'false');assert.equal(menu.focused,true);
assert.equal(stores.size,1);
console.log('PASS actual app.mjs synthetic DOM contract: invalid stored ID repair, local add/conflict/adjacent/remove/clear, totals/button state, intersecting filters/empty/reset/day groups, responsive menu. Not a real-browser claim.');
