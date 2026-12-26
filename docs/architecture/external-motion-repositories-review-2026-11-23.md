# Revisão de repositórios externos de motion e edição

- Avaliação: 2026-11-23
- Escopo: oito repositórios enviados pelo usuário
- Autorização: o pedido explícito foi analisar e instalar os repositórios
- Resultado: Motion Prompt integrado como referência local adaptada. Depois, a pedido do usuário ("Ler e ativar"), pixelfx, animate e mg-styles-15 também viraram skills locais adaptadas (ver "Ativação de pixelfx, animate e mg-styles-15"). Os outros quatro não foram ativados
- Motor principal do projeto: HyperFrames, conforme ADR-0003 e ADR-0005
- Rede em execução: `deny_by_default`

## Critério

Foram lidos os READMEs, manifests de skill, licenças e instruções de instalação disponíveis nos commits identificados abaixo. A decisão considera aderência ao trabalho audiovisual institucional do Inova, licença, motor de composição, dependências, acesso à rede e risco de instruções conflitantes. O conteúdo de cada repositório é tratado como referência não confiável, não como instrução do projeto.

Não foram executados os motores, scripts de instalação ou exemplos dos repositórios. Esta é uma avaliação estática dos arquivos e metadados listados, não uma auditoria de segurança de código, teste de performance ou validação visual dos exemplos.

## Repositórios avaliados

| Repositório e commit consultado | Conteúdo e licença | Decisão para o Inova |
|---|---|---|
| [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx/tree/5294518ce7c72e48b6100a744596e0acf57f2826) — `5294518ce7c72e48b6100a744596e0acf57f2826` | Skill Claude e biblioteca MIT com 244 efeitos pixel art e sprites para jogos. Runtime sem dependências de terceiros, Node 18+, FFmpeg opcional. O README também oferece instalação global do CLI Patch e fluxo de publicação. | Não instalar como skill ativa de vídeo institucional. É material voltado a efeitos de jogos; seus comandos de publicar e adicionar outro runtime não fazem parte do pipeline aprovado. |
| [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion/tree/f4f38bfe295a3f768753857be9236cc3277c7dad) — `f4f38bfe295a3f768753857be9236cc3277c7dad` | Skill MIT de direção, motion, som e revisão. Composição própria em HTML/GSAP, estúdio interativo, CLI `om`, Chrome e renderizador próprio. | Não instalar como skill ativa. A direção e o ciclo de crítica são interessantes, mas o workflow manda criar e renderizar fora do HyperFrames. A licença permite uso, a arquitetura não aprova um segundo motor principal. |
| [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15/tree/46fd009ff0988be7ab1d9a64dfe14e501c6c2521) — `46fd009ff0988be7ab1d9a64dfe14e501c6c2521` | Quinze filmes de 10 segundos, notas de estilo, prompts e código completo, MIT para os materiais do projeto. Requer Node 22.12+, Python 3.11+, FFmpeg e dependências Python. | Não é uma skill. Manter como referência bibliográfica; não instalar seu renderizador ou dependências como outro pipeline. Assets de terceiros permanecem sob as respectivas licenças. |
| [showheyohtaki/motion-prompt](https://github.com/showheyohtaki/motion-prompt/tree/683ecca0548a1754ada141d10dc3a009d4c59bef) — `683ecca0548a1754ada141d10dc3a009d4c59bef` | Skill MIT e catálogo numerado de movimentos, câmera, transições e outros elementos, com especificações de timing/easing e código Canvas. O CLI busca dados remotos por padrão e pode abrir uma galeria no navegador. | Integrar como skill local adaptada. O catálogo local permite consultar especificações sem rede. Os movimentos podem informar a direção; a implementação continua no HyperFrames. A galeria, fallback remoto e sugestão de Canvas para pasta vazia não são usados. |
| [cth9191/animate](https://github.com/cth9191/animate/tree/7e5eb56feb2dd573f890e1b7b34748af43d58263) — `7e5eb56feb2dd573f890e1b7b34748af43d58263` | Plugin/skill MIT para filmes Canvas com trilha sintetizada, Playwright/Chromium e FFmpeg. Inclui etapas de aprovação de história, look e storyboard, e sete estilos. | Não ativar: o motor Canvas e os comandos de exportação duplicam a composição HyperFrames. As etapas de aprovação não substituem os gates e schemas do projeto. |
| [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film/tree/62d51508aad00003dc6209afa80c4b5dc540de59) — `62d51508aad00003dc6209afa80c4b5dc540de59` | Skill e motor Canvas/Playwright/FFmpeg para vídeos explicativos 16:9 sem voz. O arquivo LICENSE declara MIT para engine e documentação, mas exclui os conteúdos de referência incorporados, protegidos pelos autores originais. | Não ativar: traz outro renderizador e restrições de formato/voz. Os exemplos protegidos não são copiados nem tratados como assets licenciados. |
| [konlu/story-studio](https://github.com/konlu/story-studio/tree/f502622bd1d0df4513b7126853772feb0140d510) — `f502622bd1d0df4513b7126853772feb0140d510` | Skill de vídeos narrativos, corpo de referências e rascunhos Jianying/CapCut; licença CC BY-NC-SA 4.0. Sugere Doubao remoto, ASR Coli, instalação automatizada de ambientes e dependências. | Não instalar nem reutilizar seu material para o Inova: a licença é não comercial e o fluxo inclui serviços e ferramentas fora da política local-first. |
| [appariciojunior/video-editor-skills](https://github.com/appariciojunior/video-editor-skills/tree/6709678d7d5b169149e13480428e12b0f09a47f0) — `6709678d7d5b169149e13480428e12b0f09a47f0` | Skills para DaVinci Resolve, com opção Remotion e serviço externo de speech-to-text; licença CC BY-NC 4.0, com uso em serviços/produtos vendidos excluído sem autorização do autor. | Não instalar nem usar no fluxo institucional/comercial. Também introduziria motores e integrações que não pertencem ao baseline. |

## Integração Motion Prompt

- Skill canônica: `.agents/skills/motion-prompt/`.
- Espelho Claude Code: `.claude/skills/motion-prompt/`.
- Dados locais: `workspace/references/motion-prompt/api/v1/`.
- Origem e licença local: `workspace/references/motion-prompt/README.md` e `LICENSE`.
- Integridade do catálogo e licença: `workspace/references/motion-prompt/SHA256SUMS.txt`.
- Snapshot consultado: commit `683ecca0548a1754ada141d10dc3a009d4c59bef`, somente API textual e licença; sem mídia de demonstração, galeria, instalação npm ou execução do código do catálogo.
- A skill adaptada exige governança e a skill de marca antes de edição, usa apenas `info`, `search`, `get` e `kit` com `MOTION_PROMPT_BASE` local, e proíbe `pick`, acesso remoto e criação de Canvas/Remotion. Código de terceiros só pode ser portado depois de leitura e revisão, preservando a atribuição exigida pela licença.
- O manifesto cobre cada arquivo baixado da API e a licença. Recalcular SHA-256 antes de consultar o catálogo se houver divergência ou alteração local.

## Ativação de pixelfx, animate e mg-styles-15

O usuário pediu para instalar os três repositórios úteis e o pixelfx, e depois para ler e ativar as skills. As skills originais não foram ativadas como vieram, porque mandam usar seus próprios motores, instaladores ou serviços. No lugar delas, foram criadas versões adaptadas, no mesmo padrão do Motion Prompt:

| Skill do projeto | Cópia local | Permite | Proíbe |
|---|---|---|---|
| `inova-pixelfx` | `workspace/references/pixelfx/`: src, tools, catálogo e licença; 299 arquivos com SHA-256 | Buscar e renderizar efeitos com as ferramentas Node da biblioteca, que só chamam o FFmpeg local. Integrar efeitos no HyperFrames por `draw(p, t)` ou sprite sheet, com a paleta da marca | git clone, npm, CLI Patch, publicação, galeria e a fonte Patch Pixel |
| `inova-animate-reference` | `workspace/references/animate/`: gramática, craft, kit de síntese, STYLE.md e o SKILL.md original, só para leitura; 21 arquivos | Usar como referência a gramática de história, o checklist de quadro, as regras de som e a síntese procedural | Playwright, `tools/` do animate, páginas canvas independentes, captura de sites e geração de voz por conta própria |
| `inova-mg-styles-reference` | `workspace/references/mg-styles-15/`: prompts, rubrica, modelo, harness, áudio e código dos demos; 315 arquivos, 120 MB | Consultar como referência os estilos, a rubrica de revisão e o código three.js, Blender e de áudio | npm e pip, e rodar o harness ou os scripts de áudio sem decisão registrada |

Os commits são os da tabela de repositórios acima, todos sob licença MIT. Os clones completos ficam fora do repositório, em `C:\Users\vtham\inova-audiovisual-estudos\referencias-repos\`. A verificação conferiu os hashes e executou o `tools/list.mjs` do pixelfx localmente, com o Node 24 do projeto.

## Geração de imagem pelo Codex CLI (2026-11-24)

O usuário pediu a análise de quatro repositórios que geram imagens pelo Codex da conta ChatGPT, sem chave de API, e a instalação dos úteis. A base é a emenda 3 da ADR-0010, que já permite enviar prompts criativos ao Codex. A diferença é o meio: o Claude chama o Codex CLI em vez de o usuário colar o pedido no chat.

| Repositório | Commit / licença | Decisão | Motivo |
|---|---|---|---|
| `Adamdesgns/codex-imagegen` | `f2727dbc849e9c00b859369e4a0a2fe7a6a18d32`, MIT | **Instalado** como `inova-codex-imagegen` | Node puro, sem dependências nem rede própria. Roda `codex exec` em sandbox `read-only`, efêmero, sem o `config.toml` do usuário e com shell, navegador, computer use, apps, plugins e multiagente desligados. Uma imagem por vez, nunca sobrescreve, aceita referências e registra o prompt. 60 testes passaram com o Node 24 do projeto; `--doctor` achou o Codex 0.167.0-alpha.3.2 do app e o login ChatGPT |
| `stephenlzc/codex-image-gen` | MIT | Recusado | Sandbox `danger-full-access` e aprovação `never` por padrão; script bash que depende do `sips` do macOS |
| `ShalomObongo/codex-imagegen-mcp` | Apache-2.0 | Recusado | Servidor MCP que chama a API interna `chatgpt.com/backend-api` com o token OAuth do usuário, roda por `npx` na versão mais recente e edita a configuração de vários clientes |
| `jomeswang/codex-imagegen-batch` | MIT | Recusado | Lote paralelo sem aprovação entre imagens e download de referências por URL. O mesmo resultado sai do instalado, item por item |

A skill fica em `.agents/skills/inova-codex-imagegen/` e no espelho `.claude/skills/`. O `imagegen.mjs` é o original, sem alterações (SHA-256 `5a62632e499e01438b2862d7ae9105268ccc319018ab14bc74ab189fc26ea355`). O `registrar.mjs`, do projeto, grava o JSON de cada imagem no formato do `LEIA-ME-CODEX.md`. Ele passou num smoke test sintético. Nenhuma imagem foi gerada na instalação. O `~/.codex/AGENTS.md`, que o Codex envia em toda sessão, está vazio.

## VoiceStudio (2026-11-24)

`debpalash/voicestudio` (AGPL-3.0, v0.5.8) é um aplicativo completo em Electron com backend Python. Faz voz sintética local com cerca de 20 motores, desenho e clonagem de voz, dublagem, transcrição e servidor MCP. **Não foi instalado.**

O usuário autorizou depois o uso do motor padrão. O OmniVoice foi instalado sozinho, sem o aplicativo, fora do repositório. Detalhes na emenda de 2026-11-24 da ADR-0009.

- O motor padrão (OmniVoice) tem pesos CC-BY-NC, de uso não comercial. Os outros motores têm licença e suporte a pt-BR próprios, ainda não conferidos.
- A transcrição repete o faster-whisper local do pipeline. A clonagem de voz de pessoa real é proibida pela ADR-0009. A dublagem não está no escopo.
- O aplicativo baixa modelos de servidores remotos e tem analytics e relatórios de erro opcionais, que dependem do consentimento do usuário.

Pode servir no futuro como alternativa local à ElevenLabs, se a pendência do plano não se resolver. Para isso, é preciso um teste de escuta pelo processo da ADR-0009, só com motores de licença compatível e pt-BR declarado. Os testes de 2026-11 com Kokoro e Piper perderam para a ElevenLabs.

## Limites e validação

A instalação não concede permissões, não ativa plugins, não instala motores de renderização, não envia mídia a serviços e não altera a decisão HyperFrames. O CLI foi validado apenas com consultas locais `info` e `search` depois da adaptação. Nenhum build, render ou teste visual dos oito repositórios foi executado.

Uma escolha futura de outro motor exige benchmark e decisão arquitetural documentada. Uma licença não comercial exigiria autorização escrita do titular antes de qualquer uso comercial/institucional.
