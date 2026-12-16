import os
D='/home/user/etc/thais-instagram/artes/lote-01'
H='<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../thais.css">\n'
TOTAL=7
def rod(n,claro=False):
    return f'<div class="rodape"{" style=\"color:var(--linho)\"" if claro else ""}><span>@thaisohnezorge</span><span>{n:02d} / {TOTAL:02d}</span></div>'
pages={}
pages['carrossel-01-capa']=f'''<div class="arte">
  <div class="arco" style="left:150px;top:170px;width:780px;height:1180px;background:var(--areia)"></div>
  <div class="ramo" style="left:770px;top:120px;width:190px;height:380px;background:var(--salvia);transform:rotate(18deg)"></div>
  <p class="kicker abs" style="left:150px;top:110px;color:var(--terracota)">Fé &amp; família</p>
  <div class="abs" style="left:230px;top:380px;width:640px">
    <p class="titulo" style="font-size:150px">5 hábitos simples</p>
    <p class="titulo" style="font-size:78px;margin-top:34px;color:var(--terracota)"><em>para ter Deus no centro da sua família</em></p>
  </div>
  <p class="mao abs" style="right:150px;bottom:170px;font-size:64px;color:var(--oliva);transform:rotate(-4deg)">arrasta →</p>
  {rod(1)}
</div>'''
habitos=[
 ("Orar juntos antes de dormir","Não precisa ser longa. Dois minutos de mãos dadas, agradecendo pelo dia, ensinam mais do que muitos sermões.","vale oração de uma frase de cada um ♡"),
 ("Ler um versículo à mesa","Escolham um versículo por semana e leiam juntos no café ou no jantar. Repetir a Palavra é como plantar.","escreve num papel e cola na geladeira!"),
 ("Agradecer em voz alta","Gratidão dita em voz alta muda o clima da casa. Cada um conta uma coisa boa que Deus fez no dia.","até nos dias difíceis tem algo ♡"),
 ("Pedir perdão primeiro","Filhos aprendem a pedir perdão vendo os pais fazerem isso. Humildade também se ensina pelo exemplo.","começa por você, mamãe e papai"),
 ("Servir juntos","Um bolo para o vizinho, uma visita a quem está sozinho, uma ajuda na igreja. Fé que vira ação une a família.","amor que sai de casa volta multiplicado"),
]
for i,(t,c,m) in enumerate(habitos,1):
    n=i+1
    pages[f'carrossel-{n:02d}-habito-{i}']=f'''<div class="arte">
  <div class="arco" style="right:-140px;top:-260px;width:560px;height:760px;background:var(--rosa);opacity:.55;border-radius:0 0 999px 999px"></div>
  <p class="num abs" style="left:96px;top:150px">{i}</p>
  <div class="abs" style="left:100px;top:520px;width:860px">
    <p class="titulo" style="font-size:92px">{t}</p>
    <div class="fio" style="margin:52px 0 48px;color:var(--terracota)"></div>
    <p class="corpo" style="width:720px">{c}</p>
  </div>
  <p class="mao abs" style="left:100px;bottom:170px;font-size:54px;color:var(--oliva);transform:rotate(-2deg)">{m}</p>
  <div class="ramo" style="right:90px;bottom:150px;width:150px;height:300px;background:var(--salvia);transform:rotate(-14deg);opacity:.8"></div>
  {rod(n)}
</div>'''
pages['carrossel-07-final']=f'''<div class="arte" style="background:var(--oliva);color:var(--linho)">
  <div class="arco" style="left:140px;top:150px;width:800px;height:1200px;background:#68704F"></div>
  <div class="ramo" style="left:470px;top:200px;width:140px;height:280px;background:var(--areia);opacity:.9"></div>
  <div class="abs" style="left:200px;top:540px;width:680px;text-align:center">
    <p class="titulo" style="font-size:66px;line-height:1.14"><em>“Se o Senhor não edificar a casa, em vão trabalham os que a edificam.”</em></p>
    <p class="kicker" style="margin-top:44px;font-size:22px;opacity:.85">Salmos 127:1 · ARA</p>
  </div>
  <p class="mao abs" style="left:0;right:0;bottom:170px;text-align:center;font-size:54px;color:var(--rosa)">salva e escolhe um hábito para começar esta semana ♡</p>
  {rod(7,True)}
</div>'''
pages['post-versiculo-josue']='''<div class="arte" style="background:var(--areia)">
  <div class="arco" style="left:170px;top:190px;width:740px;height:990px;background:var(--oliva)"></div>
  <div class="ramo" style="left:250px;top:160px;width:150px;height:300px;background:var(--terracota);transform:rotate(-22deg)"></div>
  <div class="ramo" style="right:250px;top:160px;width:150px;height:300px;background:var(--terracota);transform:rotate(22deg) scaleX(-1)"></div>
  <div class="abs" style="left:200px;top:540px;width:680px;text-align:center;color:var(--linho)">
    <p class="titulo" style="font-size:92px;line-height:1.05"><em>Eu e a minha casa</em></p>
    <p class="titulo" style="font-size:92px;line-height:1.05;margin-top:6px">serviremos ao Senhor.</p>
    <p class="kicker" style="margin-top:56px;font-size:22px;color:var(--rosa)">Josué 24:15 · ARA</p>
  </div>
  <div class="rodape"><span>@thaisohnezorge</span><span>fé &amp; família</span></div>
</div>'''
pages['post-lar-entregue']='''<div class="arte" style="background:var(--terracota);color:var(--linho)">
  <div class="arco" style="right:-160px;bottom:-300px;width:560px;height:760px;background:#B76A4F"></div>
  <div class="ramo" style="right:90px;top:90px;width:170px;height:340px;background:var(--rosa);transform:rotate(24deg);opacity:.9"></div>
  <div class="abs" style="left:100px;top:360px;width:880px">
    <p class="titulo" style="font-size:118px">Seu lar não precisa ser perfeito.</p>
    <p class="titulo" style="font-size:118px;margin-top:40px;color:var(--rosa)"><em>Precisa ser entregue a Deus.</em></p>
  </div>
  <p class="mao abs" style="left:100px;bottom:170px;font-size:56px;color:var(--areia)">marca quem precisa ouvir isso hoje ♡</p>
  <div class="rodape"><span>@thaisohnezorge</span><span>fé &amp; família</span></div>
</div>'''
for k,v in pages.items():
    open(f'{D}/{k}.html','w').write(H+v+'\n')
print(len(pages))
