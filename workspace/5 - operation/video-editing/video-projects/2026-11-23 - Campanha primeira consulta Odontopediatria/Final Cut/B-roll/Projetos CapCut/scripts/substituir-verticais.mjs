import {loadDraft, saveDraft, assertDraftWriteable} from '/opt/homebrew/lib/node_modules/capcut-cli/dist/draft.js';
import {replaceMedia} from '/opt/homebrew/lib/node_modules/capcut-cli/dist/replace.js';
import {planChangedMediaRegistration} from '/opt/homebrew/lib/node_modules/capcut-cli/dist/materials-register.js';
import {probeMedia} from '/opt/homebrew/lib/node_modules/capcut-cli/dist/probe.js';
import {readdirSync} from 'node:fs';
import {join} from 'node:path';

const [store, vertical, mode] = process.argv.slice(2);
if (!store || !vertical || !['--check','--apply'].includes(mode)) throw Error('Usage: node substituir-verticais.mjs <draft-store> <vertical-folder> --check|--apply');
const files = readdirSync(vertical).filter(f => /^BR\d\d-.* - vertical 720x1280\.mp4$/.test(f));
const jobs=[];
for (let n=1;n<=3;n++) {
 const dir=join(store,`KidsFamily_Odontopediatria_0${n}`);
 const {draft,filePath}=loadDraft(dir);
 if(mode === "--apply") assertDraftWriteable(filePath,draft);
 const byId=new Map(draft.materials.videos.map(m=>[m.id,m]));
 const edits=[];
 for (const track of draft.tracks) for (const segment of track.segments) {
  const material=byId.get(segment.material_id), name=material?.material_name ?? '';
  const match=name.match(/^(BR\d\d)-/); if(!match) continue;
  const matches=files.filter(f=>f.startsWith(match[1]+'-')); if(matches.length!==1) throw Error(`${name}: ${matches.length} vertical matches`);
  const path=join(vertical,matches[0]), info=probeMedia(path);
  if(!info || info.width!==720 || info.height!==1280 || !info.durationUs) throw Error(`Invalid vertical: ${path}`);
  if(!segment.clip || segment.clip.transform?.x || segment.clip.transform?.y || segment.common_keyframes?.length) throw Error(`Review existing transform/keyframes: ${name}`);
  const overflow=segment.source_timerange.start+segment.source_timerange.duration-info.durationUs;
  if(overflow>40000) throw Error(`Replacement too short: ${name}: ${overflow}µs`);
  edits.push({segment, path, id:match[1], overflow});
 }
 if(edits.length!==5) throw Error(`Expected 5 B-rolls in ${dir}; got ${edits.length}`);
 jobs.push({dir,draft,filePath,edits});
}
for(const j of jobs) {
 console.log(JSON.stringify({project:j.dir, clips:j.edits.map(e=>({id:e.id,adjust_us:e.overflow>0?Math.ceil(e.overflow/(1000000/30))*(1000000/30):0}))}));
 if(mode==='--check') continue;
 let ids=[];
 for(const e of j.edits) {
  if(e.overflow>0) {
   const frames=Math.ceil(e.overflow/(1000000/30));
   const delta=Math.round(frames*1000000/30);
   e.segment.source_timerange.duration-=delta;
   e.segment.target_timerange.duration-=delta;
  }
  const result=replaceMedia(j.draft,j.filePath,{segmentId:e.segment.id,newPath:e.path});
  if(result.warning) throw Error(result.warning);
  e.segment.clip.scale={x:1,y:1};
  ids.push(result.material_id);
 }
 const sidecar=planChangedMediaRegistration(j.draft,j.dir,ids);
 if(!sidecar) throw Error(`Media registration unavailable: ${j.dir}`);
 saveDraft(j.filePath,j.draft,{additionalFiles:[sidecar]});
}
