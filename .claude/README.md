# Claude Code no Inova Audiovisual

`CLAUDE.md` importa as instruções compartilhadas de `AGENTS.md`. As seis skills em `skills/` registram os workflows do projeto para Claude Code.

## Fonte canônica das skills

`.agents/skills/<nome>/SKILL.md` continua sendo a fonte canônica usada pelos agentes do projeto. `.claude/skills/<nome>/SKILL.md` é o espelho de compatibilidade do Claude Code. Ao mudar uma skill, aplique a mesma mudança nos dois arquivos e confira os diffs. Os espelhos só adaptam referências de invocação de skills e orientações upstream específicas do Claude; não podem enfraquecer gates, contratos ou critérios de evidência.

## Conferência no Claude Code

- Rode `/context all` e confirme `CLAUDE.md` e `AGENTS.md` em **Memory files**.
- Digite `/` e confirme que aparecem as skills `inova-audiovisual-*`.
- Como `.claude/skills/` foi criada depois que a sessão pode ter começado, rode `/reload-skills` e confirme as skills em `/skills`.
- Para carregar também o novo `CLAUDE.md` e as regras do projeto, inicie uma sessão nova na pasta do repositório e confira `/context all`.

Esta configuração não adiciona permissões automáticas, hooks, integrações externas ou providers. As permissões pessoais e organizacionais já definidas no Claude Code continuam valendo.
