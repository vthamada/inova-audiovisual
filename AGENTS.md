# Instruções locais

## Escopo e segurança

- Não execute `git init` e não crie repositório aninhado.
- Não mova código para o repositório do portal.
- Não processe ou publique mídia real sem autorização explícita.
- Não altere originais; trabalhe em cópias verificadas por SHA-256.
- Não envie arquivos a serviços externos com `network_policy: deny_by_default`. A única exceção é o Claude no Claude Code, nos limites da `docs/decisions/ADR-0008-llm-remoto-transcricoes-e-frames.md`; ela não vale para outros agentes ou serviços. O texto aprovado de roteiro, sem dado pessoal, pode ir à ElevenLabs para narração, nos limites da emenda de adoção da `docs/decisions/ADR-0009-narracao-sintetica-local.md`.
- Ilustração criada com IA só entra em peça nos limites da `docs/decisions/ADR-0010-ilustracao-com-ia.md` e de sua emenda: sem pessoas, sem recriar a logo e sem agente enviar nada a gerador de imagem.
- Não armazene segredos, mídia, modelos, caches ou renders no Git.
- Não crie composição HyperFrames antes da aprovação de `DESIGN.md` e dos assets.
- Não permita render final sem `approval.json` íntegro.

## Toolchain

- Use Python 3.12 no `.venv`.
- Use Node 24 LTS e dependências npm locais.
- No PowerShell, use `npm.cmd` e `npx.cmd`; scripts `.ps1` podem ser bloqueados pela política do host.
- Nunca presuma qual FFmpeg está no `PATH`; valide caminho e versão.

## Verificação obrigatória

Após mudanças Python: pytest, Ruff e mypy. Após mudanças HyperFrames: doctor e, quando houver composição, lint, validate e inspect antes de preview/render.

Toda conclusão deve distinguir teste estrutural, smoke test sintético e validação com material real autorizado.
