---
name: inova-codex-imagegen
description: Gerar imagens estáticas do Inova (fichas de personagem, cenas, line art, ilustrações) direto pelo Codex CLI da conta ChatGPT do usuário, sem chave de API, a partir de um pedido em workspace/imagens-ia/pedidos/. Usar quando o usuário pedir para gerar as imagens de um pedido pelo Codex sem colar o pedido no chat do Codex. Uma imagem por execução, com registro JSON e aprovação entre etapas.
---

# Imagens pelo Codex CLI

Adaptação do `codex-imagegen` (Adamdesgns, MIT, commit `f2727dbc849e9c00b859369e4a0a2fe7a6a18d32`; cópia completa em `C:\Users\vtham\inova-audiovisual-estudos\referencias-repos\codex-imagegen`). O script `scripts/imagegen.mjs` é o original, sem alterações (SHA-256 `5a62632e499e01438b2862d7ae9105268ccc319018ab14bc74ab189fc26ea355`). O `scripts/registrar.mjs` é do projeto.

## Antes de usar

- Aplique `inova-audiovisual-governance`. A base é a emenda 3 da ADR-0010: prompts criativos podem ir ao Codex. Esta skill só troca o meio (CLI em vez do chat); as regras de `workspace/imagens-ia/LEIA-ME-CODEX.md` continuam valendo inteiras.
- Gere só quando o usuário pedir. Cada imagem consome a cota do plano ChatGPT dele.
- Na primeira geração da sessão, ou depois de uma falha, rode `--doctor`.

## O que nunca vai ao Codex

Prompt e imagens de referência vão à OpenAI pela conta do usuário. Nunca envie:

- foto ou mídia real com pessoas (inclusive as fotos da Vesperata), nem nome ou descrição de pessoa real;
- dado pessoal, segredo, transcript ou frame de material real;
- obra ou marca de terceiros sem licença.

Referências permitidas: imagens já geradas para o projeto (como `pedidos/referencias/traco-panorama-diamantina.png`) e fichas aprovadas. Confira o SHA-256 de cada referência contra o pedido antes de enviar.

## Como gerar

1. Leia o pedido inteiro e o `LEIA-ME-CODEX.md`. Escreva o prompt de cada item num `.txt` em `workspace/imagens-ia/entregas/<pedido>/prompts/<id>.txt`, juntando o estilo comum, o personagem fixo e a descrição do item. Inclua o formato em palavras ("vertical 9:16"), "pessoas fictícias, ninguém real" e "sem texto, logos ou marca d'água".
2. Gere uma imagem por execução, com timeout do Bash de 600000 ms:

   ```
   node "<base da skill>/scripts/imagegen.mjs" --prompt-file <prompt.txt> --out workspace/imagens-ia/entregas/<pedido>/<id>.png --image <referência> --log workspace/imagens-ia/entregas/<pedido>/SOURCES.md --timeout-sec 540
   ```

   Use o Node 24 do projeto (`.tools/node-v24.18.0-win-x64/node.exe`). O script acha o Codex sozinho (app da Microsoft Store ou PATH); se não achar, passe `--codex <caminho do codex.exe>`. Não passe `--use-user-config`.
3. Leia a saída JSON. Use o campo `out` (o script nunca sobrescreve: cria `nome-2.png`). Códigos de erro: 2 Codex ausente, 3 login ou cota, 4 sem imagem (Codex recusou: mude uma coisa no prompt), 5 tempo esgotado.
4. Grave o registro do item:

   ```
   node "<base da skill>/scripts/registrar.mjs" --png <out> --pedido <pedido> --imagem <id> --prompt-file <prompt.txt> --ref <referência>
   ```

5. Abra a imagem com Read e confira contra o pedido: número de pessoas, texto ou logo indesejado, membros a mais, proporção, terço de cima livre quando pedido, estilo do traço. Diga ao usuário o que conferiu.
6. Pare nos pontos de aprovação do pedido (ex.: fichas antes das cenas). Para manter personagens, passe as fichas aprovadas com `--image`.

## Depois

- Imagem aprovada pelo usuário entra no `assets/registry.yaml` com origem, licença, prompt e SHA-256, como manda a ADR-0010. A aprovação é sempre do usuário.
- Mídia gerada fica em `workspace/` (fora do Git).

## Não instalados

Avaliados em 2026-11-24 e recusados (detalhes em `docs/architecture/external-motion-repositories-review-2026-11-23.md`): `stephenlzc/codex-image-gen` (sandbox `danger-full-access` por padrão), `ShalomObongo/codex-imagegen-mcp` (chama a API interna do ChatGPT com o token OAuth e roda por `npx` sem versão fixa) e `jomeswang/codex-imagegen-batch` (lote paralelo, sem a aprovação entre imagens, e baixa referências por URL).
