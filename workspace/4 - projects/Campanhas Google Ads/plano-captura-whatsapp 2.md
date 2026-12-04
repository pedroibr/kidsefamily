---
type: Implementation Plan
title: Captação de pedidos de avaliação e encaminhamento para WhatsApp
description: Plano para ligar as páginas de implantes e restauração ao Fluent Forms, FluentCRM e WhatsApp.
status: draft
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

| Serviço | Página publicada | Formulário novo | Tag do FluentCRM |
| --- | --- | --- | --- |
| Implantes | [Implantologia e reabilitação oral](https://clinicakidsefamily.pt/especialidades/implantologia-reabilitacao/) · WP 125 | KF · Avaliação de Implantes | `impl-optin` |
| Restauração e reabilitação | [Estética dentária e restauração](https://clinicakidsefamily.pt/especialidades/estetica-dentaria-restauracao/) · WP 126 | KF · Avaliação de Restauração | `rest-optin` |

Cada página tem três CTAs de avaliação com destino atual em `/contacto/`. O site da clínica já expõe o tipo de conteúdo de painéis GenerateBlocks. O Fluent Forms lista apenas os dois formulários de exemplo e o FluentCRM não devolveu tags nesta consulta.

## Implementação

1. **Criar as tags no FluentCRM da clínica.** Usar `impl-optin` e `rest-optin`, seguindo o padrão de código do serviço em minúsculas e sufixo `-optin`. Associar cada tag apenas ao formulário do respetivo serviço. O contacto existente deve receber a tag sem perder as anteriores ou ter o seu estado de subscrição alterado. A tag identifica a origem do pedido e não deve inscrever a pessoa em newsletter ou sequência.
2. **Criar dois formulários no Fluent Forms da clínica.** Uma etapa com nome, telemóvel e e-mail obrigatórios. Validar telefone com Portugal como padrão e permitir outros indicativos válidos. Mostrar os rótulos, o link da política de privacidade e uma nota curta de que a equipa vai usar os dados para responder ao pedido. Preservar no CRM a origem da campanha e os parâmetros de atribuição autorizados. Não pedir descrição clínica.
3. **Ligar cada formulário ao FluentCRM e à receção.** Mapear nome, telefone e e-mail. Criar ou atualizar o contacto pelo e-mail e acrescentar a tag correta. Configurar aviso interno ou fila de pedidos para a receção, com acesso à entrada e ao serviço. Validar se a integração preserva o estado de contactos existentes e se uma falha fica visível para recuperação pela entrada guardada no Fluent Forms. [Integração FluentCRM com Fluent Forms](https://fluentforms.com/docs/fluentcrm-integration-with-fluent-forms/)
4. **Criar dois painéis GenerateBlocks Pro.** Partilhar estilo e comportamento, com um shortcode e um identificador de painel por serviço. Trocar os três CTAs de cada página por botões que abrem o painel correspondente. Manter a copy **Agendar avaliação** nos CTAs e **Continuar para o WhatsApp** no envio. A introdução do painel esclarece que a equipa entrará em contacto e que também é possível iniciar a conversa pelo WhatsApp.
5. **Configurar o redirecionamento após o envio.** Usar como destino candidato o WhatsApp que já consta na [página de contacto da clínica](https://clinicakidsefamily.pt/contacto/), igual ao da referência. Confirmar com a receção antes de publicar. Usar um link fixo, com mensagem genérica opcional e sem inserir nome, telefone ou e-mail no URL. Prever um link manual quando a abertura falhar. A mensagem só chega à clínica se o visitante a enviar. [Confirmação e redirecionamento do Fluent Forms](https://fluentforms.com/docs/setup-form-submission-confirmation-message-in-fluent-forms/)
6. **Medir e validar.** Disparar a conversão de formulário somente após envio aceite, antes da navegação externa, sem dados pessoais nos eventos. A abertura do WhatsApp é uma ação secundária. A receção regista contacto efetuado e consulta marcada no CRM, juntando envios repetidos quando correspondem ao mesmo pedido. A receção deve iniciar o contacto se ainda não houver conversa, evitando duplo atendimento.

## Critérios de teste

- Em desktop e telemóvel, os três CTAs de cada página abrem apenas o painel correto. Testar fecho, foco e teclado.
- Campos inválidos mantêm o painel aberto. Envio válido gera uma entrada, o contacto no CRM e a tag correta. Um contacto já existente preserva as suas outras tags e preferências.
- O envio gera um evento de conversão e abre o WhatsApp. Confirmar que a receção consegue atender um pedido mesmo sem mensagem do visitante e que há um caminho manual se o WhatsApp não abrir.
- Validar os dois percursos com dados de teste, a atribuição do anúncio, o aviso de privacidade e o encaminhamento da receção antes de publicar.

[Mapa das campanhas Google Ads](https://docs.google.com/spreadsheets/d/1BzYX-mxwTFUfkDvT3AOP93J9gVvMZ8SC3wlmmtPYRA8/edit)
