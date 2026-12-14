# NCL-03 a NCL-09 — caderno de implementação e minutas internas

Produto: nexus-bloqueio-mdm | Revisão 0.1 | 2026-12-14
**NÃO PUBLICAR como política definitiva.** Documento de trabalho, sem mudança de runtime, sem aprovação jurídica ou comprovação operacional. As políticas e contratos vigentes permanecem intactos. Campos desconhecidos devem ser resolvidos com evidência, nunca preenchidos por suposição.

## NCL-02 — registro de tratamento por operação

| Campo | Evidência preliminar / pendência |
|---|---|
| Finalidade candidata | Administração de dispositivos de propriedade da organização |
| Titulares candidatos | usuários de aparelhos corporativos e administradores |
| Categorias candidatas | identificadores técnicos, configuração, credenciais protegidas e possíveis dados de câmera/localização |
| Operação principal | restrição de uso corporativo |
| Origem, campos, armazenamento e destinatários | PENDENTE — confrontar telas, API, banco, Storage, logs, cache e tráfego |
| Controlador/operador | PENDENTE por finalidade e contrato; distinguir operação por instrução do cliente de administração própria |
| Base legal | PENDENTE por operação; art. 7 e, quando sensível, art. 11; avaliar necessidade e proporcionalidade |
| Retenção/descarte | PENDENTE por categoria, obrigação e contrato; preservar legal hold e backups |
| Fornecedores e transferência | PENDENTE — entidade contratada, subprocessadores, região, acesso remoto, mecanismo art. 33 |
| Evidência inicial | docs/compliance/NEXUS_COMPLIANCE_BASELINE.md e fontes nele referenciadas |

Replicar uma ficha por finalidade (serviço, autenticação, suporte, segurança, cobrança, comunicação, marketing e outras apenas quando existentes). Registrar responsável, versão, data, link/commit e aprovação. Não incluir registros reais de titulares, tokens ou dumps.

## NCL-03 — minuta de aviso de privacidade (texto-base interno)

O produto nexus-bloqueio-mdm destina-se a Administração de dispositivos de propriedade da organização. Esta minuta prevê informar de forma clara os dados pessoais efetivamente tratados, suas finalidades, a identidade e o contato do controlador, os destinatários, a duração do tratamento e os direitos do titular. Os papéis da Nexus e da organização contratante serão indicados por finalidade conforme contrato e operação real.

Os dados necessários à prestação do serviço não devem ser confundidos com dados opcionais para publicidade. A base legal será identificada para cada finalidade. Se houver tratamento de dados sensíveis, a hipótese do art. 11 será registrada separadamente. O compartilhamento se limitará a destinatários necessários e devidamente avaliados; eventual transferência internacional terá mecanismo aplicável documentado. A conservação observará finalidade, obrigações e hipóteses legais de retenção. A eliminação não será prometida quando a conservação for legalmente exigida.

O titular poderá solicitar confirmação, acesso, correção e os demais direitos previstos na LGPD, conforme aplicabilidade. O canal de privacidade deve ser confirmado e publicado; pedidos serão tratados de forma segura e, quando a Nexus atuar como operadora, encaminhados ao controlador responsável. Contato, razão social, CNPJ, endereço, prazos concretos, lista de fornecedores, cookies, coleta real e data de vigência devem ser validados antes de publicar esta minuta. Não substituir aviso existente sem comparação e revisão.

Recorte obrigatório: Confirmar coleta remota, aviso permanente, escopo de monitoramento, política de desprovisionamento e recuperação autorizada.

## NCL-04 — minuta de cláusulas contratuais e DPA

1. Objeto: o contrato identifica plano, funcionalidades contratadas, vigência, responsabilidades, suporte, preço total e forma de pagamento em quadro comercial aprovado. Nenhum serviço ou SLA é presumido.
2. Uso autorizado: contas individuais quando aplicável, sigilo de credenciais, acesso por função, vedação de uso ilícito, comunicação de incidentes e tratamento de dados conforme lei. Restrições não eliminam direitos legais do consumidor.
3. Dados: anexo de tratamento registra partes, papéis, objeto, duração, categorias, titulares, finalidade, instruções legítimas e bases legais pertinentes. Operador trata conforme instruções documentadas; comunica instrução potencialmente incompatível com a lei. Cada parte responde por suas obrigações legais.
4. Segurança: acesso mínimo, segregação, confidencialidade, controles de terceiros, resposta a incidentes e evidências proporcionais. Operador informa controlador sem demora injustificada; controlador avalia notificação legal.
5. Suboperadores: identificar fornecedores, condições de contratação, comunicação de alterações e obrigações equivalentes; documentar transferências e mecanismo válido. Não substituir cláusulas-padrão oficiais da ANPD por este resumo.
6. Direitos e encerramento: cooperar em solicitações verificadas, auditoria proporcional, devolução/exportação e descarte conforme contrato e lei; retenções obrigatórias documentadas, acesso limitado.
7. Comercial: indicar preço, impostos quando aplicáveis, periodicidade, renovação, reajustes, procedimento de cancelamento e reembolso, direito de arrependimento quando aplicável; disponibilizar contrato e confirmação. Não inventar política de multas ou reembolso.
8. Revisão: preservar direitos indisponíveis, evitar exclusão genérica de responsabilidade; preencher identificação das partes, foro adequado, SLA e anexos reais somente com aprovação jurídica/comercial.

## NCL-05 — cookies, SDKs e rastreadores

Inventário por superfície: nome, tipo (cookie/storage/SDK/pixel/fonte), domínio/fornecedor, finalidade, dados, duração, base, momento de inicialização, opção de recusa e mecanismo de revogação. Testar navegador limpo, recusa, aceitação granular, recarregamento e revogação. Quando consentimento for exigido, nenhum rastreador correspondente pode inicializar antes da opção afirmativa; não pré-marcar nem deduzir aceite da navegação. Se não houver rastreadores não essenciais, registrar evidência e avaliar necessidade de banner, sem criar falsa interface. Verificar SDKs e permissões móveis, declarações de loja e requisições a terceiros. Não instalar analytics.

## NCL-06 — contrato de registro de aceite (proposta, não implantado)

Evento mínimo: identificador opaco do titular/conta no escopo autorizado, tenant quando aplicável, tipo (ciência, contrato ou consentimento), documento e versão, hash SHA-256 do conteúdo efetivamente exibido, finalidade específica, decisão, horário do servidor, origem operacional minimizada e referência de evento anterior na revogação. Usar chave de idempotência vinculada ao escopo; identidade e tenant derivados da sessão no servidor, não confiados ao cliente. Eventos históricos não são sobrescritos; consentimento não concedido por padrão; revogação encerra tratamento futuro dependente daquela base, sem apagar indevidamente prova histórica. Nenhum aceite retroativo artificial. Implementar apenas após verificar schema, fluxo e impacto; migrations novas e reversíveis, sem alteração de migrations antigas. Testar acesso cruzado, concorrência, replay, revogação e usuários legados. Não bloquear login existente automaticamente.

## NCL-07 — contratação e cancelamento (aplicabilidade a confirmar)

Separar reserva/serviço operacional de assinatura da plataforma. Antes da contratação exibir fornecedor, preço total, periodicidade, renovação/reajustes, condições, atendimento e cancelamento. Disponibilizar comprovante e contrato conservável. Quando CDC e comércio eletrônico incidirem, garantir o exercício de arrependimento no prazo legal de sete dias conforme hipótese, pelo meio adequado e sem criar obstáculos; não impor regra única B2B/B2C. Registrar solicitação e confirmação, impedir renovação indevida, reconciliar cobrança/reembolso e preservar histórico. Não alterar cobrança existente sem identificar provedor, contrato e política aprovada.

## NCL-08 — procedimento interno de direitos

1. Receber pedido pelo canal validado, gerar protocolo opaco, identificar produto, tipo de direito e controlador. Não solicitar documento integral por padrão.
2. Verificar identidade/representação de forma proporcional; não revelar existência de dados antes da verificação quando isso expuser terceiros.
3. Encaminhar ao controlador quando operador; registrar prazo e responsável. Para confirmação/acesso, resposta simplificada imediata ou declaração completa em até 15 dias conforme art. 19; demais prazos conforme regra aplicável, sem generalização.
4. Exportar apenas escopo autorizado por canal seguro, excluir dados de terceiros, registrar decisão e fundamento. Correção/eliminação/bloqueio/anonimização conforme hipótese legal; preservar evidência fiscal, obrigações e litígio. Nenhuma exclusão automática genérica.
5. Responder com resultado, fundamento de restrições e canal de recurso; manter trilha mínima, acesso restrito e descarte da documentação auxiliar conforme política aprovada. Exercitar com dados sintéticos.

## NCL-09 — avaliação de IA

Inventariar se há IA, OCR ou decisões automatizadas por finalidade; fornecedor, modelo, dados enviados, logs, retenção, uso para treinamento, transferências e autorização. Não concluir N/A sem revisão. Minimizar dados e segredos; isolar tenant e memória, validar saída, impedir ações sem autorização, prever escalonamento humano e avaliar revisão de decisões exclusivamente automatizadas que afetem interesses (art. 20). Testar vazamento, prompt injection, falhas, opt-out e rastreabilidade. Nenhum envio real, ativação ou mudança de modelo por este documento.

## NCL-10 — incidente e teste de homologação

Conter, preservar evidência mínima, avaliar risco/dano relevante, registrar decisões; operador avisa controlador sem demora injustificada. Controlador comunica ANPD e titulares quando exigido, em regra três dias úteis do conhecimento, observadas regras específicas e exceções. Manter registro de incidentes pelo prazo regulamentar aplicável. Validar resposta a incidente e restore com simulação, testes de autorização e isolamento, evidências por ambiente e parecer jurídico. Não tocar no Daybreak, não publicar UI sem aprovação, não ativar runtime nem alterar produção.

Fontes oficiais: LGPD https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm ; CDC https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm ; Decreto 7.962/2013 https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm ; ANPD cookies https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_cookies_e_protecao_de_dados_pessoais ; incidentes https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis ; transferências https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados .

Estado: minutas e critérios preparados; nenhum controle promovido a VALIDADO. Próxima fase: inspeção de fonte e tráfego, validação de responsáveis, revisão jurídica e implementação específica isolada.
