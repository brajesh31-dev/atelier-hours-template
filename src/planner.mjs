// Pure scheduling model for fictional, fixed clock intervals. No dates are
// converted to real time zones, no reservations or external service calls.
export function minutes(value){
  if(typeof value!=='string'||!/^(?:[01][0-9]|2[0-3]):[0-5][0-9]$/.test(value))throw new RangeError('Expected HH:MM model clock');
  const [h,m]=value.split(':').map(Number);return h*60+m;
}
export function overlap(a,b){
  return a.date===b.date&&minutes(a.start)<minutes(b.end)&&minutes(b.start)<minutes(a.end);
}
export function validateSessions(sessions){
  const seen=new Set();
  for(const s of sessions){
    if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(s.id)||seen.has(s.id)||!/^\d{4}-\d{2}-\d{2}$/.test(s.date)||minutes(s.start)>=minutes(s.end))throw new RangeError('Invalid synthetic session');
    seen.add(s.id);
  }
  return new Map(sessions.map(s=>[s.id,s]));
}
export function sortSessions(items){return [...items].sort((a,b)=>a.date.localeCompare(b.date)||minutes(a.start)-minutes(b.start)||a.id.localeCompare(b.id))}
export function normaliseSelection(value,lookup){
  const ids=[];let discarded=0;
  if(!Array.isArray(value))return {ids,discarded:value===null?0:1};
  for(const id of value){
    if(typeof id!=='string'||!lookup.has(id)||ids.includes(id)||ids.some(other=>overlap(lookup.get(id),lookup.get(other)))){discarded++;continue}
    ids.push(id);
  }
  return {ids:sortSessions(ids.map(id=>lookup.get(id))).map(s=>s.id),discarded};
}
export function toggleSession(ids,id,lookup){
  if(!lookup.has(id))return {ids:[...ids],ok:false,kind:'invalid',conflict:null};
  if(ids.includes(id))return {ids:ids.filter(x=>x!==id),ok:true,kind:'removed',conflict:null};
  const incoming=lookup.get(id),conflict=ids.map(x=>lookup.get(x)).find(s=>overlap(s,incoming));
  if(conflict)return {ids:[...ids],ok:false,kind:'conflict',conflict};
  return {ids:sortSessions([...ids.map(x=>lookup.get(x)),incoming]).map(s=>s.id),ok:true,kind:'added',conflict:null};
}
export function totalMinutes(ids,lookup){return ids.reduce((sum,id)=>{const s=lookup.get(id);return sum+minutes(s.end)-minutes(s.start)},0)}
export function durationLabel(n){return Math.floor(n/60)+'h '+String(n%60).padStart(2,'0')+'m'}
