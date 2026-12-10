# Claude Code no Inova Audiovisual

`CLAUDE.md` importa as instruções compartilhadas de `AGENTS.md`. As seis skills de governança e workflow do projeto, mais as referências locais adaptadas `motion-prompt`, `inova-pixelfx`, `inova-animate-reference`, `inova-mg-styles-reference` e `inova-codex-imagegen`, ficam disponíveis ao Claude Code. As skills de produção de vídeo `inova-video-pipeline`, `inova-video-ideias`, `inova-video-luz-desenha`, `inova-video-voz-e-trilha` e `inova-video-edicao` ensinam outros agentes a criar e editar vídeos do Inova, sempre abaixo dos gates da governança.

## Fonte canônica das skills

`.agents/skills/<nome>/SKILL.md` continua sendo a fonte canônica usada pelos agentes do projeto. `.claude/skills/<nome>/SKILL.md` é o espelho de compatibilidade do Claude Code. Ao mudar uma skill, aplique a mesma mudança nos dois arquivos e confira os diffs. Os espelhos só adaptam referências de invocação de skills e orientações upstream específicas do Claude; não podem enfraquecer gates, contratos ou critérios de evidência.

## Conferência no Claude Code

- Rode `/context all` e confirme `CLAUDE.md` e `AGENTS.md` em **Memory files**.
- Digite `/` e confirme que aparecem as skills `inova-audiovisual-*`, `motion-prompt`, `inova-pixelfx`, `inova-animate-reference`, `inova-mg-styles-reference`, `inova-codex-imagegen` e as cinco `inova-video-*`.
- Como `.claude/skills/` foi criada depois que a sessão pode ter começado, rode `/reload-skills` e confirme as skills em `/skills`.
- Para carregar também o novo `CLAUDE.md` e as regras do projeto, inicie uma sessão nova na pasta do repositório e confira `/context all`.

Esta configuração não adiciona permissões automáticas, hooks, integrações externas ou providers. As permissões pessoais e organizacionais já definidas no Claude Code continuam valendo.
