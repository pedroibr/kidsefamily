---
type: Review
title: Estado da revisão de áudio da Cristiane v03
description: Verificação técnica e tentativa de escuta pelo GPT Audio.
status: draft
owner: workspace
tags: [video, audio, cris, openai]
created: 2026-11-11
updated: 2026-11-11
---

# Revisão de áudio — estado

O vídeo de 426,5 s foi gerado por FFmpeg com imagem e áudio e 12.795 quadros. A medição do áudio original deu -32,63 LUFS; foi criada [versão com volume normalizado](../cris-narrativa-ampliada.mp4), com loudnorm para -16 LUFS e limite de pico de -1,5 dBTP. Esta normalização pertence ao MP4; os projetos editáveis do CapCut mantêm os níveis das fontes.

Foi preparado áudio mono a 16 kHz para o modelo OpenAI `gpt-audio-1.5`, com pedido de análise da história completa, coerência da reordenação, repetições, pausas e palavras cortadas. Os 31 pontos de junção foram informados apenas para localização, sem induzir um diagnóstico.

A API recusou a chamada com HTTP 429 e `credit_balance_exhausted`. **Não houve resposta de análise nem escuta do modelo.** A avaliação narrativa e fonética continua pendente; o áudio preparado permanece local em `montagem-analise.wav`.

Próximo passo: após reposição de créditos na conta OpenAI da API, enviar novamente o áudio integral e conferir com amostras contextualizadas os problemas concretos apontados. Não interpretar a verificação técnica nem o ajuste de volume como aprovação do conteúdo ou das junções.

## Atualização — 2026-11-11

Após reposição de créditos, a análise integral pelo GPT Audio 1.5 foi executada com sucesso e considerou o arco uma boa base. Foram feitas 33 amostras individuais (31 junções, início e fim), além de seis verificações com contexto ampliado; várias respostas confundem as bordas externas das amostras com as junções, e uma confirmação devolveu conteúdo sem análise válida. As respostas brutas estão nesta pasta; não há evidência consistente para uma alteração automática das bordas. A montagem experimental não foi modificada a partir dessas respostas. O projeto ativo foi corrigido para **Cris - clean cut - revisão ampliada**, com bruto integral e faixas de seleção, conforme esclarecimento do usuário.
