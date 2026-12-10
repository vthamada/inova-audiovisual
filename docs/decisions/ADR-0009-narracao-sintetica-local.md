# ADR-0009 — Narração institucional com voz sintética local

- Status: Aceito; ElevenLabs adotada para narração. A emenda de 2026-11-06 simplifica os requisitos, e a de 2026-11-10 libera as outras funções criativas
- Data: 2026-11-04; emendas em 2026-11-05, 2026-11-06 e 2026-11-10
- Decisores: equipe Inova Diamantina
- Aprovação: usuário, 2026-11-04
- Relacionados: ADR-0001, ADR-0004, ADR-0005 e `docs/architecture/security-and-governance.md`

## Contexto

O vídeo do Inova Explica sobre startups não depende de imagem de pessoas e terá narração. O escopo
do MVP excluía TTS e mídia sintética, e a política proibia fala sintética. O usuário decidiu usar voz
sintética e limitar a escolha a vozes executadas localmente.

## Emenda de 2026-11-24 — teste local com OmniVoice

O usuário autorizou em chat ("Pode usar o omnivoice com minha autorização") o uso do OmniVoice como motor local, alternativo à ElevenLabs. O motivo é a pendência sobre o plano da ElevenLabs.

- **Instalação:** fora do repositório, em `C:\Users\vtham\inova-audiovisual-estudos\omnivoice\`, num venv próprio com Python 3.12. Versões: `omnivoice==0.2.1`, `torch==2.8.0+cu128` e `transformers==5.24.0`, com lock em `requirements-lock.txt`. O modelo é `k2-fsa/OmniVoice`, fixado na revisão `3fc979d1cd72492cd679c5ac2611e0d7ac047ba1`, com cache local em `hf/`. A geração roda offline na GPU. O download do modelo foi a única conexão.
- **Licenças:** o código é Apache-2.0. Os pesos do modelo são **CC-BY-NC**: uso não comercial e com atribuição. O tokenizer de áudio que vem junto segue a Boson Higgs Audio 2 Community License. A autorização do usuário cobre instalar e testar. **Usar a voz numa peça publicada exige que o usuário registre por escrito que o uso do Inova é não comercial** e incluir a atribuição exigida. Até lá, as amostras são só estudo.
- **Uso permitido:** só o desenho de voz (`instruct`) e a voz automática. A clonagem continua proibida para vozes reais e não deve usar áudio da ElevenLabs como referência.
- **Teste:** 5 amostras com o texto narrado do vídeo 01, todas com a semente `20261124`: feminina adulta, feminina jovem, masculina adulta, masculina jovem e automática. Ficam em `amostras-video01/`, com `registro.json` e `SHA256SUMS.txt`. A pasta `escuta/` tem as versões normalizadas a −16 LUFS, junto com a narração da ElevenLabs como referência. Cada amostra tem cerca de 49 s, contra 63 s da ElevenLabs: o ritmo é mais rápido e pode ser ajustado com `speed`. Nenhuma tem silêncio acima de 1,2 s. Cada uma levou cerca de 10 min na RTX 3050 de 4 GB.
- **Evidência:** smoke test técnico de duração, loudness e silêncio. A inteligibilidade e a pronúncia ainda dependem da escuta do usuário. Não houve checagem por transcrição, porque o modelo Whisper do pipeline não está baixado.
- **Resultado da escuta (2026-11-25):** o usuário avaliou as 5 amostras: "Todas são vozes muito boas e que podemos usar". O OmniVoice passa a ser um motor aceito para narração, ao lado da ElevenLabs, e a escolha da voz fica para cada peça. Ficou pendente, para qualquer peça publicada, a declaração escrita do usuário de que o uso do Inova é não comercial, além da atribuição exigida pela CC-BY.
- **Declaração de uso não comercial (2026-11-25):** o usuário declarou em chat: "Sim, não comercial". O uso do Inova Diamantina fica registrado como não comercial para os fins da licença CC-BY-NC dos pesos. A declaração é do usuário, não é parecer jurídico. Se o uso mudar (patrocínio, venda, conteúdo pago), a voz do OmniVoice deixa de valer para as peças novas.
- **Créditos obrigatórios em peça publicada com OmniVoice:** além do texto padrão "Narração com voz sintética.", a descrição da publicação, ou a página de créditos do canal, deve trazer:
  - `Voz sintética gerada com OmniVoice (k2-fsa), modelo sob licença CC BY-NC.`
  - A frase exigida pela licença do tokenizer, já que o modelo o usa: `Built with Higgs Materials licensed from Boson AI USA, Inc., Copyright Boson AI USA, Inc., All Rights Reserved and Meta Llama 3 licensed under the Meta Llama 3 Community License, Copyright Meta Platforms, Inc., All Rights Reserved.` Essa licença exige uma licença ampliada acima de 100 mil usuários ativos por ano do produto ou serviço, o que não se aplica a vídeos publicados em canal.

## Emenda de 2026-11-10 — outras funções criativas

Pela emenda 3 da ADR-0010, o Claude pode usar, a pedido do usuário, as funções criativas do conector ElevenLabs além da fala: imagem, edição de imagem, vídeo, música e efeitos sonoros. Também pode criar voz nova por descrição (voice design), sem base em pessoa real. Continua proibido clonar ou imitar a voz de pessoa real sem autorização escrita dela, e enviar dado pessoal, segredo ou mídia real com pessoas. A transcrição e os agentes de conversa do conector seguem fora, porque não servem para criar peças.

## Emenda de 2026-11-06 — requisitos simplificados

O usuário pediu para tirar os impedimentos à publicação. Esta emenda prevalece sobre a emenda de adoção, que segue abaixo.

**Declarado pelo usuário em 2026-11-06, para a conta que gera as narrações:**

1. a conta está em plano pago;
2. o uso de conteúdo para treinamento está desligado.

Essas declarações valem para as narrações seguintes enquanto o usuário não informar mudança. Não precisam ser repetidas a cada peça.

**O que deixa de ser impedimento:**

- **Condições de uso da voz:** deixam de ser verificadas antes de publicar. O usuário assume que a voz da biblioteca pode ser usada nas peças do Inova. A conferência fica a critério dele.
- **Texto de identificação:** deixa de ser pendência, porque passa a ser este texto padrão, aplicado pelo agente na legenda de toda peça com narração sintética: "Narração com voz sintética." Quando houver imagens criadas com IA, acrescenta-se: "Ilustrações criadas com IA."
- **Roteiro aprovado:** basta a aprovação do usuário, que é o aprovador único das peças do Inova Explica.

**O que continua valendo:** enviar só texto aprovado, sem dado pessoal; usar só voz pronta, sem clonar nem criar voz; gerar só a pedido do usuário; registrar serviço, data, voz, modelo e hashes; levar o áudio ao `approval.json`; publicar só por ação humana.

## Emenda de 2026-11-05 — adoção da ElevenLabs

Depois do teste de escuta, o usuário adotou a ElevenLabs para a narração institucional. Esta emenda
prevalece sobre o restante do documento, somente nestes limites.

**Antes de gerar áudio para peça publicada, é obrigatório confirmar e registrar:**

1. conta em plano pago, cujo titular seja adequado ao uso institucional;
2. uso de conteúdo para treinamento desligado na conta;
3. condições de uso da voz escolhida, para este tipo de peça;
4. roteiro aprovado e afirmações revisadas por pessoa responsável;
5. texto padrão que identifica a voz sintética.

**Limites que continuam valendo:**

- enviar só o texto aprovado do roteiro, sem dado pessoal, e usar só voz pronta da biblioteca;
- não clonar nem criar voz, não usar outras funções do conector e não adotar outro serviço;
- sem fallback automático: cada geração precisa de pedido do usuário;
- não creditar pessoa como narradora nem atribuir a fala a alguém;
- registrar serviço, data, ator, voz, modelo, hashes de texto e áudio e, na peça final, levar o áudio ao
  gate de aprovação;
- publicação segue dependente de `approval.json` e de ação humana.

Motores locais permanecem como alternativa, sem aprovação até nova escolha. A exceção não altera
`network_policy: deny_by_default` para os demais serviços.

## Emenda de 2026-11-05 — teste com ElevenLabs

O usuário conectou sua conta da ElevenLabs e aprovou uma exceção. Esta emenda prevalece sobre as
proibições de serviço externo abaixo, somente nestes limites:

- **Finalidade:** teste de escuta. Publicar áudio gerado por esse serviço exige nova decisão, depois de
  confirmar plano, direitos de uso, termos, treinamento e retenção.
- **Dados:** só o texto do roteiro, sem dado pessoal. Nada de mídia, transcript, frames, nomes de pessoas
  ou metadados de projeto.
- **Função:** só geração de fala com voz pronta da biblioteca. Sem clonar ou criar voz, e sem usar agentes,
  transcrição, imagem, vídeo ou outras funções do conector.
- **Vozes de biblioteca:** podem derivar de locutores reais. A peça não atribui a fala a essas pessoas nem
  as apresenta como narradoras; a adoção de uma delas exige conferir suas condições de uso.
- **Controle:** sem fallback automático; cada uso precisa de pedido do usuário e consome créditos da conta.
- **Registro:** registrar serviço, data, ator, voz, modelo e hashes do texto e do áudio.

A exceção não vale para outros serviços e não altera `network_policy: deny_by_default`.

## Decisão

Permitir voz sintética **somente** para narração institucional de roteiro aprovado, gerada por motor
local e offline. O motor e a voz serão escolhidos por teste de escuta, com Kokoro v1.0 e Piper como
candidatos iniciais. Nenhum dos dois está aprovado até esse teste.

### Permitido

- narrador sem identidade real, em peças de explicação ou institucionais;
- ajuste de grafia só na entrada do motor, para corrigir pronúncia, sem mudar o roteiro publicado;
- alinhamento de legendas por Whisper local, sem reescrever o texto.

### Proibido

- serviço externo de voz, como fallback ou por qualquer outro caminho;
- imitar ou clonar pessoa real, inclusive integrantes da equipe;
- fazer a voz falar por entrevistado ou alterar fala real;
- usar voz sintética para fingir depoimento, testemunho ou declaração de uma pessoa ou instituição;
- gerar narração de texto ainda não aprovado para peça que será publicada.

### Condições

1. **Identificação:** toda peça publicada informa que usa voz sintética.
2. **Rastreabilidade:** registrar motor, versão, revisão do modelo, voz e parâmetros, além dos hashes do
   roteiro de entrada, do texto enviado ao motor e do áudio final.
3. **Provisionamento:** modelos ficam fora do Git, com origem, licença, revisão e hash registrados, e
   só são baixados com autorização. Depois disso, a geração roda sem rede.
4. **Aprovação:** o áudio passa por revisão humana e, na peça final, seus hashes entram no gate de
   aprovação. O schema atual de `approval.json` ainda não prevê esse campo.
5. **Dependências:** avaliar a licença do motor, das vozes e de componentes de fonemização, como
   `espeak-ng`, antes de adotar.

## Teste de escuta

- usar o roteiro completo, incluindo "startup", "Diamantina" e nomes institucionais;
- ouvir no celular, sem saber qual motor gerou cada amostra;
- avaliar pronúncia, naturalidade, clareza e tom institucional;
- registrar o resultado e os parâmetros na provisão do modelo.

Se nenhuma voz local passar, o resultado é adiar a narração ou publicar sem voz, com texto e legenda.
Isso não autoriza um serviço externo. Mudar essa regra exige nova decisão.

### Resultado de 2026-11-05

O usuário avaliou a amostra da ElevenLabs como bem melhor que as seis amostras locais (Kokoro e Piper).
Esse resultado é preferência de escuta com uma única amostra externa, que não foi cega. Ele não adota
a voz nem autoriza publicação.

- Voz: `m151rjrbWXbBqyq56tly`; modelo: `eleven_v4`.
- SHA-256 do texto: `6cda0e63a6d3dee81f75494b5a6bff49aac00dc9a35c252d659227351c247617`.
- SHA-256 do áudio de teste: `e6c86c7c9978c070283b53f7028882b19ea3a34ad5aac6ea78f3c8f297412b44`.

## Consequências

Positivas: sem envio de dados, sem chave de API, sem custo por uso, e com execução repetível.

Negativas: a qualidade em pt-BR não está comprovada. A documentação do Kokoro alerta que o suporte fora
do inglês pode ser limitado. Os motores acrescentam dependências e podem exigir ajustes de pronúncia.

## Pendências

- autorizar o download dos modelos do teste;
- executar e registrar o teste;
- definir em quais campos o áudio e seus metadados entram nos contratos do pipeline;
- definir o texto padrão de identificação da voz sintética.

## Referências

- [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [Vozes do Kokoro](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)
- [Vozes do Piper em pt-BR](https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR)
