"""Genera las páginas HTML y assets/textos.js a partir de textos.py.

Uso (desde la carpeta del proyecto):  python3 herramientas/generar.py
Las páginas generadas son HTML normal: Vercel las sirve tal cual, sin compilar nada.
"""
import hashlib
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from textos import T  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def es(k):
    return html.escape(T[k][0])


def tx(tag, k, attrs=''):
    """Elemento con texto traducible."""
    a = (' ' + attrs) if attrs else ''
    return f'<{tag} data-t="{k}"{a}>{es(k)}</{tag}>'


def ph(k):
    return f'data-t-ph="{k}" placeholder="{es(k)}"'


def aria(k):
    return f'data-t-aria="{k}" aria-label="{es(k)}"'


def icono(d, size=24, color='currentColor', ancho=2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"></path></svg>')


FLECHA = 'M5 12h14M13 6l6 6-6 6'
CHECK = 'M5 12l5 5 9-10'
TEL = ('M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7'
       'c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z')
PIN = 'M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21zM12 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z'

PAGINAS = [
    ('inicio', 'index.html'), ('plataformas', 'plataformas.html'), ('puntos', 'puntos.html'),
    ('confianza', 'confianza.html'), ('ayuda', 'ayuda.html'), ('ideas', 'ideas.html'),
    ('nosotros', 'nosotros.html'), ('contacto', 'contacto.html'),
]
URL = dict(PAGINAS)
URL['perfil'] = 'perfil.html'

LOGO = ('<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><circle cx="31" cy="13" r="7" fill="#F2C14E"></circle>'
        '<path d="M5 24 L22 11 L39 24" fill="none" stroke="#C0562F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"></path>'
        '<path d="M9 23 V36 H35 V23" fill="none" stroke="#1C2A26" stroke-width="3" stroke-linejoin="round"></path>'
        '<path d="M4 40 C10 37 15 43 22 40 S34 37 40 40" fill="none" stroke="#1D4F73" stroke-width="2.5" stroke-linecap="round"></path></svg>')


def cabecera(activa):
    enlaces = ''.join(
        f'<li><a class="menu__enlace" href="{u}"{" aria-current=\"page\"" if p == activa else ""}>'
        f'<span>{tx("strong", "m_" + p)}{tx("small", "md_" + p)}</span>{icono("M9 6l6 6-6 6", 22)}</a></li>'
        for p, u in PAGINAS)
    return f'''<a class="saltar" href="#contenido" data-t="saltar">{es("saltar")}</a>
<header class="cabecera">
<div class="contenedor cabecera__barra">
<a class="marca" href="index.html" {aria("irInicio")}>{LOGO}<span class="marca__texto"><strong class="marca__nombre">{es("red")}</strong>{tx("span", "lema", 'class="marca__lema"')}</span></a>
<div class="cabecera__acciones">
<div class="pastilla" role="group" {aria("idioma")}>
<button type="button" data-idioma="es" lang="es" aria-pressed="true">ES</button>
<button type="button" data-idioma="ca" lang="ca" aria-pressed="false">CA</button>
</div>
<button type="button" class="boton-menu" aria-expanded="false" aria-controls="menu">
<svg class="icono-abrir" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg>
<svg class="icono-cerrar" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>
{tx("span", "menu")}
</button>
</div>
</div>
<nav id="menu" class="menu" {aria("menu")} hidden>
<div class="contenedor menu__dentro">
<ul class="menu__lista">{enlaces}</ul>
<div class="menu__botones">
<a class="boton boton--linea" href="perfil.html" data-t="entrar">{es("entrar")}</a>
<a class="boton boton--mar" href="perfil.html" data-t="crearCuenta">{es("crearCuenta")}</a>
</div>
</div>
</nav>
</header>'''


def pie():
    lista = [('plataformas', 'm_plataformas'), ('puntos', 'm_puntos'), ('confianza', 'm_normas'), ('ayuda', 'm_ayuda'),
             ('ideas', 'm_ideas'), ('nosotros', 'm_nosotros'), ('contacto', 'm_contacto')]
    enlaces = ''.join(f'<li><a href="{URL[p]}" data-t="{k}">{es(k)}</a></li>' for p, k in lista)
    enlaces += f'<li><a href="#privacidad" data-t="privacidad">{es("privacidad")}</a></li>'
    ola = ''.join(' T%d 14' % (60 * i) for i in range(2, 25))
    return f'''<footer class="pie">
<svg class="pie__ola" viewBox="0 0 1440 28" preserveAspectRatio="none" aria-hidden="true"><path d="M0 28 V14 Q30 0 60 14{ola} V28 Z" fill="#1C2A26"></path></svg>
<div class="contenedor pie__dentro">
<div class="pie__marca"><strong>{es("red")}</strong>{tx("span", "pieZona")}{tx("small", "pieSinDinero")}</div>
<ul class="pie__enlaces">{enlaces}</ul>
</div>
</footer>'''


def version():
    """Huella de los archivos de assets: cambia en cada versión para que el navegador no use copias viejas."""
    h = hashlib.sha1()
    for nombre in ('styles.css', 'app.js', 'textos.js'):
        ruta = os.path.join(RAIZ, 'assets', nombre)
        if os.path.exists(ruta):
            h.update(open(ruta, 'rb').read())
    h.update(json.dumps(T, ensure_ascii=False, sort_keys=True).encode('utf-8'))
    return h.hexdigest()[:10]


def pagina(activa, titulo_k, cuerpo, archivo):
    titulo = es(titulo_k)
    v = version()
    doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-t-title="{titulo_k}">{titulo} · {es("red")}</title>
<meta name="description" content="{es("pieSinDinero")}">
<meta name="theme-color" content="#1D4F73">
<link rel="icon" href="assets/icono.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css?v={v}">
<script src="assets/textos.js?v={v}" defer></script>
<script src="assets/app.js?v={v}" defer></script>
</head>
<body data-pagina="{activa}">
{cabecera(activa)}
<main id="contenido" tabindex="-1">
{cuerpo}
</main>
{pie()}
</body>
</html>
'''
    with open(os.path.join(RAIZ, archivo), 'w', encoding='utf-8') as f:
        f.write(doc)


# ---------- Páginas ----------

def p_inicio():
    atajos = ''.join(f'''<a class="tarjeta tarjeta--viva atajo" href="{URL[p]}">
<span>{tx("strong", f"i_a{n}t")}<span class="suave" data-t="i_a{n}x" style="display:block;margin-top:6px;font-size:17px">{es(f"i_a{n}x")}</span></span>
<span class="atajo__ir">{tx("span", f"i_a{n}c")}{icono(FLECHA, 20, ancho=2.4)}</span></a>''' for n, p in [(1, 'ideas'), (2, 'confianza'), (3, 'ayuda')])
    filas = ''.join(f'''<li class="tarjeta tarjeta--viva"><span class="ranking__pos" aria-hidden="true">{i}</span>
<span style="flex:1;min-width:0;display:flex;flex-direction:column"><strong style="font-size:20px">[PUEBLO]</strong>{tx("span", "i_ayudas", 'class="nota"')}</span>
<span class="ranking__caras" aria-hidden="true"><span style="background:#F6E3D9"></span><span style="background:#E6EEF4"></span><span style="background:#E5EBDC"></span></span></li>''' for i in range(1, 6))
    coche = 'M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7.5 20.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zM16.5 20.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z'
    planta = 'M12 21V10M12 10c0-4 3-6 7-6 0 4-3 6-7 6zM12 13c0-3-2-5-6-5 0 3 2 5 6 5zM6 21h12'
    mas = 'M12 5v14M5 12h14'
    plats = [(coche, '#1D4F73', '#E6EEF4', 'i_platViajes', 'i_platViajesTxt', 'i_primera', 'etiqueta--olivo'),
             (planta, '#4F6B3A', '#E5EBDC', 'i_platHerr', 'i_platHerrTxt', 'i_pronto', 'etiqueta--sol'),
             (mas, '#4A4033', '#EFE7D8', 'i_platMas', 'i_platMasTxt', 'i_ideas', 'etiqueta--mar')]
    lista_plats = ''.join(f'''<li style="display:flex;align-items:center;gap:14px;padding:14px;border-radius:18px;background:{bg}">
<span class="icono-caja" style="width:52px;height:52px;background:#fff">{icono(d, 28, col, 1.9)}</span>
<span style="flex:1;min-width:0;display:flex;flex-direction:column">{tx("strong", t1, 'style="font-size:19px"')}{tx("span", t2, 'class="suave" style="font-size:16px"')}</span>
{tx("span", et, f'class="etiqueta {cls}" style="font-size:14px;padding:4px 12px"')}</li>''' for d, col, bg, t1, t2, et, cls in plats)
    pasos_col = [('#E6EEF4', '#1D4F73'), ('#F6E3D9', '#A8471F'), ('#E5EBDC', '#2F4321'), ('#FBEFC9', '#6A4A00')]
    pasos = ''.join(f'''<li class="tarjeta tarjeta--viva" style="display:flex;flex-direction:column;gap:10px">
<span aria-hidden="true" class="icono-caja" style="width:52px;height:52px;background:{b};color:{c};font-family:var(--fuente-titulos);font-size:24px;font-weight:800">{i}</span>
{tx("h3", f"i_c{i}t", 'class="h3"')}{tx("p", f"i_c{i}x", 'class="suave" style="font-size:17px"')}</li>''' for i, (b, c) in enumerate(pasos_col, 1))
    return f'''<div class="contenedor portada">
<div class="portada__texto sube">
<p class="etiqueta etiqueta--sol" style="margin-bottom:18px">{icono(PIN, 18, ancho=2.2)}{tx("span", "i_donde")}</p>
<h1 class="portada__titulo" style="max-width:15ch">{tx("span", "i_h1a")} {tx("em", "i_h1b")}</h1>
{tx("p", "i_sub", 'class="portada__sub"')}
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
<a class="boton boton--mar" href="plataformas.html" data-t="i_verPlat">{es("i_verPlat")}</a>
<a class="boton boton--linea" href="#como-funciona" data-t="i_comoCta">{es("i_comoCta")}</a>
</div>
</div>
<section class="tarjeta tarjeta--marcada portada__form sube-2" {aria("i_mapaAria")} style="display:flex;flex-direction:column;gap:16px">
{tx("h2", "i_mapaTit", 'style="font-size:26px"')}
<div style="display:flex;align-items:center;gap:14px;padding:14px;border-radius:18px;border:2px dashed var(--borde-campo)">
<div class="cara cara--teja" role="img" {aria("i_fotoVecina")} style="width:64px;height:64px;font-size:22px;border-width:3px">M</div>
<span style="display:flex;flex-direction:column">{tx("strong", "i_tuCuenta", 'style="font-size:19px"')}{tx("span", "i_tuCuentaTxt", 'class="suave" style="font-size:16px"')}</span>
</div>
<svg width="24" height="22" viewBox="0 0 24 22" aria-hidden="true" style="align-self:center"><path d="M12 0v18M5 12l7 7 7-7" fill="none" stroke="#C0562F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>
<ul style="display:flex;flex-direction:column;gap:10px">{lista_plats}</ul>
</section>
</div>

<section id="como-funciona" class="contenedor" style="padding-bottom:clamp(48px,7vw,88px);scroll-margin-top:100px" aria-labelledby="como-tit">
{tx("h2", "i_comoTit", 'id="como-tit" class="h2"')}{tx("p", "i_comoSub", 'class="suave" style="margin:8px 0 28px"')}
<ol class="fila">{pasos}</ol>
<div style="margin-top:20px;display:flex;flex-wrap:wrap;align-items:center;gap:16px;padding:22px 24px;border-radius:24px;background:var(--teja-claro)">
<span class="icono-caja" style="background:#fff">{icono("M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8", 28, "#A8471F")}</span>
<div style="flex:1 1 300px;min-width:0">{tx("strong", "i_otraTit", 'style="font-size:20px"')}{tx("p", "i_otraTxt", 'style="font-size:17px;color:#4A2A18;margin-top:4px"')}</div>
</div>
</section>

<section class="franja-mar" aria-labelledby="puntos-red">
<svg class="franja-mar__ondas" width="420" height="160" viewBox="0 0 420 160" aria-hidden="true"><path d="M0 40 C70 10 140 70 210 40 S350 10 420 40 M0 90 C70 60 140 120 210 90 S350 60 420 90 M0 140 C70 110 140 170 210 140 S350 110 420 140" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"></path></svg>
<div class="contenedor franja-mar__dentro">
<h2 id="puntos-red" data-t="i_ptsTit">{es("i_ptsTit")}</h2>
<div style="flex:0 1 460px;display:flex;flex-direction:column;gap:18px">
{tx("p", "i_ptsTxt")}
<a class="boton boton--sol" href="puntos.html" style="align-self:flex-start" data-t="i_ptsCta">{es("i_ptsCta")}</a>
</div>
</div>
</section>

<section class="contenedor seccion" aria-labelledby="ranking">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;margin-bottom:28px">
<div>{tx("h2", "i_rankTit", 'id="ranking" class="h2"')}{tx("p", "i_rankSub", 'class="suave" style="margin-top:8px"')}</div>
{tx("span", "i_rankReset", 'class="etiqueta etiqueta--piedra"')}
</div>
<ol class="ranking" style="display:flex;flex-direction:column;gap:12px">{filas}</ol>
</section>

<section style="background:var(--piedra)">
<div class="contenedor fila" style="padding-top:clamp(44px,6vw,72px);padding-bottom:clamp(44px,6vw,72px)">{atajos}</div>
</section>'''


def p_plataformas():
    coche = icono('M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7.5 20.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zM16.5 20.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z', 38, '#1D4F73', 1.8)
    planta = icono('M12 21V10M12 10c0-4 3-6 7-6 0 4-3 6-7 6zM12 13c0-3-2-5-6-5 0 3 2 5 6 5zM6 21h12', 32, '#4F6B3A', 1.8)
    return f'''<div class="contenedor seccion">
{tx("h1", "p_h1", 'class="h1 sube"')}
{tx("p", "p_sub", 'class="entrada" style="margin-bottom:40px"')}
<article class="tarjeta" style="padding:0;overflow:hidden;border-color:var(--mar);border-radius:28px;margin-bottom:24px">
<div style="background:var(--mar);color:#fff;padding:clamp(22px,3vw,32px);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px">
<div style="display:flex;align-items:center;gap:16px"><span class="icono-caja" style="width:64px;height:64px;border-radius:18px;background:#fff">{coche}</span>{tx("h2", "p_viajes", 'class="h2"')}</div>
<span class="etiqueta etiqueta--olivo"><span aria-hidden="true" style="width:10px;height:10px;border-radius:50%;background:#4F6B3A"></span>{tx("span", "p_funciona")}</span>
</div>
<div style="padding:clamp(22px,3vw,32px);display:flex;flex-direction:column;gap:22px">
{tx("p", "p_viajesTxt", 'style="font-size:20px;max-width:60ch"')}
<div class="fila">
<div style="padding:22px;border-radius:20px;background:var(--mar-claro)">{tx("strong", "p_condTit", 'style="font-size:20px"')}{tx("p", "p_condTxt", 'style="margin-top:6px;font-size:17px"')}</div>
<div style="padding:22px;border-radius:20px;background:var(--teja-claro)">{tx("strong", "p_pasTit", 'style="font-size:20px"')}{tx("p", "p_pasTxt", 'style="margin-top:6px;font-size:17px"')}</div>
</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<button type="button" class="boton boton--mar" id="ir-viajes" aria-controls="viajes-pronto" data-t="p_irViajes">{es("p_irViajes")}</button>
</div>
<p class="aviso aviso--ok" id="viajes-pronto" role="status" hidden data-t="p_viajesPronto">{es("p_viajesPronto")}</p>
</div>
</article>
<div class="fila" style="gap:24px">
<article class="tarjeta tarjeta--viva" style="border-radius:28px;display:flex;flex-direction:column;gap:14px;flex-basis:340px">
<div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><span class="icono-caja" style="background:var(--olivo-claro)">{planta}</span>{tx("span", "p_pronto", 'class="etiqueta etiqueta--sol"')}</div>
{tx("h2", "p_herrTit", 'style="font-size:30px"')}
{tx("p", "p_herrTxt", 'class="suave"')}
<button type="button" class="boton boton--linea" id="avisar" aria-pressed="false" style="margin-top:auto;align-self:flex-start;min-height:56px;font-size:18px" data-t="p_avisar">{es("p_avisar")}</button>
</article>
<article class="tarjeta tarjeta--viva" style="border-radius:28px;border-style:dashed;border-color:var(--borde-campo);background:transparent;display:flex;flex-direction:column;gap:14px;flex-basis:340px">
<span class="icono-caja" style="background:var(--piedra)">{icono("M12 5v14M5 12h14", 30, "#4A4033")}</span>
{tx("h2", "p_masTit", 'style="font-size:30px"')}
{tx("p", "p_masTxt", 'class="suave"')}
<a href="ideas.html" style="margin-top:auto;display:inline-flex;align-items:center;min-height:48px;font-weight:700" data-t="p_masCta">{es("p_masCta")}</a>
</article>
</div>
</div>'''


def p_puntos():
    colores = [('#E6EEF4', '#1D4F73'), ('#E5EBDC', '#2F4321'), ('#FBEFC9', '#6A4A00'), ('#F6E3D9', '#A8471F')]
    pasos = ''.join(f'''<li class="tarjeta tarjeta--viva" style="display:flex;flex-direction:column;gap:10px">
<span aria-hidden="true" class="icono-caja" style="width:52px;height:52px;background:{b};color:{c};font-family:var(--fuente-titulos);font-size:24px;font-weight:800">{i}</span>
{tx("h2", f"u_{i}t", 'class="h3"')}{tx("p", f"u_{i}x", 'class="suave" style="font-size:17px"')}</li>''' for i, (b, c) in enumerate(colores, 1))
    def lista(keys, signo, color):
        return ''.join(f'<li style="display:flex;justify-content:space-between;gap:12px;padding:14px 16px;border-radius:14px;background:#fff">{tx("span", k)}<strong style="color:{color};white-space:nowrap">{signo}[X]</strong></li>' for k in keys)
    regalo = icono('M20 12v9H4v-9M2 7h20v5H2zM12 21V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z', 160, '#F2C14E', 1.4)
    return f'''<div class="contenedor seccion pila">
<div class="sube">{tx("h1", "u_h1", 'class="h1"')}{tx("p", "u_sub", 'class="entrada"')}</div>
<ol class="fila">{pasos}</ol>
<div class="fila">
<section style="background:var(--olivo-claro);border-radius:24px;padding:clamp(22px,3vw,30px);flex-basis:340px" aria-labelledby="ganas">
{tx("h2", "u_ganas", 'id="ganas" style="font-size:26px;color:#2F4321;margin-bottom:16px"')}
<ul style="display:flex;flex-direction:column;gap:10px">{lista(["u_g1", "u_g2", "u_g3"], "+", "#2F4321")}</ul>
</section>
<section style="background:var(--teja-claro);border-radius:24px;padding:clamp(22px,3vw,30px);flex-basis:340px" aria-labelledby="gastas">
{tx("h2", "u_gastas", 'id="gastas" style="font-size:26px;color:#6E3216;margin-bottom:16px"')}
<ul style="display:flex;flex-direction:column;gap:10px">{lista(["u_s1", "u_s2"], "−", "#A8471F")}</ul>
</section>
{tx("p", "u_pendiente", 'class="nota" style="flex-basis:100%"')}
</div>
<section aria-labelledby="regala" style="position:relative;overflow:hidden;background:var(--tinta);color:var(--cal);border-radius:28px;padding:clamp(26px,4vw,44px);display:flex;flex-wrap:wrap;gap:28px;align-items:center">
<span style="position:absolute;right:-20px;bottom:-30px;opacity:.12">{regalo}</span>
<div style="position:relative;flex:999 1 380px;min-width:0">
{tx("span", "u_regTag", 'class="etiqueta" style="background:#F2C14E;color:#1C2A26;margin-bottom:12px"')}
{tx("h2", "u_regTit", 'id="regala" class="h2"')}
{tx("p", "u_regTxt", 'style="margin-top:12px;font-size:19px;color:#D6DDD8;max-width:48ch"')}
</div>
<a class="boton boton--sol" href="perfil.html#regalar" style="position:relative;min-height:60px" data-t="u_regCta">{es("u_regCta")}</a>
</section>
</div>'''


def p_confianza():
    iconos = ['M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0',
              'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z',
              'M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z',
              'M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6zM8.5 12l2.5 2.5 4.5-5',
              'M12 9v4M12 17h.01M10.3 3.9L2 18a2 2 0 0 0 1.7 3h16.6a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z']
    tarjetas = ''
    for i, d in enumerate(iconos, 1):
        destacada = i == 1
        estilo = 'background:var(--mar-claro);border-color:var(--mar)' if destacada else ''
        caja = 'background:var(--mar);color:#fff' if destacada else 'background:var(--piedra);color:var(--tinta)'
        tarjetas += f'''<li class="tarjeta tarjeta--viva" style="display:flex;flex-direction:column;gap:10px;{estilo}">
<span class="icono-caja" style="width:52px;height:52px;{caja}">{icono(d, 28)}</span>
{tx("h2", f"c_{i}t", 'class="h3"')}{tx("p", f"c_{i}x", 'class="suave" style="font-size:17px"')}</li>'''
    normas = ''.join(f'''<li style="display:flex;gap:16px;align-items:flex-start;font-size:19px">
<span aria-hidden="true" style="flex-shrink:0;width:36px;height:36px;border-radius:50%;background:var(--teja-claro);color:var(--teja-texto);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:17px">{i}</span>
{tx("span", f"c_n{i}", 'style="padding-top:4px"')}</li>''' for i in range(1, 6))
    return f'''<section style="background:var(--tinta);color:var(--cal)">
<div class="contenedor" style="padding-top:clamp(40px,6vw,80px);padding-bottom:clamp(40px,6vw,80px);display:flex;flex-wrap:wrap;align-items:center;gap:36px">
<div class="sube" style="flex:999 1 420px;min-width:0">{tx("h1", "c_h1", 'class="h1"')}{tx("p", "c_sub", 'class="entrada" style="color:#D6DDD8"')}</div>
<figure style="flex:1 1 300px;margin:0;background:var(--cal);color:var(--tinta);border-radius:28px;padding:26px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;box-shadow:10px 10px 0 #C0562F">
<div class="cara cara--mar" role="img" {aria("c_foto")} style="width:120px;height:120px;font-size:40px;border-width:4px">J</div>
<strong style="font-family:var(--fuente-titulos);font-size:26px;font-weight:800">Joan</strong>
{tx("span", "c_vive", 'class="suave"')}
{tx("span", "c_verif", 'class="etiqueta etiqueta--olivo"')}
{tx("figcaption", "c_ejemplo", 'class="nota" style="font-size:14px"')}
</figure>
</div>
</section>
<div class="contenedor seccion pila">
<ul class="fila">{tarjetas}</ul>
<section class="tarjeta" style="border-radius:28px;padding:clamp(24px,4vw,40px)" aria-labelledby="normas">
{tx("h2", "c_normas", 'id="normas" class="h2" style="margin-bottom:24px"')}
<ol style="display:flex;flex-direction:column;gap:14px;max-width:70ch">{normas}</ol>
</section>
</div>'''


def p_ayuda():
    caras = ['teja', 'mar', 'olivo']
    emb = ''.join(f'''<li class="tarjeta tarjeta--viva persona">
<div class="cara cara--{c} cara--hueco" role="img" data-t-aria="fotoDe" aria-label="{es("fotoDe")} [NOMBRE]" style="width:132px;height:132px">{es("foto")}</div>
<strong class="persona__nombre">[NOMBRE]</strong>{tx("span", "a_zona", 'class="suave" style="font-size:17px"')}{tx("span", "a_emb", 'class="etiqueta etiqueta--sol" style="margin-top:4px"')}</li>''' for c in caras)
    videos = ''.join(f'''<li class="tarjeta tarjeta--viva" style="padding:0;overflow:hidden;border-radius:22px">
<button type="button" class="video" data-t-aria="a_ver" aria-label="{es("a_ver")}" style="display:flex;align-items:center;justify-content:center;width:100%;aspect-ratio:16/9;border:0;background:var(--tinta);cursor:pointer">
<svg width="56" height="56" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#F2C14E"></circle><path d="M10 8l6 4-6 4z" fill="#1C2A26"></path></svg></button>
<div style="padding:16px 18px;display:flex;flex-direction:column;gap:4px">{tx("strong", f"a_v{i}", 'style="font-size:18px"')}{tx("span", "a_duracion", 'class="nota" style="font-size:15px"')}</div></li>''' for i in range(1, 5))
    return f'''<div class="contenedor seccion pila">
<div class="sube">{tx("h1", "a_h1", 'class="h1" style="max-width:16ch"')}{tx("p", "a_sub", 'class="entrada"')}</div>
<section aria-labelledby="embajadores">
{tx("h2", "a_embTit", 'id="embajadores" class="h2" style="margin-bottom:8px"')}{tx("p", "a_embSub", 'class="suave" style="margin-bottom:24px"')}
<ul class="fila">{emb}</ul>
<p style="margin-top:20px">{tx("span", "a_serQ")} <a href="contacto.html" style="font-weight:700" data-t="a_serA">{es("a_serA")}</a></p>
</section>
<section aria-labelledby="llamada" style="background:var(--mar-claro);border-radius:32px;padding:clamp(24px,4vw,44px);display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start">
<div style="flex:1 1 320px;min-width:0">
<span class="icono-caja" style="width:64px;height:64px;border-radius:20px;background:var(--mar);margin-bottom:18px">{icono(TEL, 32, "#FFFFFF")}</span>
{tx("h2", "a_llamTit", 'id="llamada" class="h2"')}{tx("p", "a_llamTxt", 'style="margin-top:12px;font-size:19px"')}
</div>
<div class="tarjeta" style="flex:1 1 400px;min-width:0;border:0;padding:clamp(22px,3vw,30px)">
<form class="formulario" id="form-llamada" novalidate>
<div class="campos-fila">
<label class="campo">{tx("span", "a_nombre")}<input type="text" name="nombre" autocomplete="name"></label>
<label class="campo">{tx("span", "a_tel")}<input type="tel" name="telefono" autocomplete="tel" aria-describedby="error-llamada" required></label>
</div>
<p class="aviso aviso--error" id="error-llamada" role="alert" hidden data-t="a_error">{es("a_error")}</p>
<label class="campo">{tx("span", "a_como")}<select name="como">{"".join(f'<option data-t="a_c{i}">{es(f"a_c{i}")}</option>' for i in range(1, 4))}</select></label>
<label class="campo">{tx("span", "a_cuando")}<input type="text" name="cuando" {ph("a_cuandoPh")}></label>
<button type="submit" class="boton boton--mar boton--ancho" style="min-height:60px;font-size:20px" data-t="a_enviar">{es("a_enviar")}</button>
</form>
<div class="hecho sube" id="hecho-llamada" role="status" hidden>
<span class="hecho__check" aria-hidden="true">{icono(CHECK, 30, "#FFFFFF", 3)}</span>
{tx("strong", "a_hecho", 'class="hecho__titulo"')}{tx("p", "a_hechoTxt", 'class="suave"')}
<button type="button" class="enlace-boton" data-reiniciar="form-llamada" data-t="a_otra">{es("a_otra")}</button>
</div>
</div>
</section>
<section aria-labelledby="videos">
{tx("h2", "a_vidTit", 'id="videos" class="h2" style="margin-bottom:24px"')}
<ul class="fila">{videos}</ul>
<p class="aviso aviso--ok" id="video-pronto" role="status" hidden style="margin-top:16px" data-t="a_pronto">{es("a_pronto")}</p>
</section>
</div>'''


def p_ideas():
    tipos = ''.join(f'<label class="opcion"><input type="radio" name="tipo" value="{k}"{" checked" if k == "new" else ""}>{tx("span", "d_k_" + k)}</label>' for k in ['new', 'better', 'need'])
    bombilla = icono('M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z', 72, '#C0562F', 1.6)
    return f'''<div class="contenedor seccion">
<div class="sube" style="margin-bottom:40px">{tx("h1", "d_h1", 'class="h1"')}{tx("p", "d_sub", 'class="entrada"')}</div>
<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start">
<form class="tarjeta tarjeta--marcada formulario" id="form-idea" aria-labelledby="idea-titulo" novalidate style="flex:1 1 340px;min-width:0;padding:clamp(22px,3vw,30px)">
{tx("h2", "d_form", 'id="idea-titulo" style="font-size:28px"')}
<fieldset><legend data-t="d_tipo">{es("d_tipo")}</legend>{tipos}</fieldset>
<label class="campo">{tx("span", "d_titulo")}<input type="text" name="titulo" maxlength="120" aria-describedby="error-idea" required {ph("d_tituloPh")}></label>
<p class="aviso aviso--error" id="error-idea" role="alert" hidden data-t="d_error">{es("d_error")}</p>
<label class="campo">{tx("span", "d_texto")}<textarea name="texto" rows="4" maxlength="600" {ph("d_textoPh")}></textarea></label>
<label class="campo">{tx("span", "d_pueblo")}<input type="text" name="pueblo" maxlength="60"></label>
<button type="submit" class="boton boton--mar boton--ancho" style="min-height:60px;font-size:20px" data-t="d_publicar">{es("d_publicar")}</button>
<p class="aviso aviso--ok sube" id="gracias-idea" role="status" hidden data-t="d_gracias">{es("d_gracias")}</p>
</form>
<section aria-labelledby="lista" style="flex:2 1 480px;min-width:0;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px">
{tx("h2", "d_lista", 'id="lista" style="font-size:28px"')}
<div class="pastilla" role="group" {aria("d_ordenar")}>
<button type="button" data-orden="votos" aria-pressed="true" data-t="d_votadas">{es("d_votadas")}</button>
<button type="button" data-orden="nuevas" aria-pressed="false" data-t="d_nuevas">{es("d_nuevas")}</button>
</div>
</div>
<div class="vacio" id="ideas-vacio">{bombilla}{tx("strong", "d_vacioTit")}{tx("p", "d_vacioTxt", 'class="suave" style="max-width:36ch"')}</div>
<ul id="ideas-lista" style="display:flex;flex-direction:column;gap:12px" aria-live="polite"></ul>
</section>
</div>
<section aria-labelledby="hechas" style="margin-top:clamp(48px,7vw,80px)">
{tx("h2", "d_hechasTit", 'id="hechas" class="h2"')}{tx("p", "d_hechasTxt", 'class="suave" style="margin:10px 0 24px;max-width:60ch"')}
<div class="fila">
<div class="tarjeta" style="display:flex;flex-direction:column;gap:6px;border-radius:22px">{tx("span", "d_hecha", 'class="etiqueta etiqueta--olivo" style="align-self:flex-start"')}{tx("strong", "d_ideaHecha", 'style="font-size:20px"')}{tx("span", "d_por", 'class="nota"')}</div>
<div class="tarjeta" style="display:flex;flex-direction:column;gap:6px;border-radius:22px">{tx("span", "d_enMarcha", 'class="etiqueta etiqueta--sol" style="align-self:flex-start"')}{tx("strong", "d_ideaMarcha", 'style="font-size:20px"')}{tx("span", "d_por", 'class="nota"')}</div>
</div>
</section>
</div>'''


def p_nosotros():
    caras = [('mar', 'n_papel'), ('teja', 'n_papel'), ('olivo', 'n_web')]
    equipo = ''.join(f'''<li class="tarjeta tarjeta--viva persona">
<div class="cara cara--{c} cara--hueco" role="img" data-t-aria="fotoDe" aria-label="{es("fotoDe")} [NOMBRE]" style="width:132px;height:132px">{es("foto")}</div>
{tx("strong", "n_nombre", 'class="persona__nombre"')}{tx("span", k, 'class="suave" style="font-size:17px"')}</li>''' for c, k in caras)
    return f'''<div class="contenedor seccion pila">
<div style="display:flex;flex-wrap:wrap;gap:clamp(28px,4vw,48px);align-items:center">
<div role="img" {aria("n_foto")} style="flex:1 1 380px;min-width:0;aspect-ratio:4/3;border-radius:32px;background:var(--piedra);border:2px solid var(--linea);position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center">
<svg width="100%" height="40%" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;bottom:0"><path d="M0 120 V70 C60 40 120 90 200 60 S330 30 400 55 V120 Z" fill="#D8CAB0"></path><path d="M0 120 V95 C80 75 160 110 240 88 S360 80 400 92 V120 Z" fill="#C9B898"></path></svg>
{tx("span", "n_fotoPh", 'style="position:relative;padding:10px 18px;border-radius:999px;background:#fff;font-size:15px;font-weight:700;letter-spacing:.06em;color:#4A4033"')}
</div>
<div class="sube" style="flex:1 1 420px;min-width:0">
{tx("h1", "n_h1", 'class="h1"')}
{tx("p", "n_p1", 'style="margin-top:20px;font-size:clamp(19px,2.2vw,21px);line-height:1.6"')}
{tx("p", "n_p2", 'style="margin-top:14px;font-size:clamp(19px,2.2vw,21px);line-height:1.6"')}
</div>
</div>
<section aria-labelledby="equipo">{tx("h2", "n_equipo", 'id="equipo" class="h2" style="margin-bottom:24px"')}<ul class="fila">{equipo}</ul></section>
</div>'''


def p_contacto():
    def dato(ic, color, titulo_k, cuerpo):
        return f'''<div class="tarjeta" style="display:flex;gap:14px;align-items:center;padding:16px 18px;border-radius:18px">{icono(ic, 28, color)}<span style="display:flex;flex-direction:column">{tx("strong", titulo_k, 'style="font-size:16px"')}{cuerpo}</span></div>'''
    correo = 'M3 7a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM3 7l9 6 9-6'
    return f'''<div class="contenedor seccion" style="display:flex;flex-wrap:wrap;gap:clamp(28px,4vw,48px);align-items:flex-start">
<div class="sube" style="flex:1 1 320px;min-width:0;display:flex;flex-direction:column;gap:22px">
{tx("h1", "k_h1", 'class="h1"')}{tx("p", "k_sub", 'class="entrada" style="margin-top:0"')}
<div style="display:flex;flex-direction:column;gap:12px">
{dato(correo, "#1D4F73", "k_correo", f'<a href="mailto:[EMAIL]" style="font-size:18px" data-t="k_email">{es("k_email")}</a>')}
{dato(PIN, "#C0562F", "k_donde", tx("span", "pieZona", 'style="font-size:18px"'))}
<a href="ayuda.html#llamada" style="display:flex;gap:14px;align-items:center;padding:16px 18px;border-radius:18px;background:var(--mar-claro);color:var(--tinta);text-decoration:none">{icono(TEL, 28, "#1D4F73")}<span style="display:flex;flex-direction:column">{tx("strong", "k_llamTit", 'style="font-size:18px"')}{tx("span", "k_llamTxt", 'style="font-size:16px"')}</span></a>
</div>
</div>
<div class="tarjeta tarjeta--marcada" style="flex:2 1 460px;min-width:0;padding:clamp(22px,3vw,32px)">
<form class="formulario" id="form-contacto" novalidate>
<div class="campos-fila">
<label class="campo">{tx("span", "k_nombre")}<input type="text" name="nombre" autocomplete="name"></label>
<label class="campo">{tx("span", "k_contacto")}<input type="text" name="contacto" autocomplete="email" aria-describedby="error-contacto" required></label>
</div>
<label class="campo">{tx("span", "k_pueblo")}<input type="text" name="pueblo"></label>
<label class="campo">{tx("span", "k_motivo")}<select name="motivo">{"".join(f'<option data-t="k_r{i}">{es(f"k_r{i}")}</option>' for i in range(1, 5))}</select></label>
<label class="campo">{tx("span", "k_mensaje")}<textarea name="mensaje" rows="5" aria-describedby="error-contacto" required></textarea></label>
<p class="aviso aviso--error" id="error-contacto" role="alert" hidden data-t="k_error">{es("k_error")}</p>
<button type="submit" class="boton boton--mar" style="align-self:flex-start;min-height:60px;font-size:20px" data-t="k_enviar">{es("k_enviar")}</button>
</form>
<div class="hecho sube" id="hecho-contacto" role="status" hidden>
<span class="hecho__check" aria-hidden="true">{icono(CHECK, 30, "#FFFFFF", 3)}</span>
{tx("strong", "k_hecho", 'class="hecho__titulo"')}{tx("p", "k_hechoTxt", 'class="suave"')}
<button type="button" class="enlace-boton" data-reiniciar="form-contacto" data-t="k_otro">{es("k_otro")}</button>
</div>
</div>
</div>'''


def p_perfil():
    return f'''<div class="contenedor seccion" style="display:flex;flex-direction:column;gap:24px;padding-top:clamp(28px,5vw,64px)">
<section class="tarjeta" style="padding:0;overflow:hidden;border-radius:32px" aria-labelledby="mi-nombre">
<div class="perfil__portada" aria-hidden="true"><svg viewBox="0 0 600 130" preserveAspectRatio="none"><path d="M0 80 C80 50 160 110 260 80 S440 40 600 75 V130 H0 Z" fill="#163C59"></path><path d="M0 105 C100 85 200 125 320 100 S500 85 600 100 V130 H0 Z" fill="#C0562F" opacity="0.85"></path></svg></div>
<div class="perfil__cabeza">
<div class="cara cara--hueco" role="img" {aria("f_miFoto")} style="width:148px;height:148px;border-width:6px;background:var(--teja-claro);color:var(--teja-oscuro);font-size:15px">{es("f_fotoReal")}</div>
<div style="flex:999 1 260px;min-width:0;display:flex;flex-direction:column;gap:4px;padding-bottom:6px">
{tx("h1", "f_nombre", 'id="mi-nombre" style="font-size:clamp(32px,4.6vw,44px)"')}{tx("span", "f_pueblo", 'class="suave" style="font-size:19px"')}
</div>
</div>
<ul class="perfil__datos">
{tx("li", "f_valoracion", 'style="background:var(--sol-claro)"')}{tx("li", "f_viajes", 'style="background:var(--mar-claro)"')}{tx("li", "f_prestamos", 'style="background:var(--olivo-claro)"')}{tx("li", "f_verif", 'style="background:var(--piedra)"')}
</ul>
</section>

<section class="saldo" aria-labelledby="mis-puntos">
<div style="display:flex;flex-direction:column;gap:2px">
<h2 id="mis-puntos" style="font-family:var(--fuente-texto);font-size:18px;font-weight:700;letter-spacing:0;color:#D6DDD8" data-t="f_puntos">{es("f_puntos")}</h2>
<strong class="saldo__cifra" aria-live="polite"><span id="saldo">120</span> {tx("span", "f_pts")}</strong>
{tx("span", "f_ejemplo", 'style="font-size:16px;color:#B9C3BD"')}
</div>
<button type="button" class="boton boton--sol" id="abrir-regalo" aria-expanded="false" aria-controls="regalar" style="min-height:60px" data-t="f_regalar">{es("f_regalar")}</button>
</section>

<form class="tarjeta formulario sube" id="regalar" aria-labelledby="regalar-tit" novalidate hidden style="border-color:var(--teja);border-radius:28px;padding:clamp(22px,3vw,30px);flex-direction:row;flex-wrap:wrap;align-items:flex-end">
{tx("h2", "f_regTit", 'id="regalar-tit" style="flex-basis:100%;font-size:26px"')}
<label class="campo" style="flex:2 1 260px">{tx("span", "f_aQuien")}<input type="text" name="quien" maxlength="60" {ph("f_aQuienPh")}></label>
<label class="campo" style="flex:1 1 150px">{tx("span", "f_cuantos")}<input type="number" name="cuantos" inputmode="numeric" min="1" value="10"></label>
<button type="submit" class="boton boton--teja" style="flex:1 1 170px;min-height:56px" data-t="f_regBtn">{es("f_regBtn")}</button>
<p class="aviso aviso--error" id="error-regalo" role="alert" hidden style="flex-basis:100%"></p>
</form>
<p class="aviso aviso--ok sube" id="hecho-regalo" role="status" hidden style="padding:16px 20px;border-radius:18px;font-size:18px"></p>

<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start">
<section class="tarjeta" style="flex:2 1 440px;min-width:0;border-radius:28px;padding:clamp(22px,3vw,30px)" aria-labelledby="historial">
{tx("h2", "f_historial", 'id="historial" style="font-size:26px;margin-bottom:12px"')}
<ul class="historial" id="historial-lista">
<li>{tx("span", "f_h1")}<strong class="mas">+[X]</strong></li>
<li>{tx("span", "f_h2")}<strong class="menos">−[X]</strong></li>
<li>{tx("span", "f_h3")}<strong class="mas">+[X]</strong></li>
</ul>
</section>
<section style="flex:1 1 320px;min-width:0;background:var(--teja-claro);border-radius:28px;padding:clamp(22px,3vw,30px);display:flex;flex-direction:column;gap:14px" aria-labelledby="ayudo">
{tx("h2", "f_ayudo", 'id="ayudo" style="font-size:26px"')}{tx("p", "f_ayudoTxt", 'style="font-size:17px;color:#4A2A18"')}
<p id="ayudo-vacio" style="padding:18px;border-radius:16px;border:2px dashed #D9B7A5;font-size:17px;color:#4A2A18;text-align:center" data-t="f_nadie">{es("f_nadie")}</p>
<ul id="ayudo-lista" style="display:flex;flex-direction:column;gap:10px"></ul>
<form class="formulario sube" id="form-persona" novalidate hidden style="gap:10px;padding:14px;border-radius:16px;background:#fff">
<label class="campo" style="font-size:16px">{tx("span", "f_pNombre")}<input type="text" name="nombre" maxlength="60" required></label>
<label class="campo" style="font-size:16px">{tx("span", "f_pRel")}<input type="text" name="relacion" maxlength="60" {ph("f_pRelPh")}></label>
<button type="submit" class="boton boton--mar boton--ancho" style="min-height:52px;font-size:18px" data-t="f_guardar">{es("f_guardar")}</button>
</form>
<button type="button" class="boton boton--linea boton--ancho" id="abrir-persona" aria-expanded="false" aria-controls="form-persona" style="min-height:56px;font-size:18px" data-t="f_anadir">{es("f_anadir")}</button>
</section>
</div>
</div>'''


if __name__ == '__main__':
    pagina('inicio', 'tit_inicio', p_inicio(), 'index.html')
    pagina('plataformas', 'm_plataformas', p_plataformas(), 'plataformas.html')
    pagina('puntos', 'm_puntos', p_puntos(), 'puntos.html')
    pagina('confianza', 'm_confianza', p_confianza(), 'confianza.html')
    pagina('ayuda', 'm_ayuda', p_ayuda(), 'ayuda.html')
    pagina('ideas', 'm_ideas', p_ideas(), 'ideas.html')
    pagina('nosotros', 'm_nosotros', p_nosotros(), 'nosotros.html')
    pagina('contacto', 'm_contacto', p_contacto(), 'contacto.html')
    pagina('perfil', 'tit_perfil', p_perfil(), 'perfil.html')
    textos = {k: {'es': v[0], 'ca': v[1]} for k, v in T.items()}
    with open(os.path.join(RAIZ, 'assets', 'textos.js'), 'w', encoding='utf-8') as f:
        f.write('/* Generado por herramientas/generar.py a partir de herramientas/textos.py. No editar a mano. */\n')
        f.write('window.TEXTOS = ' + json.dumps(textos, ensure_ascii=False, indent=0) + ';\n')
    print('Páginas generadas.')
