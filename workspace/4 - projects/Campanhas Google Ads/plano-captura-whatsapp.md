---
type: Implementation Plan
title: Captação de pedidos de avaliação e encaminhamento para WhatsApp
description: Plano para ligar as páginas de implantes e restauração ao Fluent Forms, FluentCRM e WhatsApp.
status: complete
owner: Clínica Kids e Family
tags: [google-ads, fluent-forms, fluentcrm, whatsapp]
created: 2026-11-23
updated: 2026-11-23
---

# Captação de pedidos de avaliação e encaminhamento para WhatsApp

Cada anúncio abre a página da respetiva especialidade. O botão **Agendar avaliação** abre um formulário no próprio ecrã. Quando o envio é aceite, a clínica recebe o pedido e o visitante segue para o WhatsApp. A receção acompanha os pedidos registados mesmo quando o visitante fecha o WhatsApp antes de enviar uma mensagem.

## Referência publicada da Cristiane Martins

Na [landing da Primeira Consulta](https://cristianemartins.pt/pcrc/pcrc-optin/), os três botões de agendamento acionam o painel **PCRC — Agendamento** do GenerateBlocks Pro (ID 839). O painel tem acionamento por clique e incorpora o [Fluent Forms n.º 3](https://cristianemartins.pt/wp-admin/admin.php?page=fluent_forms&route=editor&form_id=3) por shortcode. O formulário pede nome, e-mail e telefone obrigatórios, com Portugal como país padrão. O botão **Continuar para o WhatsApp** envia o formulário e a opção de confirmação por URL personalizada encaminha diretamente para o WhatsApp. A página de confirmação separada (ID 665) continua em rascunho.

A configuração mostra a notificação **PCRC** e o webhook **SDR Cris**, ambos ativos. O webhook mapeia nome, e-mail e telefone. A configuração consultada não mostrou integração nativa com FluentCRM, e o destino e o processamento do webhook não foram verificados. Para a clínica, a integração proposta é direta com o FluentCRM da própria Kids e Family.

## Mapeamento da clínica

| Serviço | Página publicada | Pop-up GenerateBlocks Pro | Fluent Forms | Tag do FluentCRM |
| --- | --- | --- | --- | --- |
| Implantes | [Implantologia e reabilitação oral](https://clinicakidsefamily.pt/especialidades/implantologia-reabilitacao/) · WP 125 | KF — Agendar avaliação de implantes | KF · Avaliação de Implantes | `impl-optin` |
| Restauração e reabilitação | [Estética dentária e restauração](https://clinicakidsefamily.pt/especialidades/estetica-dentaria-restauracao/) · WP 126 | KF — Agendar avaliação de restauração | KF · Avaliação de Restauração | `rest-optin` |

Cada página tem três CTAs de avaliação com destino atual em `/contacto/`. O site da clínica já expõe o tipo de conteúdo de painéis GenerateBlocks. O Fluent Forms lista apenas os dois formulários de exemplo e o FluentCRM não devolveu tags nesta consulta.

## Ordem de implementação

1. **Criar as tags no FluentCRM da Kids e Family.** Procurar os nomes exatos antes de criar para evitar duplicados. Criar as que faltarem e registar os IDs. `impl-optin` fica reservada ao formulário de implantes e `rest-optin` ao de restauração. As tags identificam a origem do pedido, sem inscrição automática em newsletter ou sequência.
2. **Criar e configurar os formulários.** Montar primeiro o de implantes e duplicar a estrutura para restauração no Fluent Forms da clínica. Usar uma etapa com nome, telemóvel e e-mail obrigatórios, Portugal como indicativo padrão e rótulos associados aos campos, mas visualmente ocultos; os placeholders indicam o tipo de dado. Exibir somente o aviso “Usaremos o seu nome e os seus contactos para responder a este pedido de avaliação.”, centralizado e sem link de política. Centralizar o botão dourado no padrão do site, com o texto **CONTINUAR PARA O WHATSAPP** em maiúsculas. Guardar a origem e os parâmetros de campanha permitidos e registar o ID e o shortcode de cada formulário.
3. **Testar a integração e a saída para o WhatsApp antes de criar os pop-ups.** Em cada formulário, mapear nome, telefone e e-mail para o FluentCRM, aplicar só a tag correspondente e usar o CRM como fila interna de pedidos para a receção. Guardar a entrada no Fluent Forms para recuperar eventuais falhas da integração. Configurar a confirmação para o [WhatsApp publicado na página de contacto da clínica](https://clinicakidsefamily.pt/contacto/), com link fixo sem dados pessoais e abertura manual como alternativa. O botão “Falar pelo WhatsApp” da página 79 aponta para `https://wa.me/351912369148`; o usuário confirmou que a conta apresentada como “Respira E Cresce” é o destino correto destas campanhas. [Integração com FluentCRM](https://fluentforms.com/docs/fluentcrm-integration-with-fluent-forms/) · [Confirmação do formulário](https://fluentforms.com/docs/setup-form-submission-confirmation-message-in-fluent-forms/)
4. **Criar os dois pop-ups no GenerateBlocks Pro.** Reutilizar o padrão de painel acionado por clique da Cristiane e adaptar o estilo ao site da clínica. Inserir em cada painel o shortcode do formulário. Configurar abertura por clique, backdrop e fecho por ESC/clique fora. Por correção explícita do usuário em 2026-11-23, não criar nem exigir condições de exibição. Registar o ID de cada painel.
5. **Ligar os seis botões nas páginas.** Em cada uma, manter o texto **Agendar avaliação** nos três botões e trocar o destino `/contacto/` pelo acionador do painel correspondente. Verificar todos os seis botões em pré-visualização antes de aplicar. As revisões anteriores ficam disponíveis para restaurar os destinos originais se necessário.
6. **Validar o fluxo completo antes de encaminhar tráfego.** Testar o envio pelo pop-up, o registo no CRM, a fila interna para a receção e a abertura do WhatsApp. Registar a conversão de formulário uma única vez após o envio aceite e antes da navegação externa, sem dados pessoais no evento. Medir a abertura de WhatsApp à parte e acompanhar a consulta marcada no CRM. Configuração de conversões e campanhas Google Ads permanece fora do âmbito desta implementação.

## Critérios de teste

- Em desktop e telemóvel, os três CTAs de cada página abrem apenas o painel correto. Testar fecho, foco e teclado.
- Campos inválidos mantêm o painel aberto. Envio válido gera uma entrada, o contacto no CRM e a tag correta. Um contacto já existente preserva as suas outras tags e preferências.
- O envio gera um evento de conversão e abre o WhatsApp. Confirmar que a receção consegue atender um pedido mesmo sem mensagem do visitante e que há um caminho manual se o WhatsApp não abrir.
- Validar os dois percursos com dados de teste, a atribuição do anúncio, o aviso de privacidade e o encaminhamento da receção antes de publicar.

## Estado de implementação — 2026-11-23

- No FluentCRM de `clinicakidsefamily.pt`, existem as tags exatas `impl-optin` (ID 2) e `rest-optin` (ID 1). Não foram criadas listas, sequências nem campanhas.
- Estão publicados os formulários 3 (`KF · Avaliação de Implantes`, `[fluentform id="3"]`) e 4 (`KF · Avaliação de Restauração`, `[fluentform id="4"]`). Nome, telemóvel com Portugal por padrão e e-mail são obrigatórios; os rótulos permanecem associados e acessíveis, mas ficam visualmente ocultos com placeholders visíveis. O aviso solicitado é centralizado e não inclui link de política; o botão é centralizado, dourado e em maiúsculas. Ambos guardam a origem e redirecionam sem query string para `https://wa.me/351912369148`; a confirmação foi lida de volta após os ajustes e permaneceu igual.
- Os feeds nativos dos formulários 3 e 4 foram configurados no admin e lidos de volta: nome completo, e-mail e telemóvel mapeados; tags 2 e 1, respetivamente; sem lista, double opt-in, reativação forçada ou sequência. Ambos os formulários têm zero notificações de e-mail configuradas.
- Os overlays GB Pro 1024 (implantes/formulário 3) e 1025 (restauração/formulário 4) estão publicados, com trigger click, posição central, backdrop e fecho por ESC/clique fora. Ambos têm raio de 1,5 rem nos quatro cantos e botão de fecho `×` com `aria-label` “Fechar o formulário”; o CSS mantém os rótulos dos campos na árvore de acessibilidade e aplica o padrão dourado do botão do site. Condições de exibição não foram criadas, conforme correção explícita do usuário.
- As páginas publicadas receberam os seis acionadores nativos: página 125 usa `data-gb-overlay="gb-overlay-1024"` nos três botões; página 126 usa `data-gb-overlay="gb-overlay-1025"`. O texto e as classes dos CTAs foram preservados, o href `/contacto/` removido e o readback confirma três botões por página. Hashes: 125 `e863e104c6803fc2fdff7468263d2a37f233915f496a40c2f648127036f1e2ea`; 126 `97b85c8879ac437b6caf6015ea53da7de0e86b06e7de97afedaa33cad9023fa3`. Revisões anteriores aos acionadores: 1009 e 1010; revisões com a alteração: 1031 e 1032.
- O orquestrador confirmou visualmente abertura dos dois painéis e exibição dos campos nas duas páginas. Envios de fixture controlada nos dois formulários criaram temporariamente submissões e contatos com as tags corretas; ambos redirecionaram para `wa.me/351912369148`. As submissões 1/2 e contatos de teste 4831/4832 foram apagados; buscas posteriores retornam zero. Nenhuma mensagem foi enviada.
- A página Contacto publicada (ID 79) tem o botão “Falar pelo WhatsApp” com href `https://wa.me/351912369148`. A página de destino mostrou a conta “Respira E Cresce”, confirmada pelo usuário como correta para estas campanhas. O rodapé também apresenta o telefone `+351 916 209 737`; o usuário confirmou que o WhatsApp distinto é o destino correto.
- Não foram configuradas conversões Google Ads, campanhas, mídia, e-mails nem automações. O QA visual em desktop confirmou os dois pop-ups nas páginas 125/126, campos sem rótulos visíveis, aviso e botão centralizados, cantos arredondados e fecho por `×` em ambos; a árvore de acessibilidade expõe os nomes dos três campos. A verificação separada de layout móvel e navegação por teclado continua pendente.

[Mapa das campanhas Google Ads](https://docs.google.com/spreadsheets/d/1BzYX-mxwTFUfkDvT3AOP93J9gVvMZ8SC3wlmmtPYRA8/edit)
