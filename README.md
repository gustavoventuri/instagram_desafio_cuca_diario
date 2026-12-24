# Robô do @quebra.cuca.diario

Gera e publica 1 desafio por dia no Instagram (18:47, horário de Brasília) usando a API oficial.

- `gerador.py`: cria os desafios. São Reels "ache o diferente" (com cronômetro, som e revelação) e carrosséis de formas e de sequências. O próprio código confere as respostas.
- `publicar.py`: publica o próximo post da fila e atualiza o `estado.json`.
- `docs/media/NNN/`: é a fila. O que já estiver lá é publicado na ordem. Quando a fila acaba, o robô gera o próximo sozinho.
- Curiosidades (11:43): a tarefa semanal do Claude (sábado) escreve `conteudo/curiosidades-AAAA-MM-DD.json` com fontes e faz commit. Os arquivos são lidos em ordem de nome e o item k é a curiosidade #k; o `publicar.py preparar` renderiza a do dia com `curiosidades.py` em `docs/curiosidades/NNN/` (as que já estiverem lá são usadas como estão).
- `.github/workflows/`: `publicar.yml` roda todo dia, `renovar_token.yml` roda toda segunda e `testar.yml` é acionado manualmente.

## Configuração (uma vez só)

1. **O repositório precisa ser público**, porque o Instagram baixa as mídias de uma URL pública (servidas pelo jsDelivr direto do repositório). Não há segredos no código.
   *Settings → General → Change visibility → Public*
2. (não é mais necessário configurar o GitHub Pages)
3. **Token (usuário do sistema, não expira)**: em business.facebook.com → *Configurações* → *Usuários do sistema*:
   - Crie o usuário `quebra-cuca-bot` como Admin.
   - Em *Atribuir ativos*, dê a ele o **app** e o perfil do Instagram **@quebra.cuca.diario**, com controle total.
   - Clique em *Gerar token*, escolha o app, defina a expiração como **Nunca** e marque as permissões `instagram_basic` e `instagram_content_publish`.
4. **No GitHub** (*Settings → Secrets and variables → Actions*):
   - Na aba *Secrets*, crie `IG_TOKEN` com o token do passo 3.
   - Na aba *Variables*, crie `IG_USER_ID` com o ID do @quebra.cuca.diario. O ID aparece em business.facebook.com → *Configurações* → *Contas do Instagram*.
5. Em *Actions*, rode **Testar conexão com o Instagram**. Se aparecer "token ok - conta @quebra.cuca.diario", está tudo pronto.

## Uso no dia a dia

- Para publicar agora: *Actions → Publicar desafio do dia → Run workflow*, ou um commit alterando `diagnostico/publicar_agora.txt`.
- O último erro de publicação fica em `diagnostico/ultimo_erro.txt`.
- Para pausar: *Actions → Publicar desafio do dia → ⋯ → Disable workflow*.
- Para mudar o horário: edite o `cron` em `publicar.yml`. O horário é em UTC (Brasília = UTC−3).

## Respostas automáticas aos comentários (no celular, com o Mule)

Ficam na pasta `celular/` e rodam no Termux do celular servidor, usando o Mule (modelo local de ~3B):

- **Agenda:** a cada 10 minutos na 1ª hora depois do post, e 1 vez por hora até a 7ª hora.
- **Respostas neutras:** agradecem, incentivam e convidam a seguir. Nunca dizem se a pessoa acertou.
- **Marcação:** toda resposta começa com `@conta` da pessoa.
- **Filtros:** spam, links, ofensas e política são ignorados. Se o Mule gerar algo estranho, o robô usa uma frase pronta.

Depois da 7ª hora, quem cuida é o GitHub Actions (`comentarios.py`, em cada execução de `publicar.yml`): responde com
incentivo quem ficou sem resposta (até 72 h) e, no dia seguinte ao post, comenta a solução quando o `post.json` tem o
campo `solucao`. A API do Instagram não fixa comentários: isso é manual.

Instalação no Termux:
```
curl -fsSL https://raw.githubusercontent.com/gustavoventuri/instagram_desafio_cuca_diario/main/celular/instalar.sh | bash
nano ~/quebracuca/.env            # IG_TOKEN (precisa da permissão instagram_manage_comments)
cd ~/quebracuca && node responder.js --agora   # teste
tmux new-session -d -s quebracuca ~/quebracuca/laco.sh
```
O log fica em `~/quebracuca/respostas.log`.

## Rotina semanal (domingo à noite)

Todo domingo, por volta das 21h, uma tarefa agendada do Claude analisa `diagnostico/metricas.csv`, cria 14 Reels novos
(7 para as 11:43, em `docs/curiosidades/`, e 7 para as 18:47, em `docs/media/`) e faz commit direto na `main`.
O GitHub Actions publica 2 por dia. Os Reels são animados, feitos com `motion/` (regras de estilo em `motion/README.md`).
Para tirar um post, substitua a pasta dele antes do horário. Se apagar uma pasta de `docs/media/`, o robô gera um reserva
simples no lugar; se apagar uma de `docs/curiosidades/`, a publicação das 11:43 para até a pasta voltar.

## YouTube Shorts

Os Shorts são publicados **manualmente pelo Gustavo** no YouTube Studio: baixe `docs/shorts/NNN/short.mp4` e use o título e a descrição de `post.json`. O envio automático abaixo fica desligado.


- `shorts.py` junta uma abertura, a curiosidade do dia, o desafio do dia, um desafio bônus e o encerramento, somando cerca de 1 minuto. O resultado fica em `docs/shorts/NNN/`.
- `youtube.py` envia os Shorts pela YouTube Data API. Precisa dos segredos `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_REFRESH_TOKEN`.
- Projetos do Google Cloud não auditados só conseguem enviar vídeos **privados**. Enquanto a auditoria não for aprovada, publique os Shorts pelo YouTube Studio. Depois da aprovação, crie a variável `YT_PRIVACIDADE=public`.
