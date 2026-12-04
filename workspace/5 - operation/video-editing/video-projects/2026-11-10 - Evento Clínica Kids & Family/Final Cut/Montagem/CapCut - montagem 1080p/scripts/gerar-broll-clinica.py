import json,pathlib,copy,urllib.parse
root=pathlib.Path('workspace/5 - operation/video-editing/video-projects/2026-11-10 - Evento Clínica Kids & Family/Final Cut/Montagem/CapCut - montagem 1080p')
d=json.loads((root/'especificacao-capcut.json').read_text()); orig=copy.deepcopy(d)
manifest=json.loads((pathlib.Path.home()/'Downloads/Evento Kids e Family - B-roll proxies/mapa-broll.json').read_text()); byid={x['source_name'][:7]:x for x in manifest['items']}
# Each pair of adjoining 3s + 2s clips is one continuous visual.
choices=['KR36577','KR36624',None,'KR36590',None,'KR36578','KR36583',None,'KR36580','KR36613','KR36587','KR36625','KR36584',None,'KR36585','KR36586','KR36610','KR36591','KR36603','KR36585','KR36581','KR36620','KR36584','KR36594','KR36627','KR36633','KR36624','KR36595','KR36587']
items=d['tracks'][1]['items']; groups=[]; i=0
while i<len(items):
 group=[i]
 if i+1<len(items) and abs(items[i]['start']+items[i]['duration']-items[i+1]['start'])<0.0001 and items[i]['duration']==3 and items[i+1]['duration']==2: group.append(i+1)
 groups.append(group); i=group[-1]+1
print('groups',len(groups),'choices',len(choices))
assert len(groups)==len(choices)
rows=[]
for group,code in zip(groups,choices):
 first=items[group[0]]; duration=sum(items[j]['duration'] for j in group)
 if code:
  x=byid[code]; start=max(0,min(x['source_duration_s']-duration-.08,x['source_duration_s']*.45-duration/2)); start=round(start,3)
  elapsed=0
  for j in group:
   it=items[j]; it['path']=x['proxy_path']; it['sourceStart']=round(start+elapsed,3); elapsed+=it['duration']
  for f in d['tracks'][0]['items']:
   if f['volume']==0 and abs(f['start']-first['start'])<.01:
    f['path']=x['proxy_path']; f['sourceStart']=start
  rows.append((first['start'],duration,code,start,x['description'],x['proxy_name']))
 else: rows.append((first['start'],duration,'teste anterior',None,'Referência genérica conservada para cuidado infantil.',pathlib.Path(first['path']).name))
d['name']='Evento Kids e Family - B-roll clinica proxies'
d['tracks'][1]['name']='02 - B-roll clinica e referencias'
new=root/'especificacao-broll-clinica.json'; new.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
lines=['---','type: Document','title: Mapa de substituição dos B-rolls da clínica','description: Seleção de proxies para as posições existentes da montagem editável.','status: draft','created: 2026-11-28','updated: 2026-11-28','---','','# B-roll da clínica — substituições','','Projeto: Evento Kids e Family - B-roll clinica proxies. Os horários abaixo são da montagem; trechos contíguos de 3 + 2 segundos são listados juntos. Os códigos KR identificam o arquivo original no Seagate e o proxy em Downloads. Seleção por quadros de referência, sujeita a revisão em movimento e por escuta.','','| Tempo | Duração | Fonte | Entrada na fonte | Descrição |','|---|---:|---|---:|---|']
for sec,dur,code,start,desc,name in rows: lines.append(f'| {int(sec//60):02}:{sec%60:05.2f} | {dur:.1f}s | {code} | {start if start is not None else "anterior"} | {desc} |')
(root/'mapa-broll-clinica.md').write_text('\n'.join(lines)+'\n')
(root/'mapa-broll-clinica.json').write_text(json.dumps([dict(tempo=r[0],duracao=r[1],original=r[2],entrada=r[3],descricao=r[4],proxy=r[5]) for r in rows],ensure_ascii=False,indent=2)+'\n')
