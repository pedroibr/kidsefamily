---
type: Project
title: Tracking System — Status do setup
status: active
created: 2026-11-29
updated: 2026-11-29
---

# Tracking System — Clínica Kids & Family

Atualizado em 2026-11-29. Cliente `KF` · domínio `clinicakidsefamily.pt` · moeda EUR · DDI 351.

| Etapa | Estado | Configuração, evidência e próximo passo |
| --- | --- | --- |
| GTM | Em andamento | Conta `6408962708`, contêiner `289370602`, ID `GTM-P7J5X7M3`. Versão 3 publicada em 29/11/2026; workspace sem alterações pendentes na inspeção. Tags de Google Ads e n8n inspecionadas estão despausadas; entrega e gatilhos não validados. Revisar consentimento, referências herdadas e testes. |
| WordPress | Em andamento | GTM instalado no WPCode Header e Body. Captura IP: snippet WPCode 1040 ativo na clínica; o GTM também injeta `getIP`, que consulta api.ipify.org e emite `ip_captured`/`userIP`, podendo duplicar o evento. Verificar dataLayer, sincronismo e chegada ao n8n. |
| GA4 | Em andamento | Propriedade criada na conta Cristiane Martins, fluxo `16439771642`, ID `G-K5S2T8CJ2H`, fuso Portugal, EUR. Medição otimizada desativada. ID preenchido na constante GTM; porte pequeno provisório, lead e recebimento ainda não testados. |
| Meta | Pendente | Decisão atual: usar `Data Clínica`, ID `1611045649696602`, preenchido na constante do GTM. As configurações não exibem lista de permissão ou bloqueio configurada; recepção do domínio ainda não foi testada. Pixel está despausado na versão 3; configuração anteriormente inspecionada indicava consentimento fixo `True`, que precisa de revisão. API de Conversões pendente; tentativa anterior de gerar token falhou. As constantes de token Meta e GA4 continham marcadores na inspeção anterior; tags n8n estão despausadas. |
| Google Ads | Pendente | Conta `220-210-6497`; ID de conversão `AW-11082903513` preenchido no GTM. Ações e labels criados: Lead `Q3WRCO7D5sEdENnf3qQp` (ação `7922622958`, primária); Purchase `YqIYCJSc6cEdENnf3qQp` (`7922667028`); Checkout `v4hACJec6cEdENnf3qQp` (`7922667031`); Quiz `_hDQCJqc6cEdENnf3qQp` (`7922667034`); MQL `GKKDCJ2c6cEdENnf3qQp` (`7922667037`). As quatro últimas são secundárias. Em 29/11, ID e label de lead foram comparados diretamente entre Ads e GTM e coincidem; tabela GTM tem rótulos de checkout, compra e MQL, mas application, appointment e contact vazios e engaged é marcador. Falta quiz no GTM e validação dos gatilhos/recebimento. |
| Clarity | Em andamento | Projeto criado `zl92ewuq8f`. ID preenchido na constante GTM; tag despausada, ainda não validada. |
| Funnelytics | Pendente | Workspace confirmado `Cristiane e Clínica Kids e Family`, ID de tracking `3f441bff-4c1d-4a10-80de-69d80b0ea540`, preenchido no GTM. Tag despausada, recebimento não testado. |
| Formulários e CRM | Pendente | Fluent Forms 3, 4 e 5. Configurar gatilho de sucesso antes do redirecionamento para WhatsApp e conferir feeds FluentCRM. |
| Consentimento | Pendente | Rever banner, sinalização para cada plataforma e dados transmitidos antes de ativar as tags. |
| n8n e Supabase | Pendente | Usuário informa que o webhook n8n é compartilhado entre clientes e pediu para não modificar os workflows. Identificar o URL correto; qualquer credencial deve permanecer no servidor. |
| Testes e publicação | Pendente | Versão 3 publicada com tags Ads e n8n inspecionadas despausadas; validar consentimento, formulários, eventos e destinos. |

## Meta — roteiro para o próximo encontro com Cristiane

**Objetivo atualizado:** usar o conjunto `Data Clínica` (`1611045649696602`) para o site da clínica, deixando a API de Conversões para resolver com Cristiane. A versão 3 está publicada; validar disparo, consentimento e recepção.

- [ ] Cristiane entra com seu próprio perfil no Meta Business Suite e seleciona o portfólio proprietário **Dra. Cristiane Martins**, ID `895635807480281`. Em **Configurações → Usuários → Pessoas**, verificar se ela ou outra pessoa tem acesso total ao portfólio. O acesso total de Pedro ao portfólio **Pedro Raimundo Consultoria**, ID `1855340338057019`, não dá automaticamente acesso total ao portfólio proprietário.
- [ ] A pessoa administradora concede a Pedro (`pedro@pedroraimundo.com`) as permissões necessárias para gerenciar o conjunto `Data Clínica`, ou compartilha esse ativo com o portfólio de Pedro como parceiro e verifica se a Meta permite configurar a API. Confirmar que Pedro consegue editar o conjunto; não foi possível identificar os administradores pelo acesso atual.
- [ ] No **Gerenciador de Eventos → Data Clínica → Configurações → Permissões de tráfego – Sites**, confirmar se não há restrição ao domínio `clinicakidsefamily.pt`. Em 29/11 a tela não mostrava lista configurada, mas a recepção não foi testada.
- [ ] Na visão geral e em diagnóstico do Data Clínica, examinar eventuais restrições de compartilhamento de dados e eventos. A restrição observada anteriormente era do conjunto Site Cristiane Martins, não foi confirmada para Data Clínica.
- [ ] Configurar a API de Conversões do Data Clínica: a Meta mostrava conexão pendente e uma tentativa anterior de gerar token falhou com erro de associação comercial. Com o administrador, verificar a associação e as permissões, gerar credencial quando possível e configurá-la somente em ambiente de servidor protegido; não registrar tokens aqui nem publicá-los no GTM web. Não alterar os fluxos n8n sem nova orientação do usuário.
- [ ] Após completar a configuração e quando o usuário retomar os testes, validar separadamente o pixel, o envio pela API e a deduplicação dos eventos da clínica. Verificar consentimento, ativar as tags pertinentes e publicar apenas após a revisão geral do contêiner.

## Histórico e arquivos

- 2026-11-29: GTM e projeto Clarity criados após aceitação dos termos autorizada pelo usuário. GA4 e fluxo web criados.
- 2026-11-29: O template genérico foi recusado pelo GTM como formato inválido. O JSON local é sintaticamente válido, mas a causa da rejeição ainda não foi determinada.
- Rascunho local no projeto de desenvolvimento contém IDs conhecidos e tags pausadas. Não foi importado nem publicado. A estratégia atual é importar a matriz e configurar as constantes na interface do GTM.

Não registrar tokens, senhas, chaves secretas ou dados pessoais neste documento.

- 2026-11-29: Projeto criado no workspace da clínica; skill atualizada para usar o status do projeto quando solicitado. A versão publicada 187 do Luiz contém 58 tags, 37 gatilhos e 93 variáveis personalizadas.

- 2026-11-29: Importada cópia da versão 187 do Luiz com constantes específicas substituídas e tags pausadas; GTM confirmou 211 alterações. IDs GA4, Meta e Clarity preenchidos; DDI ajustado para 351. Revisar todas as referências e valores específicos do Luiz, inclusive labels e URLs em tags, variáveis e gatilhos, antes de ativar.

- 2026-11-29: Nova matriz genérica baseada no export publicado 187 passou na prévia de importação GTM (202 itens); teste cancelado sem aplicar ao workspace. Template antigo voltou a ser rejeitado; a troca apenas dos metadados principais não corrigiu a rejeição, cuja causa exata permanece desconhecida. A matriz nova não substitui a configuração já importada para a clínica.

- 2026-11-29: Revisão identificou gatilhos de MQL e engajamento específicos dos funis e vídeos do Luiz; permanecem no workspace com as tags pausadas. Seletores Thrive herdados não demonstram disparo correto dos Fluent Forms da clínica. Usuário adiou testes e consentimento.

- 2026-11-29: Decisão substituiu `Data Clínica` pelo dataset compartilhado `Site Cristiane Martins`. A conta atual não consegue editar a lista de domínios; a Meta reportou restrições de compartilhamento para esse dataset na visão geral, que precisam de revisão antes da ativação.

- 2026-11-29: Usuário voltou a escolher `Data Clínica` para o pixel no navegador e deixou a CAPI para o encontro com Cristiane. Constante GTM atualizada; nenhuma lista de domínios apareceu configurada; tag continua pausada e `Consent Granted (GDPR)` estava fixo como `True` na inspeção.

- 2026-11-29: Usuário publicou a versão 2. Verificado que constantes de API Meta e GA4 eram marcadores, sem tokens reais; tags de navegador e n8n inspecionadas continuam pausadas. Nenhuma alteração ou publicação adicional realizada.

- 2026-11-29: Confirmada versão 3 publicada e tags Ads e n8n despausadas; Ads ainda indica conversões aguardando recebimento. O ID e rótulo de KF - Lead coincidem entre Ads e GTM; faltam rótulos para application, appointment e contact e quiz não está mapeado.

- 2026-11-29: Referência Luiz WPCode `user ip data layer` ID 49588 emite `ip_captured`/`userIP` diretamente no HTML. Criada alternativa AJAX sem cache: na clínica ID 1040 ficou inativo por duplicar a tag GTM `getIP` já ativa; em cristianemartins.pt ID 939 foi ativado, script apareceu no HTML, endpoint retornou IP e WPCode não reportou erro. Falta validar dataLayer e envio n8n de ponta a ponta, inclusive ordem assíncrona e cabeçalhos de proxy confiáveis.

- 2026-11-29: A pedido do usuário, snippet 1040 reativado na clínica; snippet 939 segue ativo em cristianemartins.pt. Ambos usam evento/campo do Luiz; tag getIP existente da clínica pode produzir segundo evento e a validação integral segue pendente.
