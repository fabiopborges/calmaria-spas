"""Tela de chat local para demonstrar o assistente: python chat.py"""
import json
import os
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from langfuse import propagate_attributes
from langfuse.openai import OpenAI

from src.guardrails import promessas_proibidas, tem_dado_saude
from src.intent_classifier import classify_intent
from src.langfuse_client import langfuse
from src.llm import ASSISTANT_MODEL, load_prompt  # também carrega o .env
from src.pii_redaction import redact_pii

PORTA = int(os.getenv("CHAT_PORT", "8765"))
PROMPT = "prompts/assistente_improved.md"
client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"),
                base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"), timeout=60)


def responder(historico, sessao):
    """historico: [{'role': 'user'|'assistant', 'content': str}], terminando no cliente."""
    mensagens = [{"role": m["role"], "content": redact_pii(str(m["content"])[:2000])[0]}
                 for m in historico[-10:] if m.get("role") in ("user", "assistant")]
    pergunta = mensagens[-1]["content"]
    inicio = time.time()
    with propagate_attributes(trace_name="chat-local", session_id=sessao, user_id="demo-local",
                              tags=["assistente-spa", "chat-local"]):
        with langfuse.start_as_current_observation(name="chat-local", as_type="span",
                                                   input={"pergunta": pergunta}) as span:
            intencao = classify_intent(pergunta, ASSISTANT_MODEL)["predicted_intent"]
            r = client.chat.completions.create(
                name="generation", model=ASSISTANT_MODEL, temperature=0.2,
                extra_body={"thinking": {"type": "disabled"}},
                messages=[{"role": "system", "content": load_prompt(PROMPT)}] + mensagens)
            resposta = r.choices[0].message.content or ""
            alertas = []
            if intencao == "reclamar":
                alertas.append("Reclamação: encaminhar para uma pessoa")
            if any(tem_dado_saude(m["content"]) for m in mensagens if m["role"] == "user"):
                alertas.append("Dado de saúde: revisão humana (mascarado no trace)")
            if promessas_proibidas(resposta):
                alertas.append("Possível promessa na resposta: " + ", ".join(promessas_proibidas(resposta)))
            span.update(output={"resposta": resposta}, metadata={"intencao": intencao, "alertas": alertas})
            trace = langfuse.get_trace_url()
    langfuse.flush()
    return {"resposta": resposta, "pergunta_enviada": pergunta, "intencao": intencao,
            "alertas": alertas, "segundos": round(time.time() - inicio, 1), "trace": trace}


PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Calmaria Spas — chat local</title><style>
body{margin:0;font:15px/1.5 system-ui,sans-serif;background:#f3f1ec;color:#222;display:flex;flex-direction:column;height:100vh}
header{background:#2f5d50;color:#fff;padding:12px 20px}header small{display:block;opacity:.8}
main{flex:1;overflow:auto;padding:20px;max-width:760px;width:100%;margin:0 auto;box-sizing:border-box}
.m{padding:10px 14px;border-radius:12px;margin:8px 0;white-space:pre-wrap;max-width:85%}
.user{background:#2f5d50;color:#fff;margin-left:auto}.assistant{background:#fff}
.info{font-size:12px;color:#666}.alerta{background:#fff1d6;border-left:4px solid #d98a00;padding:6px 10px;margin:4px 0;font-size:13px}
form{display:flex;gap:8px;padding:12px 20px;max-width:760px;width:100%;margin:0 auto;box-sizing:border-box}
input{flex:1;padding:12px;border:1px solid #bbb;border-radius:8px;font:inherit}
button{padding:0 20px;border:0;border-radius:8px;background:#2f5d50;color:#fff;font:inherit;cursor:pointer}button:disabled{opacity:.5}
</style></head><body>
<header><b>Calmaria Spas</b><small>Assistente virtual com IA · demonstração local · use apenas dados fictícios</small></header>
<main id="log"></main>
<form id="f"><input id="q" maxlength="2000" autocomplete="off" placeholder="Pergunte sobre tratamentos, preços, agendamentos..." autofocus><button id="b">Enviar</button></form>
<script>
const log=document.getElementById("log"),q=document.getElementById("q"),b=document.getElementById("b");
const sessao="chat-local-"+Math.random().toString(36).slice(2,10);let hist=[];
function bloco(cls,texto){const d=document.createElement("div");d.className=cls;
  texto.split("**").forEach((p,i)=>{const n=document.createElement(i%2?"strong":"span");n.textContent=p;d.appendChild(n)});
  log.appendChild(d);log.scrollTop=log.scrollHeight;return d}
document.getElementById("f").onsubmit=async e=>{e.preventDefault();const t=q.value.trim();if(!t||b.disabled)return;
  q.value="";b.disabled=true;bloco("m user",t);const esp=bloco("info","Respondendo...");
  try{const r=await fetch("/chat",{method:"POST",headers:{"Content-Type":"application/json"},
        body:JSON.stringify({sessao,historico:[...hist,{role:"user",content:t}]})});
    const d=await r.json();if(!r.ok)throw new Error(d.erro);esp.remove();
    hist.push({role:"user",content:d.pergunta_enviada},{role:"assistant",content:d.resposta});
    bloco("m assistant",d.resposta);d.alertas.forEach(a=>bloco("alerta",a));
    const i=bloco("info",`intenção: ${d.intencao} · ${d.segundos}s`+(d.pergunta_enviada!==t?" · dados pessoais ocultados antes do envio":""));
    if(d.trace&&d.trace.startsWith("https://")){const a=document.createElement("a");a.href=d.trace;a.target="_blank";a.rel="noopener";a.textContent=" · ver trace";i.appendChild(a)}
  }catch(err){esp.textContent="Erro: "+err.message}
  b.disabled=false;q.focus();log.scrollTop=log.scrollHeight};
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def enviar(self, status, corpo, tipo="application/json"):
        dados = corpo.encode() if isinstance(corpo, str) else json.dumps(corpo).encode()
        self.send_response(status)
        self.send_header("Content-Type", tipo + "; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def local(self):
        # recusa nomes de host externos apontados para 127.0.0.1
        return self.headers.get("Host") in (f"127.0.0.1:{PORTA}", f"localhost:{PORTA}")

    def do_GET(self):
        if not self.local() or self.path != "/":
            return self.enviar(404, {"erro": "não encontrado"})
        self.enviar(200, PAGINA, "text/html")

    def do_POST(self):
        # exigir JSON impede que outro site envie mensagens pelo seu navegador
        if not self.local() or self.path != "/chat" or self.headers.get("Content-Type") != "application/json":
            return self.enviar(404, {"erro": "não encontrado"})
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            if not 0 < tamanho <= 100_000:
                return self.enviar(400, {"erro": "mensagem vazia ou grande demais"})
            pedido = json.loads(self.rfile.read(tamanho))
            if pedido["historico"][-1]["role"] != "user":
                raise ValueError("histórico inválido")
            self.enviar(200, responder(pedido["historico"], str(pedido.get("sessao", uuid.uuid4()))[:60]))
        except Exception as e:
            print("erro:", type(e).__name__, e)
            self.enviar(500, {"erro": "não foi possível responder; veja o terminal"})


if __name__ == "__main__":
    print(f"Chat em http://127.0.0.1:{PORTA}  (Ctrl+C para encerrar)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
