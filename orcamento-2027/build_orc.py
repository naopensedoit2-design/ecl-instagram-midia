import sys, asyncio
sys.path.insert(0, "/home/claude/ecl-prod/build")
from ecl import CSS
from playwright.async_api import async_playwright
D = "/home/claude/ecl-prod/orcamento"
EX = '<span class="mono" style="color:var(--acento)">Exemplo · dados fictícios</span>'
def head(n):
    return f'''<div class="hd"><p class="ecl-assin" style="font-size:20px;margin:0">Eu Casei de Lafer</p>
    <p class="mono" style="margin:0">Orçamento · ECL-2027-03</p></div>'''
def foot(n):
    return f'<div class="ft"><span class="mono">eucaseidelafer.com · @eucaseidelafer</span><span class="mono">{n} / 3</span></div>'
inclusos = ["Deslocamento do carro até o local, ida e volta","Veículo preparado e higienizado",
            "Tempo para as fotos junto ao carro","Acompanhamento do responsável pelo veículo",
            "Traje de motorista sob solicitação, sem custo"]
passos = [("Aprovação","Você confirma a proposta pelo WhatsApp."),
          ("Termo","Envia nome completo, CPF e endereço de quem assina, para o Termo Simplificado."),
          ("Sinal","O sinal de 40% por Pix reserva a data. Temos um só carro: cada data fica com um só casal."),
          ("Saldo","Os 60% restantes vencem 1 dia antes do evento.")]
style = '''
@page{size:A4;margin:0}
body{margin:0;background:#fff}
.pg{position:relative;width:210mm;height:297mm;overflow:hidden;page-break-after:always;background:var(--fundo);color:var(--tinta);font-family:var(--font-texto,Inter),Inter,sans-serif}
.pg:last-child{page-break-after:auto}
.in{position:absolute;left:19mm;right:19mm;top:17mm;bottom:22mm}
.mono{font-family:'IBM Plex Mono',monospace;font-size:8.5pt;letter-spacing:.06em;text-transform:uppercase}
.hd{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:10px;border-bottom:.5pt solid var(--tinta)}
.ft{position:absolute;left:19mm;right:19mm;bottom:11mm;display:flex;justify-content:space-between;color:var(--apoio)}
.t1{font-family:Fraunces,serif;font-weight:320;font-variation-settings:"SOFT" 70;font-size:34pt;line-height:1.02;margin:6px 0 0;font-style:italic}
.tx{font-size:11pt;line-height:1.45}
dl.fi{margin:18px 0 0;padding:0}
dl.fi div{display:flex;padding:7px 0;border-bottom:.5pt solid var(--fio);font-size:10.5pt}
dl.fi dt{width:42mm;font-family:'IBM Plex Mono',monospace;font-size:8.5pt;letter-spacing:.06em;text-transform:uppercase;color:var(--apoio);padding-top:2px}
dl.fi dd{margin:0}
ul.li{list-style:none;margin:8px 0 0;padding:0}
ul.li li{display:flex;gap:10px;padding:6px 0;border-bottom:.5pt solid var(--fio);font-size:10.5pt;line-height:1.4}
.fotos{display:flex;gap:5mm;margin-top:9mm}
.fotos img{width:calc(50% - 2.5mm);height:84mm;object-fit:cover;display:block}
.inv div{display:flex;justify-content:space-between;align-items:baseline;padding:8px 0;border-bottom:.5pt solid var(--fio);font-size:10.5pt}
.val{font-family:'IBM Plex Mono',monospace;font-variant-numeric:tabular-nums;font-size:10.5pt}
.tot{font-family:Fraunces,serif;font-weight:340;font-size:22pt}
.passo{display:flex;gap:12px;padding:7px 0;border-bottom:.5pt solid var(--fio);font-size:10.5pt;line-height:1.4}
.passo b{font-weight:500}
'''
capa = f'''<section class="pg" data-theme="verde" style="background:#12241B">
  <img src="file://{D}/capa.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,36,27,.72) 0%,rgba(18,36,27,0) 26%,rgba(18,36,27,0) 52%,rgba(18,36,27,.88) 82%,rgba(18,36,27,.96) 100%)"></div>
  <div class="in" style="color:#F0EFEA">
    <div style="display:flex;justify-content:space-between;align-items:baseline">
      <p class="ecl-assin" style="font-size:22px;margin:0;color:#F0EFEA">Eu Casei de Lafer</p>
      <p class="mono" style="margin:0;color:#F0EFEA">Orçamento · ECL-2027-03</p></div>
    <div style="position:absolute;left:0;right:0;bottom:4mm">
      <p class="mono" style="margin:0;color:#AEBDB1">MP Lafer 1980 · Serra Gaúcha</p>
      <h1 class="t1" style="font-size:46pt;font-style:normal;color:#F0EFEA;margin-top:10px">Ana &amp; Bruno</h1>
      <p style="font-family:Fraunces,serif;font-style:italic;font-weight:320;font-size:19pt;margin:6px 0 0;color:#F0EFEA">A chegada da noiva, sábado, 13 de março de 2027</p>
      <div style="display:flex;justify-content:space-between;margin-top:12mm;color:#AEBDB1">
        <span class="mono">Emitido em 22 de novembro de 2026 · válido por 15 dias</span>
        <span class="mono" style="color:#D39A5C">Exemplo · dados fictícios</span></div>
    </div></div></section>'''
p2 = f'''<section class="pg" data-theme="perola"><div class="in">{head(2)}
  <div style="display:flex;justify-content:space-between;margin-top:10mm"><p class="mono" style="margin:0;color:var(--acento)">Carro da noiva</p>{EX}</div>
  <h1 class="t1">A chegada</h1>
  <p class="tx" style="color:var(--apoio);margin:8px 0 0;max-width:150mm">A noiva chega à cerimônia no MP Lafer 1980 conversível, branco perolado, com tempo para as fotos junto ao carro.</p>
  <dl class="fi"><div><dt>Data</dt><dd>Sábado, 13 de março de 2027</dd></div><div><dt>Local</dt><dd>Gramado (RS) · local de exemplo</dd></div>
  <div><dt>Horário</dt><dd>16h30, chegada prevista</dd></div><div><dt>Tempo no local</dt><dd>Até 3 horas</dd></div></dl>
  <p class="mono" style="margin:9mm 0 0">Está incluso</p>
  <ul class="li">{"".join(f'<li><span class="val" style="color:var(--acento)">+</span>{i}</li>' for i in inclusos)}</ul>
  <div class="fotos"><img src="file://{D}/f1.jpg"><img src="file://{D}/f2.jpg"></div>
  <p class="mono" style="margin:6px 0 0;color:var(--apoio)">Imagens de ensaios anteriores com o carro</p>
  </div>{foot(2)}</section>'''
p3 = f'''<section class="pg" data-theme="perola"><div class="in">{head(3)}
  <div style="display:flex;justify-content:space-between;margin-top:10mm"><p class="mono" style="margin:0;color:var(--acento)">Investimento</p>{EX}</div>
  <div class="inv" style="margin-top:4mm">
    <div><span>Carro da noiva · a chegada</span><span class="val">R$ 2.400,00</span></div>
    <div><span>Subtotal</span><span class="val">R$ 2.400,00</span></div>
    <div><span>Desconto</span><span class="val">—</span></div>
    <div style="border-bottom:.5pt solid var(--tinta)"><span class="mono">Total</span><span class="tot">R$ 2.400,00</span></div></div>
  <p class="tx" style="color:var(--apoio);margin:5mm 0 0;font-size:10pt">Sinal de 40% por Pix para reservar a data e saldo de 60% até 1 dia antes. Proposta válida por 15 dias a partir da emissão. Horários ajustáveis conforme o roteiro do evento.</p>
  <p class="mono" style="margin:11mm 0 0;color:var(--acento)">Como reservar</p>
  <div style="margin-top:3mm">{"".join(f'<div class="passo"><span class="val" style="color:var(--acento);width:8mm">0{n}</span><span><b>{t}.</b> {d}</span></div>' for n,(t,d) in enumerate(passos,1))}</div>
  <div style="margin-top:14mm;background:#12241B;color:#F0EFEA;padding:10mm 9mm">
    <p style="font-family:Fraunces,serif;font-weight:320;font-size:26pt;line-height:1.05;margin:0">Um carro.<br><i>Uma data.</i></p>
    <p class="tx" style="margin:5mm 0 0;color:#AEBDB1;font-size:10pt">Respondemos pelo WhatsApp e ajustamos a proposta ao roteiro do casamento.</p>
    <p class="mono" style="margin:5mm 0 0;color:#F0EFEA">eucaseidelafer.com · @eucaseidelafer</p></div>
  </div>{foot(3)}</section>'''
html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{style}</style></head><body>{capa}{p2}{p3}</body></html>"
open(f"{D}/orcamento_2027_exemplo.html","w").write(html)
async def go():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await pg.goto(f"file://{D}/orcamento_2027_exemplo.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        await pg.pdf(path=f"{D}/Orcamento_2027_EXEMPLO.pdf", format="A4", print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(go()); print("pdf ok")
