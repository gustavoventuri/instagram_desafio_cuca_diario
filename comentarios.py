"""Comentarios automaticos do @quebra.cuca.diario no GitHub Actions.

1. Solucao: ~1 dia depois do post (20 a 72 h), comenta a solucao, se o post.json tiver o campo "solucao".
2. Incentivo: responde quem comentou e ficou sem resposta, entre 7 h e 72 h depois do post.
   As primeiras 7 h sao do robo do celular (celular/responder.js); aqui so entra o que ele nao respondeu.

Nunca responde duas vezes: confere no Instagram se a conta ja respondeu/comentou. As respostas sao neutras
(nao dizem se a pessoa acertou). O registro do Actions e publico: so imprime quantidades, nunca nomes ou textos.

Uso: python comentarios.py            -> executa
     python comentarios.py simular    -> so conta o que faria, sem comentar nada
"""
import random
import re
import sys
import time
import unicodedata
from datetime import datetime, timezone

import requests

import publicar as pub

SOLUCAO_DE, INCENTIVO_DE, ATE = 20, 7, 72   # horas depois do post
MAX_RESPOSTAS = 15                          # por execucao
INICIO_SOLUCAO = "✅ SOLUÇÃO"

TEXTOS = {
    "palpite": ["palpite anotado! 👀 Desafia um amigo pra ver se ele pensa igual.",
                "boa, já entrou no jogo! 🙌 Marca alguém pra comparar as respostas.",
                "resposta registrada! 🧩 Quem você chamaria pra tentar também?",
                "gostei da coragem! 💪 Será que seus amigos respondem o mesmo?"],
    "dificil": ["esse pega muita gente mesmo! 💪 Assiste mais uma vez com calma.",
                "respira e tenta de novo, você consegue! 🧠",
                "faz parte! 😅 Volta amanhã que tem revanche.",
                "tranquilo, o próximo é seu! 🚀"],
    "pergunta": ["boa pergunta! 👀 Dá mais uma olhada no vídeo com calma.",
                 "adorei a dúvida! 🧠 O que mais a galera acha?",
                 "hmm, essa rende conversa! 😄 Vê de novo e conta o que achou."],
    "risada": ["😂 rimos junto! Manda pra aquele amigo que também ia rir.",
               "😂 essa foi boa! Volta amanhã que tem mais.",
               "que bom que você se divertiu! 😄 Quem mais precisa ver isso?"],
    "geral": ["valeu por participar! 🧩 Amanhã tem desafio novo.",
              "que bom ter você por aqui! 🙌 Chama um amigo pra competir.",
              "obrigado pelo comentário! 🧠 Te espero no próximo.",
              "adoramos sua participação! 💜 Já segue pra não perder o de amanhã?",
              "você deixou o desafio mais legal! 🚀 Até amanhã."],
}


def simples(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


RUIM = re.compile(
    r"https?:|www\.|\.com\b|\b(pix|ganhe|ganhar dinheiro|renda extra|seguidores|promo|cupom|dm me|me chama|direct|onlyfans"
    r"|bet|aposta|divulg\w*|porra|caralho|merda|bosta|idiota|burr[oa]|lixo|fdp|puta|vagabund\w*|ridicul\w*|odei\w*"
    r"|lula|bolsonaro|eleicao|eleicoes|partido|pt|pl)\b")


def ignorar(texto):
    """Spam, links, ofensas e politica ficam sem resposta."""
    t = simples(texto)
    return not t.strip() or bool(RUIM.search(t))


def tipo(texto):
    t = simples(texto)
    if re.search(r"k{3,}|(ha|rs|he){2,}|😂|🤣", t):
        return "risada"
    if re.search(r"\b(dificil|travei|nao consegui|nao achei|errei|perdi|impossivel|desisto|nao sei)\b", t):
        return "dificil"
    if "?" in t:
        return "pergunta"
    if re.search(r"\d", t) or re.search(r"\b(um|dois|tres|quatro|cinco|achei|foi|e o|e a|coelho|cachorro|tartaruga|caracol)\b", t):
        return "palpite"
    return "geral"


def chama(metodo, caminho, **params):
    """Como pub.chama, mas lanca excecao em vez de encerrar: comentario nunca pode derrubar a publicacao."""
    params["access_token"] = pub.token()
    r = requests.request(metodo, f"{pub.API}/{caminho}", params=params if metodo == "GET" else None,
                         data=params if metodo != "GET" else None, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"API {r.status_code}: {(r.json().get('error') or {}).get('message', '')[:300]}")
    return r.json()


def comentarios_de(media_id):
    todos, depois = [], None
    for _ in range(6):
        extra = {"after": depois} if depois else {}
        j = chama("GET", f"{media_id}/comments", fields="id,text,username,replies.limit(50){username}", limit="50", **extra)
        todos += j.get("data", [])
        depois = j.get("paging", {}).get("cursors", {}).get("after") if j.get("paging", {}).get("next") else None
        if not depois:
            break
    return todos


def main(simular=False):
    e = pub.carrega_estado()
    agora = datetime.now(timezone.utc)
    conta = pub.conta()["username"]
    n = dict(posts=0, solucoes=0, incentivos=0, ignorados=0, erros=0)
    mudou = False
    for p in e["publicados"]:
        if p.get("via") != "api" or not p.get("media_id"):
            continue
        quando = datetime.strptime(p["quando"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        idade = (agora - quando).total_seconds() / 3600
        if not INCENTIVO_DE <= idade <= ATE:
            continue
        n["posts"] += 1
        try:
            coms = comentarios_de(p["media_id"])
            if p.get("solucao") and not p.get("solucao_em") and idade >= SOLUCAO_DE:
                ja = any(c.get("username") == conta and (c.get("text") or "").startswith(INICIO_SOLUCAO) for c in coms)
                if not ja:
                    n["solucoes"] += 1
                    if not simular:
                        chama("POST", f"{p['media_id']}/comments", message=f"{INICIO_SOLUCAO}: {p['solucao']}\n\nVocê acertou? Conta aqui 👇 E hoje tem desafio novo no perfil 🧩")
                if not simular:
                    p["solucao_em"] = agora.strftime("%Y-%m-%dT%H:%M:%SZ")
                    mudou = True
            usados = []
            for c in coms:
                if n["incentivos"] >= MAX_RESPOSTAS:
                    break
                if not c.get("username") or c["username"] == conta or any(r.get("username") == conta for r in c.get("replies", {}).get("data", [])):
                    continue
                if ignorar(c.get("text")):
                    n["ignorados"] += 1
                    continue
                op = TEXTOS[tipo(c.get("text"))]
                txt = random.choice([x for x in op if x not in usados] or op)
                usados.append(txt)
                if not simular:
                    chama("POST", f"{c['id']}/replies", message=f"@{c['username']} {txt}")
                    time.sleep(random.uniform(4, 9))
                n["incentivos"] += 1
        except Exception as erro:  # segue para o proximo post
            n["erros"] += 1
            print(f"::warning::comentarios do post {p.get('serie', 'desafios')} #{p['num']}: {str(erro).replace(pub.token(), '***')}")
    if mudou:
        pub.salva_estado(e)
    print(("SIMULACAO " if simular else "") + " ".join(f"{k}={v}" for k, v in n.items()))


if __name__ == "__main__":
    main("simular" in sys.argv[1:])
