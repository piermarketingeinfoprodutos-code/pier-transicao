"""Central de links de transição. Para mudar um link, edite as listas abaixo e rode: python -I gerar.py"""
import re, html, os
D='https://drive.google.com/drive/folders/'; F='https://drive.google.com/file/d/'
def l(t, s, u=None):
    t, s = html.escape(t), html.escape(s)
    if not u: return f'<div class="l off"><span>{t}</span><small>{s}</small></div>'
    return f'<a class="l" href="{u}" target="_blank" rel="noopener"><span>{t}</span><small>{s}</small></a>'
def sec(t, *ls): return f'<section><h3>{t}</h3>' + ''.join(ls) + '</section>'
def area(i, t, intro, *ss): return f'<h2 id="{i}">{t}</h2><div class="intro">{intro}</div><div class="g">' + ''.join(ss) + '</div>'
gabriel = area('gabriel', 'Gabriel Quintanilha · Mentoria Expert em Tributário',
 'O que vende: a Mentoria Expert em Tributário. Preço, parcela e tempo de acesso só o consultor informa. Datas que mudam: <ul><li>Até 31/12: condições de final de ano</li><li>De 01/01 a 31/01: condições de início de ano</li><li>A partir de 01/02: inscrições abertas, sem falar em condição</li></ul>A página troca esses textos sozinha. Os criativos e anúncios precisam ser trocados por quem cuida do tráfego.',
 sec('Comece por aqui', l('Orientação para quem assume', 'Leia primeiro: o que está pronto, datas, acessos e pendências', F+'1GvcRYMQdfLOXL_QqJ6MqVbAopJWjaMSA/view'),
     l('Prompt geral de passagem', 'Cole no Claude para criar roteiros, anúncios, artes e legendas', F+'1wVAhcasC9blZ-JqZpYC8m-pjMHzeI5Ge/view'),
     l('Pasta completa do Gabriel', 'Tudo separado em pastas numeradas', D+'1jcTunJcueSMZ1BJ6nIib9hZc4ixztiAR'),
     l('Prompt de mudança de página', 'O que colar no Claude e quais acessos pedir', F+'1pR3aHFUMaF4411Xl6-VO2KZ0Wpz0yr60/view')),
 sec('Página da mentoria', l('Página no ar', 'expertemtributario.com.br/mentoria', 'https://expertemtributario.com.br/mentoria/'),
     l('WhatsApp do consultor', '+55 21 97687-2298', 'https://wa.me/5521976872298'),
     l('Textos da página', 'Com as três fases: final de ano, início de ano e depois', F+'13o69uqczftO7VUo-v1PwPtBZwT5Dz7hW/view'),
     l('Arquivos da página', 'Zip para editar e subir na Hostinger', F+'1-c5tXzACKA3V9ZtDP8peIpTagJZYVMj5/view')),
 sec('Social media', l('Roteiros de vídeo para o feed', '10 vídeos curtos, calendário de 4 semanas e lacunas marcadas', F+'1XKYcjaiJKzouKv9l-5vfeLRcIoby6QQf/view'),
     l('Formatos de vídeo', 'Os modelos escolhidos e as regras para gravar', F+'1MJVy_WENXYcOixuCU7Bo00SPVcftZD2P/view'),
     l('Referências de Instagram', 'Perfis analisados e o que aproveitar de cada um', F+'1pT_GaYEVoyDmdfCnQgV28OnkG55EddxZ/view')),
 sec('Tráfego pago', l('Qual arte usar e quando', 'Leia antes de subir: destinos, datas e o que pausar', F+'1tF0k9_TbK6v0NCw6wSTabsbXVXiSG1qA/view'),
     l('Guia de criativos Meta Ads', 'Medidas, áreas seguras e exportação · vale para todos os clientes', F+'1FRJVQGm7TR0j9jmxsiLzC7i-iqlho7A1/view'),
     l('Criativos · Final de ano', '10 peças em feed e stories · no ar até 31/12', D+'10MeXujC0pphRyRme3YgqQ0LuR3l12E95'),
     l('Criativos · Início de ano', '10 peças em feed e stories · de 01/01 a 31/01', D+'1HV2VybaCctg-HqbSldRPTrkXqq5pPMyi'),
     l('Fotos do Gabriel', 'Fotos profissionais para novas artes', D+'1liw4mcH-JZ4RlRRxZ7PGmWTNwxjW4xJI'),
     l('Copies dos criativos', 'Os textos das 20 peças, com o destino de cada uma', F+'1gBpdWfW1q_VWuyzRgzYgLLDomOYYzCQK/view'),
     l('Roteiros de vídeo para anúncios', '4 para a página e 4 para o WhatsApp, com as legendas', F+'1NIeeO6TQLzldpmAtE4vUHRbLdqGCUvRn/view')))
adv = area('advventure', 'Advventure · Contabilidade para advogados',
 'Em preparação. A página já está com a promoção de final de ano e troca sozinha para início de ano em 01/01. A promoção vai até 31/01.',
 sec('Comece por aqui', l('Pasta completa da Advventure', 'Pastas numeradas, no mesmo modelo do Gabriel', D+'1ivEFNwZm5dg0_PK4XkjSgxcLPwTWK5KQ'),
     l('Prompt de mudança de página', 'O que colar no Claude e quais acessos pedir', F+'1sWOlF7Nt1IT_M2jfmZ9242sdN31tYSYv/view')),
 sec('Página', l('Página no ar', 'expertemtributario.com.br/advventure', 'https://expertemtributario.com.br/advventure/'),
     l('Arquivos da página', 'Zip V2 para editar e subir na Hostinger', F+'1Jcly_0JT_w-zyhVuW75g59xBNhBMRbMS/view'),
     l('Cópia da página antiga', 'Black Friday, versão que estava no ar em 09/12/2026', F+'1cnYzL_6HD_2DIq50lVcjey3v0-_SCjyP/view')),
 sec('Social media e tráfego', l('Guia de criativos Meta Ads', 'Medidas, áreas seguras e exportação', F+'1FRJVQGm7TR0j9jmxsiLzC7i-iqlho7A1/view'),
     l('Copies dos criativos', '20 textos, com 15% na abertura e primeiro mês grátis na migração', F+'1EXYX56X2g7v5kw55E9aZEo4mju_5HOQR/view'),
     l('Artes dos criativos', '20 peças em feed e stories, em aprovação. Ainda não publicar', D+'1HyiNkn3TngiMiUZvPMqM_HfkkFegp827'),
     l('Roteiros de feed e de anúncio', 'Escritos, em aprovação. Ainda não gravar')))
raf = area('rafael', 'Rafael Mendonça', 'Em preparação. Entra depois do Gabriel e da Advventure.', sec('Materiais', l('Página, roteiros e criativos', 'Em preparação')))
M = open('../bf2026-links/index.html', encoding='utf-8').read(); css = re.search(r'<style>.*?</style>', M, re.S)[0].replace('grid-template-columns:1fr 1fr;', 'grid-template-columns:repeat(3,1fr);') if os.path.exists('../bf2026-links/index.html') else re.search(r'<style>.*?</style>', open('index.html', encoding='utf-8').read(), re.S)[0]
open('index.html', 'w', encoding='utf-8', newline='\n').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex,nofollow"><title>Transição · Pier Marketing</title>\n' + css +
 '</head><body><main>\n<header><img src="logo.png" alt="Pier Marketing" width="140" height="44"><h1>Central de links · Transição</h1></header>\n<nav><a href="#gabriel">Gabriel</a><a href="#advventure">Advventure</a><a href="#rafael">Rafael</a></nav>\n<div class="intro">Escolha o cliente e abra primeiro o "Comece por aqui". Os arquivos estão no Drive compartilhado da Pier: se algum link pedir acesso, solicite a quem administra a pasta. Esta página não guarda senhas. Nos documentos, tudo o que está escrito [PREENCHER] precisa ser completado por quem conhece a informação.</div>\n' + gabriel + adv + raf + '</main></body></html>\n')
