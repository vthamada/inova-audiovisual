@AGENTS.md

# Claude Code neste projeto

Este repositório mantém um pipeline audiovisual local-first para o Inova Diamantina. Preserve os contratos, decisões e gates existentes; não suponha que uma etapa esteja pronta porque uma skill a descreve.

## Antes de trabalhar

- Para qualquer tarefa com mídia, áudio, transcrição, pessoas, assets, composição, render ou publicação, invoque primeiro `/inova-audiovisual-governance` e depois a skill específica em `.claude/skills/`.
- Leia `README.md`, `SECURITY.md`, `config/pipeline.yaml` e a documentação/ADR/schema da etapa antes de alterar o fluxo correspondente.
- Trate referências visuais em `workspace/references/` como inspiração e análise. Elas não são assets licenciados, aprovados ou autorizados para composição ou publicação.
- Antes de analisar referências locais, leia `workspace/references/README.md` e confira os arquivos pelo manifesto SHA-256. O arquivo `pinterest_motion/sevenframes_hgh-vallarta_explainer`, sem extensão, é HTML e não deve ser tratado como vídeo.
- Para motion da marca, leia `DESIGN.md` e `assets/registry.yaml`. Pare antes de criar composição se os gates visuais estiverem pendentes.
- Preserve a política `network_policy: deny_by_default` para todo serviço externo. Pela ADR-0008, o Claude pode ler transcripts, legendas, edit plans, metadados e frames de material autorizado, desde que o treinamento esteja desligado na conta e cada uso com conteúdo real seja registrado sem conteúdo. Continuam bloqueados segredos, pessoas com autorização `denied`, material com menores e o envio a outros serviços, inclusive por MCP, navegador, busca web, artifacts ou documentos em nuvem. Não use `/feedback`, `/bug` ou `/share` com conteúdo real. Outra exceção é a emenda de adoção da ADR-0009: texto aprovado de roteiro, sem dado pessoal, pode ir à ElevenLabs, a pedido do usuário, para narração com voz pronta. A emenda de 2026-11-06 registra o plano pago e o treinamento desligado como declarações do usuário, e fixa o texto padrão de identificação: "Narração com voz sintética."
- Pela emenda 3 da ADR-0010, a criação é livre: imagem, vídeo gerado por IA, 3D, música, efeitos, pessoas fictícias de qualquer idade e logo animada ou estilizada. Peça imagens ao Codex em `workspace/imagens-ia/pedidos/` ou use as funções criativas da ElevenLabs (emenda de 2026-11-10 da ADR-0009), a pedido do usuário. Ficam só: pessoa real sem autorização escrita, conteúdo sexual ou degradante, ficção apresentada como registro real do Inova, obra ou marca de terceiros sem licença, dado pessoal, segredo ou mídia real com pessoas no prompt, identificação de IA na legenda, registro do asset e publicação pelo usuário.

## Skills e ferramentas

- As skills canônicas do projeto ficam em `.agents/skills/`; Claude Code usa os espelhos registrados em `.claude/skills/`. Consulte `.claude/README.md` antes de alterar qualquer skill e mantenha ambos sincronizados.
- HyperFrames é o único motor principal de composição aprovado no baseline. Não adicione outro motor, provider, modelo, plugin ou dependência sem avaliação e autorização documentadas.
- Instruções persistentes orientam o agente; não substituem validação de schemas, checks do CLI, integridade de hashes nem aprovação humana.

