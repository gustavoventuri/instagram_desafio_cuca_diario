# Reels animados

`motor.py` tem o desenho, o som e a renderização. `exemplos.py` tem os Reels #034 a #040, que servem de referência de qualidade.
Dependências: `pip install cairocffi cairosvg opencv-python-headless numpy`, ffmpeg e npm (os emojis são baixados na primeira vez).

## Regras do estilo (aprovadas pelo Gustavo em 23/12/2026)

1. **Regra dos 2 segundos:** a tarefa se entende num olhar. Nada de triângulos com números, contas ou telas cheias de letras.
2. **Movimento do primeiro ao último segundo.** Nunca um cartão parado com cronômetro.
3. **O quadro de 0,5 s é a capa:** título completo e a cena já visível.
4. **8 a 14 segundos.** Final com um convite curto para comentar, enviar ou salvar, dentro do vídeo.
5. **Sem números inventados** ("só 1% acerta", "só gênios").
6. Um visual próprio por Reel (paleta e cenário). Não repetir a mesma mecânica na mesma semana.
7. Texto importante entre y=250 e y=1550 (o resto fica sob os botões do Instagram). Nenhum personagem de marca ou filme.
8. Sem piscar a tela inteira. Trilha e efeitos só do `motor.py` (originais).
9. Quando a resposta não aparece no vídeo, a legenda diz que ela sai nos comentários no dia seguinte, e o `post.json` leva o
   campo `solucao` (uma frase curta, ex.: "o presente parou no gorro 3! 🎁"). O robô comenta sozinho.
