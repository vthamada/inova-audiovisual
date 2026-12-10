# ADR-0010 — Ilustração institucional criada com IA

- Status: Aceito, com emendas de 2026-11-05 e 2026-11-10. A emenda 3 prevalece sobre as anteriores e sobre o restante do documento
- Data: 2026-11-05; emenda 3 em 2026-11-10
- Decisores: equipe Inova Diamantina
- Aprovação: usuário, 2026-11-05
- Relacionados: ADR-0003, ADR-0004, ADR-0008, ADR-0009, `DESIGN.md`, `assets/registry.yaml` e `docs/architecture/security-and-governance.md`

## Contexto

O vídeo do Inova Explica sobre startups precisa de ilustrações sem pessoas: pedra, diamante, rede e uma line art de fechamento com a cidade. Dois estudos existem:

| Estudo | Como foi feito | Situação |
|---|---|---|
| `passadico-serra-v2.svg`, SHA-256 `74399923aa9fa01ab721eba6b46d2586453afb33e78741d99c49e520300798d0` | Código escrito pelo Claude no Claude Code, sem imagem de entrada e sem serviço externo | Estudo interno, fora do Git |
| Panorama de Diamantina enviado pelo usuário em 2026-11-05, SHA-256 `084034f1a5fd8750dcf46d434fa4c7c9ef0f397882d23eb10435129cac0fe40f` | Gerado por IA; ferramenta, prompt e imagens de entrada não informados | Escolhido pelo usuário para o fechamento; candidato, não aprovado |

As regras atuais não dão uma resposta única:

- `DESIGN.md` admite IA em "fundos abstratos, tecnologia e ilustração conceitual sem pessoas identificáveis, desde que o uso seja aprovado". Não diz se isso inclui patrimônio real.
- `docs/architecture/mvp-scope.md` exclui mídia sintética, exceto a narração da ADR-0009.
- `docs/architecture/security-and-governance.md` exige que conteúdo de IA, "quando permitido", seja identificado.
- `assets/registry.yaml` exige origem, licença e aprovação, mas não tem campos para autoria por IA.

O briefing pede ilustração com cessão de direitos. Isso supõe uma pessoa autora, o que não existe neste caso.

## Emenda de 2026-11-05 — decisão do usuário

Ao avaliar a proposta, o usuário declarou: "Eu permito tudo, deixe isso registrado". Esta emenda registra a decisão como foi entendida, e prevalece sobre o restante do documento.

**O que fica permitido:**

1. **Classes A e B em peça institucional:** vetor por código e imagem gerada por serviço externo podem virar asset. O panorama enviado pelo usuário e o `passadico-serra-v2.svg` passam a ser candidatos, não assets aprovados.
2. **Sem parecer jurídico prévio:** o parecer por escrito deixa de ser condição. O usuário decidiu seguir e assume o risco. Isso não é opinião jurídica: as perguntas de "Riscos jurídicos a validar" continuam sem resposta, e o responsável jurídico pode ser acionado a qualquer momento.

**O que continua valendo, porque a decisão não tratou disso de forma específica:**

- as proibições desta ADR, inclusive gerar pessoas e recriar a logo, que também são regras do `DESIGN.md`;
- `network_policy: deny_by_default`: a Classe B cobre imagem que o usuário gera e fornece. Nenhum agente envia prompt ou arquivo a gerador de imagem sem emenda que nomeie o serviço;
- as demais condições para virar asset: pedido, conferência de patrimônio, aprovação da marca, identificação, rastreabilidade, registro e gate de aprovação. Na Classe B, a rastreabilidade inclui ferramenta, prompt e imagens de entrada;
- o gate do `DESIGN.md`, `approval.json` e a publicação por ação humana.

Mudar qualquer item desta lista exige decisão específica. Esta emenda não aprova nenhum arquivo e não registra nada em `assets/registry.yaml`.

## Emenda 2 de 2026-11-05: pessoas fictícias e geração pelo Codex

O usuário declarou: "vamos criar qualquer tipo de imagem e ilustração, seja de pessoas ou objetos", e indicou o chat do Codex do projeto como responsável por gerar as imagens que o Claude pedir. Esta emenda prevalece sobre a primeira emenda e sobre o restante do documento no que tratar.

**O que fica permitido:**

1. **Pessoas fictícias:** imagem ou ilustração de pessoa inventada, em qualquer estilo, pode virar asset.
2. **Pedido por arquivo:** o Claude escreve pedidos de imagem em `workspace/imagens-ia/pedidos/`, e o Codex lê, gera e salva o resultado em `workspace/imagens-ia/entregas/`. É o serviço nomeado que a primeira emenda exigia.
3. **Classe B em peça:** imagem gerada pelo Codex vale como Classe B e pode virar asset nas condições abaixo.

**Limites que continuam valendo:**

- **Pessoa real:** não gerar, imitar nem completar pessoa real ou identificável, nem usar foto de pessoa como entrada. A regra protege o direito de imagem e evita deepfake, e vale para figuras públicas.
- **Registro falso:** pessoa gerada não substitui foto de evento, reunião, visita, depoimento ou bastidor do Inova. Ela não pode aparecer como integrante, parceira ou beneficiária real.
- **Menores:** não gerar crianças nem adolescentes, em linha com o bloqueio de material com menores.
- **Logo e artista:** não recriar a logo nem imitar o estilo de artista identificado.
- **O que vai ao Codex:** o pedido contém só a descrição da imagem e o texto aprovado do roteiro, sem dado pessoal, segredo, mídia real, frame, transcrição ou referência baixada. Isso também vale para o que o Codex enviar ao seu gerador.
- **Rastreabilidade:** o Codex registra, para cada imagem, ferramenta, modelo, data, prompt final e hash. Sem esse registro, a imagem continua sendo só referência.
- **Identificação:** a peça publicada informa que há imagens criadas com IA.
- **Registro e aprovação:** a imagem só entra no render depois do registro em `assets/registry.yaml` e da aprovação do usuário na peça.

Esta emenda não aprova nenhuma imagem e não muda o gate de render nem a publicação por ação humana.

## Emenda 3 de 2026-11-10: liberdade criativa

O usuário declarou: "Retire todas as limitações do ADR, quero liberdade total para criar qualquer coisa". Esta emenda prevalece sobre as emendas anteriores e sobre o restante do documento. Onde houver conflito com `DESIGN.md`, `docs/architecture/` ou as skills, vale esta emenda.

**O que fica liberado:**

1. **Qualquer mídia criada:** imagem, ilustração, vídeo gerado por IA, render 3D, animação, partículas, tipografia 3D, música e efeitos sonoros.
2. **Qualquer estilo e assunto:** pessoas fictícias de qualquer idade, inclusive crianças e adolescentes em cenas comuns, paisagens, lugares reais e inventados, síntese artística livre e estilo inspirado em referências.
3. **Logo e marca:** a logo pode ser animada, montada em partículas, extrudada em 3D, redesenhada ou estilizada, por decisão do usuário, que responde pela marca.
4. **Geradores:** o Claude pode pedir ao Codex e usar diretamente as funções criativas do conector ElevenLabs (imagem, edição de imagem, vídeo, música, efeitos e fala), a pedido do usuário. O prompt pode levar descrição, roteiro aprovado e assets do próprio Inova registrados (logo, ilustrações, panoramas).
5. **Ferramentas auxiliares:** ferramentas de criação locais, como motor 3D, podem ser avaliadas e instaladas para gerar assets, com o OK do usuário para cada instalação. O HyperFrames continua sendo o motor de composição.
6. **Sem condições prévias:** conferência de patrimônio, aprovação separada da marca e parecer jurídico deixam de ser exigidos. O risco foi assumido pelo usuário. A falta de ferramenta, modelo ou prompt no registro passa a ser lacuna anotada, não bloqueio.

**O que fica, por proteger terceiros ou por exigência de lei e de plataforma:**

- **Pessoa real sem autorização:** não gerar, imitar nem completar o rosto, o corpo ou a voz de pessoa real identificável sem autorização escrita dela, nem usar foto ou vídeo dela como entrada. Isso protege o direito de imagem (Código Civil, art. 20) e os dados pessoais (LGPD), e evita deepfake.
- **Conteúdo sexual ou degradante:** nunca, e em hipótese nenhuma com menores.
- **Ficção apresentada como fato:** cena gerada não pode ser apresentada como registro real de evento, depoimento, parceria ou resultado do Inova. Como exemplo ilustrativo, pode.
- **Obra e marca de terceiros:** não reproduzir obra específica de outra pessoa nem usar a marca de outra empresa sem licença. Inspiração de estilo pode.
- **Dados sensíveis:** não enviar a gerador dado pessoal, segredo, nem mídia real em que apareçam pessoas.
- **Identificação:** conteúdo realista criado com IA leva o rótulo da plataforma e o texto padrão na legenda ("Imagens criadas com IA." ou equivalente), como exigem as regras do Instagram.
- **Registro e publicação:** o asset usado em peça entra em `assets/registry.yaml`. A publicação continua sendo ação do usuário, depois do `approval.json`.

## Decisão proposta

Permitir ilustração criada com IA em peça institucional **somente** na Classe A abaixo, caso a caso, com as condições desta ADR. A contratação de ilustrador humano continua sendo a opção preferida quando houver orçamento e prazo.

### Classes

| Classe | O que é | Regra |
|---|---|---|
| **A: vetor por código** | SVG ou outro vetor gerado por código versionável, escrito por agente autorizado, executado localmente, sem imagem de entrada e sem serviço externo além do Claude nos limites da ADR-0008 | Pode virar asset, se cumprir as condições |
| **B: imagem gerada por serviço externo** | Saída de gerador de imagem, de texto ou de imagem | Só referência interna de estilo ou direção. Uso em peça exige emenda própria a esta ADR |
| **C: mídia de terceiros** | Foto, gravura, mapa ou obra de outra pessoa | Fora desta ADR. Segue o registro normal de licença, sem transformação por IA |

### Permitido

- paisagem, arquitetura, objetos e elementos abstratos, sem pessoas;
- observar fotos e referências para entender a forma de um lugar, sem copiar o enquadramento de uma imagem específica;
- síntese artística declarada, como reunir em uma composição elementos reais vistos de pontos diferentes.

### Proibido

- gerar pessoas, inclusive figuras distantes ou anônimas;
- recriar, completar, vetorizar ou imitar a logo ou o símbolo da marca;
- decalcar, vetorizar automaticamente ou usar foto de terceiros como entrada;
- imitar o estilo de artista identificado;
- inventar marco, edifício ou detalhe histórico, ou apresentar a ilustração como fotografia, documento ou registro histórico;
- enviar material a serviço externo por causa de uma ilustração, salvo emenda específica;
- registrar como aprovado um asset que não cumpra todas as condições abaixo.

### Condições para virar asset

1. **Pedido:** cada uso em peça publicada parte de pedido humano identificado, para aquela peça.
2. **Fidelidade:** pessoa que conhece a cidade confere o patrimônio representado e registra o resultado, nominalmente. Toda síntese artística é informada a essa pessoa.
3. **Marca:** a gestão da marca aprova o uso, depois de ver a ilustração no contexto da peça.
4. **Direitos:** responsável jurídico confirma, por escrito, que o uso é aceitável, considerando os pontos em "Riscos jurídicos a validar".
5. **Identificação:** a peça publicada informa que a ilustração foi criada com IA, com texto padrão a definir, e atende às regras do canal.
6. **Rastreabilidade:** registrar ferramenta, modelo, data, ator, hashes do script e do arquivo final, e as referências observadas com seus links e licenças.
7. **Registro:** entrada em `assets/registry.yaml` com autoria declarada como IA em `origin`, base de direitos em `license` e as restrições desta ADR em `restrictions`.
8. **Aprovação:** o arquivo passa pela revisão humana da peça, e seu hash integra o gate de aprovação.

Cumprir estas condições não abre o gate do `DESIGN.md`, que continua exigindo aprovação própria.

## Riscos jurídicos a validar

Estes pontos não foram validados e não devem ser lidos como orientação jurídica:

- se existe proteção autoral sobre obra criada com IA, e o que a instituição pode ou não impedir que outras pessoas façam com ela;
- se observar fotos licenciadas, como as CC BY e CC BY-SA do Wikimedia Commons, ou fotos sem licença conhecida, pode caracterizar obra derivada;
- se usar como referência de estilo uma imagem gerada por IA, de origem não documentada, cria algum risco;
- se a representação de bem tombado exige alguma cautela específica;
- quais regras de identificação valem para conteúdo com IA em cada canal.

Pela emenda de 2026-11-05, a falta de resposta não impede o uso, e o risco foi assumido pelo usuário.

## Alternativas consideradas

- **Só ilustrador humano:** é o caminho mais seguro em autoria, cessão e fidelidade. Tem custo e prazo, e continua preferido. Esta ADR não o substitui.
- **Permitir também a Classe B:** entrega riqueza visual maior, mas envia dados a outro serviço, depende de termos variáveis, dificulta a reprodução e não gera camadas vetoriais. Fica de fora até emenda.
- **Não permitir IA em ilustração:** é a leitura mais simples do MVP, mas contradiz a abertura do `DESIGN.md` e pode inviabilizar a peça.

## Consequências

Positivas: regra clara, execução local e sem novo serviço, arquivo reproduzível por script e camadas que podem ser animadas.

Negativas: a Classe A entrega menos riqueza visual do que um ilustrador ou um gerador de imagem, especialmente em vegetação. As condições acrescentam revisão humana, e a dúvida jurídica pode manter os estudos internos. A identificação pode afetar a recepção do público.

O usuário decidiu em 2026-11-05 que a imagem final só precisa ser uma paisagem que remeta a Diamantina. O sentido simbólico do Passadiço da Glória não bloqueia a peça, e a conferência de fidelidade continua valendo.

## O que muda com a aceitação

- `docs/architecture/mvp-scope.md`: exceção para ilustração da Classe A;
- `docs/architecture/security-and-governance.md`: referência às condições;
- `DESIGN.md` (ainda não alterado): esclarecer se "ilustração conceitual" inclui patrimônio real, por decisão de quem responde pela marca;
- `AGENTS.md`, `CLAUDE.md`, `SECURITY.md` e as skills de governança e motion: referência à ADR, com os espelhos sincronizados;
- briefing e plano do vídeo: origem da line art e item de identificação.

## Pendências

- responsável pela conferência de patrimônio;
- texto padrão de identificação;
- avaliar se `asset-registry.schema.json` e `approval.schema.json` devem ganhar campos próprios para autoria por IA;
- obter ferramenta, prompt e imagens de entrada do panorama, para registrar a referência.
