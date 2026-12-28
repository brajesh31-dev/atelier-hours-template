import {sessions,days} from './schedule-data.mjs';
import {validateSessions,normaliseSelection,toggleSession,totalMinutes,durationLabel,sortSessions} from './planner.mjs';
document.documentElement.classList.add('js');
const q=(s,r=document)=>r.querySelector(s),qa=(s,r=document)=>[...r.querySelectorAll(s)];
const lookup=validateSessions(sessions),storageKey='atelier-hours-agenda-v1';
let storageAvailable=true;
function readStorage(){let raw;try{raw=localStorage.getItem(storageKey)}catch{storageAvailable=false;return null}if(raw===null)return null;try{return JSON.parse(raw)}catch{return 'invalid-stored-selection'}}
let initial=normaliseSelection(readStorage(),lookup),selected=initial.ids;
function persist(){try{localStorage.setItem(storageKey,JSON.stringify(selected));storageAvailable=true}catch{storageAvailable=false}}
if(initial.discarded)persist();
const agendaStatus=q('[data-agenda-status]');
function announce(message){if(agendaStatus)agendaStatus.textContent=message+(storageAvailable?'':' Selections are available only on this page because local storage is unavailable.')}
const toggle=q('[data-menu-toggle]'),nav=q('#main-nav');
if(toggle){
  toggle.hidden=false;
  function setMenu(open){nav.dataset.open=String(open);toggle.setAttribute('aria-expanded',String(open));toggle.setAttribute('aria-label',open?'Close navigation':'Open navigation')}
  setMenu(false);toggle.addEventListener('click',()=>setMenu(nav.dataset.open!=='true'));
  document.addEventListener('keydown',event=>{if(event.key==='Escape'&&nav.dataset.open==='true'){setMenu(false);toggle.focus()}});
  nav.addEventListener('click',event=>{if(event.target.closest('a'))setMenu(false)});
  matchMedia('(max-width: 665px)').addEventListener('change',()=>setMenu(false));
}
function syncButtons(){
  for(const b of qa('[data-session-toggle]')){
    b.hidden=false;
    const selectedNow=selected.includes(b.dataset.sessionToggle);
    b.setAttribute('aria-pressed',String(selectedNow));b.textContent=selectedNow?'− Remove from agenda':'+ Add to my agenda';
  }
  for(const n of qa('[data-agenda-count]')){n.textContent=String(selected.length);n.setAttribute('aria-label',selected.length+' selected model sessions')}
  for(const n of qa('[data-agenda-total]'))n.textContent=durationLabel(totalMinutes(selected,lookup));
  const empty=q('[data-agenda-empty]');if(empty)empty.hidden=selected.length>0;
  const clear=q('[data-agenda-clear]');if(clear){clear.hidden=selected.length===0;clear.disabled=selected.length===0}
}
function element(tag,cls,text){const node=document.createElement(tag);if(cls)node.className=cls;if(text!==undefined)node.textContent=text;return node}
function renderAgenda(){
  const list=q('[data-agenda-list]');if(!list)return;
  list.replaceChildren();
  const items=sortSessions(selected.map(id=>lookup.get(id)));
  for(const day of days){
    const dayItems=items.filter(s=>s.date===day.date);if(!dayItems.length)continue;
    const section=element('section','agenda-day');const h=element('h2','agenda-heading',day.label);section.append(h);
    const ul=element('ul','agenda-rows');
    for(const s of dayItems){
      const li=element('li','agenda-row');const time=element('span','session-clock',s.start+'–'+s.end);
      const detail=element('div','agenda-info');
      const link=element('a','agenda-link',s.title);link.href='../classes/'+s.class+'/';detail.append(link,element('span','tiny',s.category+' · '+s.level+' · '+durationLabel(s.duration)));
      const button=element('button','small-button','Remove');button.type='button';button.dataset.removeSession=s.id;button.setAttribute('aria-label','Remove '+s.title+' '+s.start);
      li.append(time,detail,button);ul.append(li);
    }
    section.append(ul);list.append(section);
  }
}
function refresh(){renderAgenda();syncButtons()}
function selectionAction(id){
  const result=toggleSession(selected,id,lookup);
  if(!result.ok){
    if(result.kind==='conflict'){const s=lookup.get(id),c=result.conflict;announce('Cannot add '+s.title+' '+s.start+'–'+s.end+': it overlaps '+c.title+' '+c.start+'–'+c.end+'. Remove one first.')}
    else announce('That fictional session is no longer in this edition.');
    return;
  }
  selected=result.ids;persist();refresh();
  const s=lookup.get(id);announce(s.title+' '+s.start+(result.kind==='added'?' added to your local agenda.':' removed from your local agenda.')+' Nothing has been booked.');
}
document.addEventListener('click',event=>{
  const add=event.target.closest('[data-session-toggle]');
  if(add){selectionAction(add.dataset.sessionToggle);return}
  const remove=event.target.closest('[data-remove-session]');
  if(remove){
    selectionAction(remove.dataset.removeSession);
    const fallback=q('[data-agenda-list] button')||q('[data-agenda-empty] a')||q('[data-agenda-clear]');
    if(fallback&&!fallback.hidden)fallback.focus();
  }
});
q('[data-agenda-clear]')?.addEventListener('click',()=>{selected=[];persist();refresh();announce('Agenda cleared. Nothing has been booked.');q('[data-agenda-empty] a')?.focus()});
window.addEventListener('storage',event=>{
  if(event.key!==storageKey)return;
  let next=null;
  try{next=event.newValue===null?null:JSON.parse(event.newValue)}catch{}
  selected=normaliseSelection(next,lookup).ids;
  refresh();announce('Local agenda updated from another tab.');
});
if(initial.discarded)announce('Outdated or conflicting stored choices were discarded.');
refresh();

for(const region of qa('[data-filters]')){
  const scope=region.closest('[data-filter-scope]'),cards=qa('[data-filter-item]',scope),count=q('[data-filter-count]',region),empty=q('[data-filter-empty]',scope),search=q('[data-search]',region),selects=qa('select',region);
  region.hidden=false;
  const params=new URL(location.href).searchParams;
  if(params.has('q'))search.value=params.get('q').slice(0,120);
  for(const select of selects){const candidate=params.get(select.dataset.filter);if([...select.options].some(o=>o.value===candidate))select.value=candidate}
  function update(writeURL=true){
    const term=search.value.trim().toLocaleLowerCase();let shown=0;
    for(const card of cards){let matches=!term||card.dataset.search.toLocaleLowerCase().includes(term);
      for(const select of selects){if(select.value!=='all'&&card.dataset[select.dataset.filter]!==select.value)matches=false}
      card.hidden=!matches;if(matches)shown++;
    }
    // Keep the day heading hidden when all session rows in its group are hidden.
    for(const group of qa('[data-day-group]',scope))group.hidden=qa('[data-filter-item]',group).every(c=>c.hidden);
    count.textContent=shown+' of '+cards.length+(scope.dataset.filterScope==='schedule'?' example sessions':' workshop studies');
    empty.hidden=shown!==0;
    if(writeURL){
      const url=new URL(location.href);term?url.searchParams.set('q',search.value):url.searchParams.delete('q');
      for(const select of selects)select.value==='all'?url.searchParams.delete(select.dataset.filter):url.searchParams.set(select.dataset.filter,select.value);
      history.replaceState(null,'',url);
    }
  }
  function reset(){search.value='';for(const s of selects)s.value='all';update();search.focus()}
  search.addEventListener('input',()=>update());for(const s of selects)s.addEventListener('change',()=>update());
  q('[data-filter-reset]',region).addEventListener('click',reset);
  q('[data-empty-reset]',empty).addEventListener('click',reset);
  update(false);
}
