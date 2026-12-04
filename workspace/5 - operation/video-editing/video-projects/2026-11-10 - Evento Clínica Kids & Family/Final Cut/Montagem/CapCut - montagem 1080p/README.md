---
type: Project Brief
title: Montagem editável 1080p no CapCut
description: Reconstrução da montagem de referência com faixas separadas para depoimentos, B-roll e música.
status: draft
owner: workspace
tags: [video, capcut, montagem]
created: 2026-11-27
updated: 2026-11-27
---

# Montagem editável 1080p no CapCut

Projeto: **Evento Kids e Family - Montagem 1080p editável**. O rascunho está no repositório local de projetos do CapCut, com cópias das mídias vinculadas ao próprio projeto. A versão anterior gerada sem preenchimento das pausas foi preservada como `Evento Kids e Family - Montagem 1080p` e não é a versão recomendada.

- Linha principal: 13 partes de entrevistas 1080p, com imagens silenciosas de preenchimento nas pausas e na abertura para impedir que o CapCut feche os espaços.
- B-roll: 41 trechos em faixa própria, incluindo a abertura e as pausas, usando as mesmas mídias genéricas de teste da montagem de referência; a posição inicial dentro dos trechos de teste não estava registrada, exceto na abertura.
- Música: cinco trechos do tema em duas faixas, com sobreposições, fades e pontos de volume para as pausas, conforme o mapa da versão 14. A normalização dinâmica aplicada no render anterior não foi reproduzida; é necessário conferir e ajustar a mixagem.
- Duração planejada: 14min05,7s; 1920 × 1080, 30 fps. Abertura e pausas seguem os mapas das versões 12 e 09; a sequência principal segue as versões 05–07, com os cortes da Cris reconciliados à revisão 06.

O CLI validou a presença das mídias e verificou a estrutura sem erros nem avisos; as fontes de B-roll de teste têm taxa de quadros variável. A abertura e a reprodução no aplicativo ainda precisam ser verificadas, assim como a montagem completa, sincronia, junções e volumes por escuta. A trilha e os B-rolls são provisórios; não há legenda incorporada neste projeto.

- [Especificação do CapCut](especificacao-capcut.json)
- [Mapa de montagem e fontes](mapa-montagem-editavel.json)
- [Montagens anteriores](../INDEX.md)

Em 2026-11-28, os 17 MP4s 1080p foram mantidos em Downloads e as cópias na pasta sincronizada foram removidas após verificação por SHA-256. O projeto editável do CapCut mantém suas próprias cópias locais das mídias que usa.

## Nova versão com B-roll da clínica — 2026-11-28

Projeto **Evento Kids e Family - B-roll clinica proxies**, gerado a partir da especificação documentada, com horários mantidos e 25 de 29 momentos usando proxies da clínica. [Mapa de substituições](mapa-broll-clinica.md) e [dados](mapa-broll-clinica.json); seleção baseada em quadros, precisando de revisão em movimento. A abertura foi reproduzida no aplicativo; mixagem e montagem completa aguardam revisão. O CapCut mantém cópias locais das mídias usadas.
