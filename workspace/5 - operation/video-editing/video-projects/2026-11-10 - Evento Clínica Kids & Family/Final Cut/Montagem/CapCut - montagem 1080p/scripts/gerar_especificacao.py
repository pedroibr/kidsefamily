#!/usr/bin/env python3
from pathlib import Path
import json,math
P=Path(__file__).resolve().parents[4]; F=P/'Final Cut'; M=P/'Clean Cuts/Multicâmera e Zoom'; version=Path(__file__).resolve().parent.parent
old=json.loads((F/'Montagem/Versão 05 - montagem multicâmera/mapa-temporal.json').read_text()); b=json.loads((F/'B-roll/Versão 09 - B-roll ritmo revisado/mapa-execucao.json').read_text());music=json.loads((F/'Música/Versão 14 - música nivelada/mapa-trilha.json').read_text())
groups={'Cristiane':('Cris - corte original','Render 06 - revisão CapCut'),'Cliente 6':('Cliente 6','Render 02 - revisão CapCut'),'Goretti — cliente':('Cliente - Goretti - cliente','Render 02 - revisão CapCut'),'Rui':('Cliente - Rui','Render 02 - revisão CapCut'),'Isabel':('Colaboradora - Isabel','Render 02 - revisão CapCut'),'Médica dentista':('Colaboradora - Médica dentista','Render 02 - revisão CapCut'),'Jaina':('Colaboradora - Jaina','Render 03 - revisão CapCut')}
files={}
for name,(group,render) in groups.items():
 record=json.loads((M/group/render/'Multicâmera 1080p - originais/mapa-temporal.json').read_text()); matches=[Path(record['caminho_armazenamento_2026-11-28'])] if Path(record['caminho_armazenamento_2026-11-28']).is_file() else []
 if len(matches)!=1:raise ValueError(f'Fonte ausente/ambígua: {name}: {matches}')
 files[name]=matches[0]
# Reproduce v07: 26 frames removed from the initial Cris occurrence; 8 from the end.
seq=[];base=0
for o in old['ocorrencias']:
 person=o['pessoa']; start=round(o['origem_inicio_s']*30);end=round(o['origem_fim_s']*30)
 if person=='Cristiane':
  if o['ordem']==1:end-=26
  else:start-=26;end-=26
  if o['ordem']==13:end-=8
 n=end-start;seq.append({'person':person,'source_start':start,'source_end':end,'base_start':base,'base_end':base+n,'path':str(files[person])});base+=n
assert base==24170,base
pauses=sorted((x['a'],x['out_a']) for x in b['segmentos'] if x['kind']=='pause');assert len(pauses)==12
primary=[]
for entry in seq:
 bounds=[entry['base_start']]+[a for a,_ in pauses if entry['base_start']<a<entry['base_end']]+[entry['base_end']]
 for a,z in zip(bounds,bounds[1:]):
  # Every pause at or before this base point precedes this section.
  shifts=90*sum(1 for point,_ in pauses if point<=a)
  primary.append({'path':entry['path'],'start':(120+a+shifts)/30,'sourceStart':(entry['source_start']+a-entry['base_start'])/30,'duration':(z-a)/30,'volume':1})
brollroot=P/'Raw/B-roll/B-roll test';intro=brollroot/'Screen Recording 2026-09-29 at 15.22.26.mov';overlays=[{'path':str(intro),'start':0,'sourceStart':1,'duration':4,'volume':0}]
prev=None
for seg in b['segmentos']:
 if seg['kind'] not in ('pause','overlay'):continue
 path=brollroot/seg['arquivo_broll'];
 if not path.exists():raise FileNotFoundError(path)
 duration=(seg['b']-seg['a'])/30
 # After each 3 s pause, the recorded map calls for 2 s of continuous picture over speech.
 off=3 if seg['kind']=='overlay' and prev and prev['kind']=='pause' and prev['a']==seg['a'] and prev['clip']==seg['clip'] else 0
 overlays.append({'path':str(path),'start':4+seg['out_a']/30,'sourceStart':off,'duration':duration,'volume':0});prev=seg
# Fill magnetic main-track gaps with silent copies of the B-roll below the editable B-roll track.
for cover in overlays:
 if cover['start']==0 or any(abs(cover['start']-(4+out/30))<1e-6 for _,out in pauses):
  primary.append(dict(cover))
primary.sort(key=lambda x:x['start'])
basevol=10**(-26/20);pausevol=10**(-19/20);musicpath=F/'Música/Trilha sonora - testes/tema-base-minimax-01.mp3';assert musicpath.is_file()
tracks=[{'type':'video','name':'01 - Narrativa e depoimentos','items':primary},{'type':'video','name':'02 - B-roll provisório','items':overlays}];ops=[];audio=[[],[]];cursor=0;cross=music['crossfade_s']; pieces=music['recortes_fonte_s'];total=music['duracao_video_s']
for i,(a,z) in enumerate(pieces):
 dur=z-a;ref=f'musica-{i+1}';audio[i%2].append({'path':str(musicpath),'ref':ref,'start':cursor,'sourceStart':a,'duration':dur,'volume':basevol})
 ops.append({'op':'audio-fade','target':ref,'fadeIn':cross if i>0 else 0,'fadeOut':cross if i<len(pieces)-1 else 0})
 # Volume ramps are relative to each clip; normalization from the old render cannot be recreated here.
 for p,q in music['pausas_s']:
  for t,v in ((p-.65,basevol),(p,pausevol),(q,pausevol),(q+.65,basevol)):
   if cursor<t<cursor+dur:ops.append({'op':'keyframe','target':ref,'property':'volume','time':t-cursor,'value':v})
 cursor+=dur-cross if i<len(pieces)-1 else dur
for i,items in enumerate(audio):tracks.append({'type':'audio','name':f'03 - Música {chr(65+i)}','items':items})
spec={'name':'Evento Kids e Family - Montagem 1080p editável','width':1920,'height':1080,'fps':30,'ratio':'16:9','tracks':tracks,'operations':ops}
(version/'especificacao-capcut.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(version/'mapa-montagem-editavel.json').write_text(json.dumps({'fontes':{k:str(v) for k,v in files.items()},'referencia_montagem':str(F/'Montagem/Versão 05 - montagem multicâmera/mapa-temporal.json'),'cortes_montagem_07_em_quadros':[[2493,2509],[2793,2803],['final',8]],'sequencia_base':seq,'pausas_base_quadros':pauses,'broll_mapa':str(F/'B-roll/Versão 09 - B-roll ritmo revisado/mapa-execucao.json'),'origem_musica':str(musicpath),'observacoes':['B-roll das referências anteriores é provisório; inícios originais dos recortes de B-roll não estão registrados, exceto abertura.','Música usa volume e rampas planejados sem a normalização loudnorm da prévia; conferir mixagem.','Pausas cobertas por B-roll deixam intervalos silenciosos na faixa principal.']},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Especificação:',len(primary),'vídeos principais,',len(overlays),'B-rolls,',sum(map(len,audio)),'músicas;',round(cursor,3),'s')
