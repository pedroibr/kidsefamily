---
type: Workflow
title: Preparação de depoimentos para revisão no CapCut
description: Estado dos depoimentos, transcrições e projetos de edição.
status: active
owner: workspace
tags: [video, capcut, workflow]
created: 2026-11-10
updated: 2026-11-10
---

# Preparação para revisão no CapCut

## Objetivo

Para cada depoimento, conferir ou obter SRT integral e JSON por palavra; criar uma seleção clean cut no tempo da fonte; preparar um projeto do CapCut com o vídeo combinado completo e a seleção editável por cima, para o usuário ajustar as bordas. Não renderizar nem cortar o vídeo nesta etapa.

## Formatos de trabalho — 2026-11-11

**Clean cut de revisão:** vídeo bruto integral em um clip na timeline original, com faixas de texto apenas nos segmentos selecionados; as lacunas e a duração total da fonte ficam visíveis. O SRT usa os tempos da fonte. Os trechos podem ter IDs que indicam uma ordem narrativa proposta, sem alterar a posição do vídeo.

**Montagem cortada:** etapa distinta, realizada mediante pedido específico de corte/montagem. Usa os trechos compactados e SRT no relógio de saída. A versão cortada não substitui o projeto de revisão do bruto.

## Estado

- 2026-11-10: Preparados 17 depoimentos: Cris, 9 de colaboradores e 7 de clientes.
- 2026-11-10: Os 17 depoimentos têm SRT integral, TXT espelho e JSON por palavra; os registros foram recuperados do Whisper e os vídeos correspondentes foram conferidos por SHA-256. Algumas transcrições têm palavras sem identificação de falante ou inconsistências temporais que permanecem para revisão.
- 2026-11-10: Os 17 projetos foram gravados com o CapCut fechado, cada um com o vídeo combinado integral e a seleção clean cut em textos editáveis. A lista foi conferida no aplicativo; o projeto de Ana Nunes foi aberto e exibiu vídeo e texto na timeline. A Cris também havia sido verificada antes do ajuste de estilo.

## Pendências

- O usuário revisará as seleções e ajustará as bordas no CapCut antes de autorizar os cortes. As falas e tempos são propostas iniciais; permanecem incertezas de transcrição.
- Os cartões recém-criados podem aparecer pretos e com duração 00:00 antes da primeira abertura; a verificação visual interna foi feita por amostragem, não projeto a projeto.
