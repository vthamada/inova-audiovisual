# Instruções locais

## Escopo e segurança

- Não execute `git init` e não crie repositório aninhado.
- Não mova código para o repositório do portal.
- Não processe ou publique mídia real sem autorização explícita.
- Não altere originais; trabalhe em cópias verificadas por SHA-256.
- Não envie arquivos a serviços externos com `network_policy: deny_by_default`. A única exceção é o Claude no Claude Code, nos limites da `docs/decisions/ADR-0008-llm-remoto-transcricoes-e-frames.md`; ela não vale para outros agentes ou serviços. O texto aprovado de roteiro, sem dado pessoal, pode ir à ElevenLabs para narração, nos limites da `docs/decisions/ADR-0009-narracao-sintetica-local.md`. Pela emenda 3 da ADR-0010, prompts criativos podem ir ao Codex e às funções criativas da ElevenLabs.
- Mídia criada com IA ou 3D segue a `docs/decisions/ADR-0010-ilustracao-com-ia.md`. Pela emenda 3, a criação é livre: imagem, vídeo, 3D, música, efeitos, pessoas fictícias de qualquer idade e logo animada ou estilizada. O Claude pede imagens ao Codex por arquivo em `workspace/imagens-ia/` e pode usar as funções criativas da ElevenLabs. Ficam só os limites que protegem terceiros: pessoa real sem autorização escrita, conteúdo sexual ou degradante, ficção apresentada como registro real do Inova, obra ou marca de terceiros sem licença e envio de dado pessoal, segredo ou mídia real com pessoas ao gerador.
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
