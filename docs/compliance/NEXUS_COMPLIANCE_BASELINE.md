# Nexus Compliance — NCL-01 / NCL-02 (baseline interna v0.1)

Data: 2026-12-14. Estado: rascunho técnico, NÃO certifica conformidade e NÃO autoriza deploy. Escopo obrigatório de governança para todos os produtos, incluindo serviços internos e futuros; controles específicos podem ser não aplicáveis somente com justificativa e evidência. Nenhum dado real, credencial ou identificador pessoal deve entrar neste documento.

## Regras comuns de implantação
- Preservar main, migrations anteriores, dados, ACL/RLS, integrações, histórico e identidade visual. UI depende da aprovação de Larissa; nenhuma alteração no Daybreak. Não provisionar recursos pagos, não criar banco central de dados pessoais, não aplicar migrations nem publicar automaticamente. Testes sintéticos e isolados; preservar gates de homologação existentes.
- Evidência por controle: caminho/commit, ambiente, data, responsável, teste e resultado; estados PENDENTE, EVIDÊNCIA PARCIAL, VALIDADO ou NÃO APLICÁVEL JUSTIFICADO. Ausência de evidência não significa ausência de implementação. Não marcar VALIDADO com base apenas em README.
- Inventário de tratamento por finalidade: titular, categorias de dados, origem, destino, controlador/operador, base legal (art. 7 ou 11), necessidade, retenção e fundamento, descarte, acesso, fornecedor, país/mecanismo de transferência, risco e evidência. Confirmar papéis por operação e contrato, não por rótulo global. Não impor consentimento para execução contratual, obrigação legal ou relação de emprego; quando consentimento for a base, deve ser específico, livre, informado, comprovável e revogável.
- Documentos: aviso de privacidade por produto e contexto; termos/contrato e DPA conforme papéis; identificar fornecedor e canal; condições comerciais e renovação claras, cancelamento acessível e reembolso conforme contrato e CDC quando aplicável (não confundir cancelamento de operação com assinatura). Minutas exigem revisão jurídica; não publicar promessas não comprovadas.
- Cookies/SDK: inventariar cookies, storage, pixels, analytics, fontes/terceiros, permissões e tráfego antes de decidir aplicabilidade; bloquear rastreadores não necessários sujeitos a consentimento até escolha afirmativa, oferecer rejeição e revogação equivalentes; não criar banner fictício em produto sem rastreamento. Conferir declarações da loja conforme comportamento real.
- Aceites: distinguir ciência da política, aceite contratual e consentimento por finalidade. Registrar no backend quando aplicável versão/hash do texto, finalidade, decisão, instante, identidade/escopo mínimos e revogação; autorização server-side; nunca coletar dados excessivos nem presumir aceite retroativo.
- Direitos: canal de entrada, verificação proporcional de identidade, roteamento ao controlador, trilha restrita e prazos aplicáveis; resposta simplificada imediata ou completa em até 15 dias para confirmação/acesso nos termos do art. 19. Exportação autorizada, correção, bloqueio, anonimização/eliminação conforme hipótese legal e preservação de registros sujeitos a obrigação ou litígio; não excluir indiscriminadamente.
- Segurança: negar por padrão, RBAC/autorização contextual no servidor, RLS e grants em bancos PostgreSQL quando aplicável, isolamento em Storage, RPC, APIs, filas, cache, logs, exportações e jobs; testes negativos entre tenants e papéis, chaves só no servidor, criptografia adequada, rate limit e auditoria minimizada; proteger dados locais e backups; demonstrar restore e descarte no ciclo de backup.
- Fornecedores: confirmar entidade, finalidade, suboperadores, dados enviados, local de tratamento/transferência, contrato, retenção, exclusão e incidentes. Avaliar mecanismo conforme art. 33 e Res. ANPD 19/2024; localização do servidor sozinha não prova ausência de transferência.
- Incidentes: conter e preservar evidências mínimas, avaliar risco/dano relevante, operador comunica controlador sem demora injustificada; controlador comunica ANPD e titulares quando exigido, regra geral de 3 dias úteis a partir do conhecimento, observadas exceções legais/regulatórias. Registro dos incidentes inclusive não comunicados pelo prazo regulamentar aplicável; não divulgar segredos.
- IA: identificar interação automatizada quando pertinente, minimizar inputs, segregar memória/tenant, controlar retenção e fornecedores, prevenir prompt injection e vazamentos, disponibilizar atendimento humano quando apropriado, avaliar revisão de decisão exclusivamente automatizada que afete interesses nos termos do art. 20. Nenhuma aprovação automática de decisões sensíveis.
- Gate de release: inventário e bases legais revisados, avisos coerentes com comportamento real, contrato e fluxos aplicáveis revisados, testes de autorização e direitos aprovados, fornecedores/transferência avaliados, incidentes e rollback definidos. Não bloquear clientes existentes indiscriminadamente; alterações críticas tratadas por plano de risco aprovado e sem enfraquecer gates atuais.

## Fila de evidências
| Controle | Estado inicial | Evidência de aceite |
|---|---|---|
| NCL-01 escopo | EVIDÊNCIA PARCIAL | revisão completa dos arquivos e ambientes |
| NCL-02 inventário | EVIDÊNCIA PARCIAL | mapa por finalidade validado pelo responsável |
| NCL-03 privacidade | PENDENTE | política confrontada com código e tráfego |
| NCL-04 termos/DPA | PENDENTE | minuta revisada juridicamente e contrato aplicável |
| NCL-05 cookies/SDK | PENDENTE | inventário e teste antes/depois da escolha |
| NCL-06 aceites | PENDENTE | teste de versão, revogação e autorização |
| NCL-07 cobrança | PENDENTE | teste de preço, renovação, cancelamento e reembolso ou N/A motivado |
| NCL-08 direitos | PENDENTE | exercício sintético ponta a ponta |
| NCL-09 IA | PENDENTE | avaliação de uso/fornecedor e testes ou N/A motivado |
| NCL-10 auditoria | PENDENTE | evidência estática e operacional, parecer jurídico e aprovação |

## Referências oficiais
- LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
- CDC: https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- Comércio eletrônico: https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm
- Incidentes ANPD: https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis
- Transferência internacional: https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024

## Recorte do produto: nexus-bloqueio-mdm

- Finalidade preliminar: Gerenciamento de aparelhos corporativos.
- Categorias candidatas ao inventário (não exaustivas): Identificadores de dispositivo, políticas e PIN administrativo; câmera carimbada com GPS conforme README; transmissão e telemetria a verificar.
- Evidência inicial: README informa aviso permanente, PBKDF2 e assinatura; não prova ausência de coleta remota.
- Próximos testes e riscos específicos: Uso corporativo autorizado; aviso transparente de monitoramento e escopo; não tratar ciência como consentimento obrigatório; testar desprovisionamento autorizado, perda de aparelho, proteção de PIN e dados locais; inventariar permissões e impedir expansão a aparelhos pessoais sem avaliação.

Fonte inicial: https://github.com/gruponexuscorp/nexus-bloqueio-mdm/blob/main/README.md

Responsáveis a confirmar: responsável do produto e da operação, privacidade/jurídico, engenharia e segurança. Nenhum prazo de retenção comercial foi inventado; nenhuma prova remota foi executada nesta etapa.
