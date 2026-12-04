---
type: Log
title: Histórico do projeto Evento Clínica 15 de fevereiro
description: Alterações estruturais e marcos do projeto de vídeo.
status: active
owner: workspace
tags: [video, evento, log]
created: 2026-11-10
updated: 2026-11-10
---

# Histórico do projeto

## 2026-11-10

- Criada a estrutura do projeto e copiado o material recebido para `Raw/`, preservando pastas e arquivos; instruções locais preparadas para aprovação.

- Removidos 13 vídeos temporários de teste/prévia da cópia de Jaina; mantidos os arquivos de trabalho e as pranchas citadas na revisão.

- Gerados cortes das câmeras 1 e 2 para Cris, Jaina e os dois depoimentos de Goretti; origens e tempos registrados por pasta.

- Registrados metadados e transcrição local da Cris com tempos por palavra; preservados os arquivos anteriores e sinalizadas limitações de alinhamento.

- Importadas as exportações SRT e JSON por palavra da Cris e criado espelho TXT; registradas ocorrências de alinhamento a revisar.

- Criados briefing de edição e seleção inicial de falas da Cris para o documentário, sujeita a revisão por escuta.

- Enviados 57 vídeos ao R2 via AI Studio; IDs registrados e recuperação de um arquivo validada por SHA-256.

## 2026-11-11 — Narrativa ampliada da Cristiane

Revisada a transcrição integral e criada seleção de 32 trechos (7min06,5s), com reordenação temática e remoção de reinícios. SRT de montagem, seleção no tempo original, mapa e revisão editorial em [v03](Clean%20Cuts/Cris%20-%20corte%20original/Vers%C3%A3o%2003%20-%20narrativa%20ampliada/revisao-narrativa.md); criados e listados no CapCut projetos de montagem e seleção na fonte, e a montagem foi aberta com vídeo e legendas visíveis. Verificação estrutural da montagem sem erros ou avisos após quebra das linhas; não houve validação auditiva.

## 2026-11-11 — Correção do formato do clean cut da Cristiane

Após esclarecimento do usuário, o projeto de referência passou a ser **Cris - clean cut - revisão ampliada**, com um clip integral de 23min15s e 32 faixas de texto. Mídia religada e timeline conferida no CapCut; SRT da fonte copiado para `clean-cut-cris-ampliado.srt`. A montagem compactada foi identificada como experimental e a definição operacional foi registrada na memória de edição de vídeo.

## 2026-11-16 — Planos multicâmera

Criados planos de enquadramento dos 17 depoimentos, com mapas e SRTs de referência, preservando os cortes e os áudios ajustados. Fontes, hashes e limites foram verificados; Cliente 7 tem apenas câmera 1 separada, e a câmera 3 de Rui não entrou por sincronia não confirmada. Os novos planos aguardam revisão e renderização individual; veja [índice](Clean%20Cuts/planos-multicamera.md).

## 2026-11-16 — Renderizações multicâmera

Renderizados 16 depoimentos a partir dos planos em lotes de até três simultâneos; João já tinha teste. Cada vídeo permanece na subpasta do corte ajustado; [índice](Clean%20Cuts/videos-multicamera.md) e [auditoria](Clean%20Cuts/auditoria-multicamera.json) reúnem os 17. Validado AAC idêntico, duração e quadros; revisão audiovisual contínua pendente.

- 2026-11-23: Adotada estrutura de etapas em Final Cut e instruções locais autorizadas; versões existentes preservadas.

- 2026-11-23: Raiz organizada: índices e dados históricos de mídia movidos para registros legados; índices operacionais de cortes e multicâmera movidos para Clean Cuts, com links atualizados. Inventários locais foram comparados sem transferência ou exclusão de mídia.
