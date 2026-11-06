@AGENTS.md

# Claude Code neste projeto

Este repositório mantém um pipeline audiovisual local-first para o Inova Diamantina. Preserve os contratos, decisões e gates existentes; não suponha que uma etapa esteja pronta porque uma skill a descreve.

## Antes de trabalhar

- Para qualquer tarefa com mídia, áudio, transcrição, pessoas, assets, composição, render ou publicação, invoque primeiro `/inova-audiovisual-governance` e depois a skill específica em `.claude/skills/`.
- Leia `README.md`, `SECURITY.md`, `config/pipeline.yaml` e a documentação/ADR/schema da etapa antes de alterar o fluxo correspondente.
- Trate referências visuais em `workspace/references/` como inspiração e análise. Elas não são assets licenciados, aprovados ou autorizados para composição ou publicação.
- Antes de analisar referências locais, leia `workspace/references/README.md` e confira os arquivos pelo manifesto SHA-256. O arquivo `pinterest_motion/sevenframes_hgh-vallarta_explainer`, sem extensão, é HTML e não deve ser tratado como vídeo.
- Para motion da marca, leia `DESIGN.md` e `assets/registry.yaml`. Pare antes de criar composição se os gates visuais estiverem pendentes.
- Preserve a política `network_policy: deny_by_default` para todo serviço externo. Pela ADR-0008, o Claude pode ler transcripts, legendas, edit plans, metadados e frames de material autorizado, desde que o treinamento esteja desligado na conta e cada uso com conteúdo real seja registrado sem conteúdo. Continuam bloqueados segredos, pessoas com autorização `denied`, material com menores e o envio a outros serviços, inclusive por MCP, navegador, busca web, artifacts ou documentos em nuvem. Não use `/feedback`, `/bug` ou `/share` com conteúdo real. A única outra exceção é a emenda de adoção da ADR-0009: texto aprovado de roteiro, sem dado pessoal, pode ir à ElevenLabs, a pedido do usuário, para narração com voz pronta. Antes de gerar áudio para publicação, confirme os requisitos dessa emenda.
- Pela ADR-0010 e suas emendas, imagem criada com IA, inclusive de pessoa fictícia, pode virar asset depois de rastreabilidade, identificação, registro e aprovação do usuário. Peça imagens ao Codex escrevendo em `workspace/imagens-ia/pedidos/`, só com descrição e texto aprovado de roteiro. Não peça pessoa real ou identificável, menores, registro falso de evento nem recriação da logo.

## Skills e ferramentas

- As skills canônicas do projeto ficam em `.agents/skills/`; Claude Code usa os espelhos registrados em `.claude/skills/`. Consulte `.claude/README.md` antes de alterar qualquer skill e mantenha ambos sincronizados.
- HyperFrames é o único motor principal de composição aprovado no baseline. Não adicione outro motor, provider, modelo, plugin ou dependência sem avaliação e autorização documentadas.
- Instruções persistentes orientam o agente; não substituem validação de schemas, checks do CLI, integridade de hashes nem aprovação humana.

