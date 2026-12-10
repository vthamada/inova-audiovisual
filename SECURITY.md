# Segurança

## Reporte

Não abra issue pública contendo mídia, dados pessoais, credenciais ou detalhes exploráveis. Comunique o responsável institucional por canal privado definido pela organização.

## Regras

- Segredos pertencem a variáveis de ambiente ou secret store, nunca ao Git.
- Rede e providers externos permanecem desabilitados por padrão. As exceções são o Claude no Claude Code, nos limites da ADR-0008, a narração com texto aprovado de roteiro na ElevenLabs, nos limites da ADR-0009, e os prompts criativos ao Codex e às funções criativas da ElevenLabs, nos limites da emenda 3 da ADR-0010.
- Logs não incluem tokens, conteúdo integral de falas ou dados pessoais desnecessários.
- Caminhos recebidos são tratados como não confiáveis e não podem escapar da raiz do projeto audiovisual.
- Subprocessos recebem lista de argumentos e não usam shell.
- Original, transcript, plano, captions, assets e preview são vinculados por hashes ao gate de aprovação.
- Asset sem origem, licença e aprovação é bloqueado.
- Dependências e modelos precisam de versão e licença registradas.

A política detalhada está em `docs/architecture/security-and-governance.md`.
