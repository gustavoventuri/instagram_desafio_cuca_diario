// Robo de respostas do @quebra.cuca.diario - roda no celular (Termux) usando o agente Mule (modelo local de ~3B).
//
// Agenda (o laco chama este script a cada 10 minutos):
//   1a hora depois do post: a cada 10 min | da 1a a 7a hora: 1x por hora | depois: ignora
// Respostas neutras: agradece, incentiva e convida a seguir, sem dizer se a pessoa acertou.
// Sem estado: antes de responder, confere se a conta ja respondeu aquele comentario.
//
// Uso: node responder.js            (respeita a agenda)
//      node responder.js --agora    (ignora a agenda; verifica posts das ultimas 7h)
'use strict'
const fs = require('fs')
const path = require('path')
const { spawn, execSync } = require('child_process')

const DIR = __dirname
const ENV = Object.fromEntries(
  (fs.existsSync(path.join(DIR, '.env')) ? fs.readFileSync(path.join(DIR, '.env'), 'utf8') : '')
    .split('\n').filter(l => /^\s*[A-Z_]+\s*=/.test(l))
    .map(l => { const i = l.indexOf('='); return [l.slice(0, i).trim(), l.slice(i + 1).trim().replace(/^["']|["']$/g, '')] }))
const cfg = k => process.env[k] || ENV[k] || ''

const IG_TOKEN = cfg('IG_TOKEN')
const IG_USER_ID = cfg('IG_USER_ID')
const REPO_RAW = cfg('REPO_RAW') || 'https://raw.githubusercontent.com/gustavoventuri/instagram_desafio_cuca_diario/main'
const PORTA = Number(cfg('MULE_PORTA') || 8096)
const API = 'https://graph.facebook.com/v25.0'
const MAX_POR_EXECUCAO = 25
const LOG = path.join(DIR, 'respostas.log')
const AGORA = process.argv.includes('--agora')

function log (msg) {
  const linha = `${new Date().toISOString().slice(0, 16).replace('T', ' ')}Z ${msg}`
  console.log(linha)
  fs.appendFileSync(LOG, linha + '\n')
}
const sleep = ms => new Promise(r => setTimeout(r, ms))

// ---------------------------------------------------------------- Instagram
async function ig (metodo, caminho, params = {}) {
  const p = new URLSearchParams({ ...params, access_token: IG_TOKEN })
  const url = metodo === 'GET' ? `${API}/${caminho}?${p}` : `${API}/${caminho}`
  const r = await fetch(url, metodo === 'GET' ? {} : { method: 'POST', body: p })
  const j = await r.json().catch(() => ({}))
  if (!r.ok) throw new Error(`Instagram ${r.status} em ${caminho}: ${JSON.stringify(j).slice(0, 400)}`)
  return j
}

// ---------------------------------------------------------------- Mule (llama-server sob demanda)
function acha (nomes, raizes) {
  for (const n of nomes) {
    try { const p = execSync(`command -v ${n}`, { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); if (p) return p } catch {}
  }
  for (const r of raizes) {
    for (const n of nomes) {
      try {
        const p = execSync(`find ${r} -maxdepth 6 -name "${n}" -type f 2>/dev/null | head -1`).toString().trim()
        if (p) return p
      } catch {}
    }
  }
  return ''
}

let servidor = null
async function ligaMule () {
  if (await muleOnline()) return
  const home = process.env.HOME
  const bin = cfg('LLAMA_SERVER') || acha(['llama-server'], [home])
  const modelo = cfg('MULE_MODELO') || acha(['Llama-3.2-3B-Instruct*.gguf', '*3B*Instruct*.gguf', '*3.5B*.gguf', '*3B*.gguf'], [home])
  if (!bin) throw new Error('llama-server nao encontrado (defina LLAMA_SERVER no .env)')
  if (!modelo) throw new Error('modelo do Mule nao encontrado (defina MULE_MODELO no .env)')
  servidor = spawn(bin, ['-m', modelo, '--port', String(PORTA), '--host', '127.0.0.1', '-c', '2048', '-t', '4'],
    { stdio: 'ignore' })
  for (let i = 0; i < 120; i++) { await sleep(1000); if (await muleOnline()) return }
  throw new Error('o Mule nao subiu em 120s')
}
async function muleOnline () {
  try { return (await fetch(`http://127.0.0.1:${PORTA}/health`)).ok } catch { return false }
}
function desligaMule () { if (servidor) { servidor.kill(); servidor = null } }

const RESERVAS = [
  'valeu por participar! 🧩 Amanhã tem desafio novo, fica de olho!',
  'obrigado pelo comentário! 🙌 Marca aquele amigo que se acha bom nisso.',
  'adoramos ver você por aqui! 🧠 Segue o perfil pra não perder o próximo.',
  'boa! 😄 Desafia um amigo e vê quem é mais rápido.'
]
// comentario que e so um palpite de resposta (coordenadas linha/coluna, "6/12", "C3", "linha 6 coluna 12")
// resposta simples: so o @ e um emoji de incentivo
const PALPITES = ['🔥', '🙌', '👏', '💪', '🚀', '⚡', '😎', '🤜🤛']
function pareceResposta (texto) {
  const t = String(texto || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[^\x20-\x7e]/g, ' ') // tira emojis
    .replace(/\b(resposta|minha|e|eh|na|no|linha|linhas|lin|coluna|colunas|col|l|c|x|y|posicao|quadrado|casa)\b/g, ' ')
    .replace(/\b[lc](?=\d)/g, ' ') // "L6 C12"
  if (!/\d/.test(t) || t.trim().length > 30) return false
  return /^[\s\d\/\\,;:.()\[\]\-xa-h]*$/.test(t)
}

const PROIBIDO = /(acert|errou|errad|corret|incorret|a resposta é|resposta certa|resposta correta|linha \d|coluna \d|#|https?:|www\.)/i

// garante que a resposta comece marcando a pessoa: "@conta, ..."
function marca (usuario, txt) {
  const t = String(txt || '').replace(new RegExp(`^\\s*@${usuario}\\b[\\s,:!-]*`, 'i'), '').replace(/@\w[\w.]*/g, '').replace(/\s+/g, ' ').trim()
  const corpo = t ? t.charAt(0).toLowerCase() + t.slice(1) : t
  return `@${usuario} ${corpo}`.trim()
}

function limpa (txt) {
  let t = String(txt || '').replace(/^["'\s]+|["'\s]+$/g, '').replace(/\s+/g, ' ')
  const frases = t.match(/[^.!?]+[.!?]*/g) || []
  t = frases.slice(0, 3).join(' ').trim().slice(0, 260)
  return t
}

async function mule (usuario, comentario, serie) {
  const tema = serie === 'curiosidades'
    ? 'O post é uma curiosidade do dia (um fato surpreendente). Reaja ao que a pessoa escreveu, mostre que a curiosidade também surpreendeu você e convide a pessoa a seguir para a próxima.'
    : 'O post é um desafio de lógica do dia. Reaja ao que a pessoa escreveu (tempo, dificuldade, dúvida, brincadeira), incentive e convide a marcar um amigo para competir.'
  const r = await fetch(`http://127.0.0.1:${PORTA}/v1/chat/completions`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      temperature: 0.7,
      max_tokens: 90,
      messages: [
        { role: 'system', content: `Você cuida do perfil de Instagram @quebra.cuca.diario, que posta desafios de lógica e curiosidades. Responda cada comentário em português do Brasil, em tom de conversa, simpático e animado, com 1 ou 2 frases curtas e no máximo 1 emoji. ${tema} Responda ao conteúdo do comentário de forma específica, sem frases genéricas. Não escreva o @ da pessoa (ele é adicionado depois). Nunca diga se a pessoa acertou ou errou, nunca revele respostas, não use hashtags nem links. Se for só um emoji ou elogio, agradeça com carinho.` },
        { role: 'user', content: 'Comentário: "achei em 3 segundos!"' },
        { role: 'assistant', content: 'Que rapidez! ⚡ Marca um amigo pra ver se ele bate esse tempo.' },
        { role: 'user', content: 'Comentário: "muito difícil esse, travei"' },
        { role: 'assistant', content: 'Esse era dos bons mesmo! 💪 Respira, tenta de novo com calma e volta amanhã pro próximo.' },
        { role: 'user', content: 'Comentário: "não sabia disso, que loucura"' },
        { role: 'assistant', content: 'Também fiquei de queixo caído quando descobri! 🤯 Segue o perfil que tem curiosidade nova todo dia.' },
        { role: 'user', content: `Comentário: "${comentario.slice(0, 300)}"` }
      ]
    })
  })
  if (!r.ok) throw new Error(`Mule respondeu ${r.status}`)
  const j = await r.json()
  return limpa(j.choices?.[0]?.message?.content)
}

// ---------------------------------------------------------------- filtros e agenda
function ignorar (texto) {
  const t = texto.toLowerCase()
  if (!t.trim()) return 'vazio'
  if (/https?:|www\.|\.com\b/.test(t)) return 'link'
  if (/\b(pix|ganhe|ganhar dinheiro|renda extra|seguidores grátis|promo|cupom|dm me|me chama|chama no direct|onlyfans|bet|aposta)\b/.test(t)) return 'spam'
  if (/\b(porra|caralho|merda|bosta|idiota|burr[oa]|lixo|fdp|puta|vagabund\w*)\b/.test(t)) return 'ofensa'
  if (/\b(lula|bolsonaro|eleição|eleições|partido|pt|pl)\b/.test(t)) return 'politica'
  return ''
}

function deveVerificar (idadeH, agora = new Date()) {
  if (idadeH < 1) return true
  if (idadeH < 7) return agora.getUTCMinutes() < 10
  return false
}

// ---------------------------------------------------------------- principal
async function principal () {
  if (!IG_TOKEN || !IG_USER_ID) throw new Error('defina IG_TOKEN e IG_USER_ID no .env')
  const estado = await (await fetch(`${REPO_RAW}/estado.json?t=${Date.now()}`)).json()
  const alvos = estado.publicados
    .filter(p => p.via === 'api' && p.media_id)
    .map(p => ({ ...p, idade: (Date.now() - Date.parse(p.quando)) / 3600e3 }))
    .filter(p => (AGORA ? p.idade < 7 : deveVerificar(p.idade)))
  if (!alvos.length) { console.log('nada a verificar agora (fora da agenda)'); return }

  const conta = (await ig('GET', IG_USER_ID, { fields: 'username' })).username
  let feitas = 0
  for (const p of alvos) {
    console.log(`verificando #${String(p.num).padStart(3, '0')} (publicado há ${p.idade.toFixed(1)}h)`)
    const dados = await ig('GET', `${p.media_id}/comments`, { fields: 'id,text,username,replies{username}', limit: '50' })
    for (const c of dados.data || []) {
      if (feitas >= MAX_POR_EXECUCAO) break
      if (c.username === conta) continue
      if ((c.replies?.data || []).some(r => r.username === conta)) continue
      const motivo = ignorar(c.text || '')
      if (motivo) { log(`#${p.num} ignorado (${motivo}) @${c.username}: ${JSON.stringify((c.text || '').slice(0, 60))}`); continue }
      if ((p.desafio || p.serie) !== 'curiosidades' && pareceResposta(c.text)) {
        const resp = marca(c.username, PALPITES[Math.floor(Math.random() * PALPITES.length)])
        await ig('POST', `${c.id}/replies`, { message: resp })
        log(`#${p.num} respondeu palpite @${c.username}: ${JSON.stringify((c.text || '').slice(0, 60))} -> ${JSON.stringify(resp)}`)
        feitas++
        await sleep(3000)
        continue
      }
      await ligaMule()
      let resp = ''
      try { resp = await mule(c.username, c.text || '', p.desafio || p.serie) } catch (e) { log(`Mule falhou: ${e.message}`) }
      if (!resp || resp.length < 8 || PROIBIDO.test(resp)) resp = RESERVAS[Math.floor(Math.random() * RESERVAS.length)]
      resp = marca(c.username, resp)
      await ig('POST', `${c.id}/replies`, { message: resp })
      log(`#${p.num} respondeu @${c.username}: ${JSON.stringify((c.text || '').slice(0, 60))} -> ${JSON.stringify(resp)}`)
      feitas++
      await sleep(3000)
    }
  }
  console.log(`${feitas} resposta(s) enviada(s)`)
}

principal()
  .catch(e => { log(`ERRO: ${e.message}`); process.exitCode = 1 })
  .finally(desligaMule)
