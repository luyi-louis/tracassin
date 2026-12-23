#!/usr/bin/env python3
"""
================================================================================
  Tutorial slides of Observatoire — tools/build-tutorial.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-23
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  Writes docs/studies/tutorial-v<version>.html: the French tutorial, one
  standalone file of slides. The pictures are taken from src/Observatoire.html in
  a browser, and every figure of the texts is read there: nothing is retyped.

USAGE
--------------------------------------------------------------------------------
  BROWSER_PATH=<chromium> <python with Playwright> -B tools/build-tutorial.py

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-23  First version.
================================================================================
"""
import base64
import html
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DOI = '10.5281/zenodo.17408896'  # every version of the Zenodo record
REPOSITORY = 'https://github.com/luyi-louis/observatoire'

STYLE = '''
*{box-sizing:border-box}
html,body{margin:0;background:#14181f}
body{font:21px/1.5 "Segoe UI",system-ui,sans-serif;color:#1b2230}
.slide{position:relative;width:1280px;height:720px;margin:0 auto 24px;padding:52px 60px 56px;background:#fff;overflow:hidden;display:flex;flex-direction:column}
h1{font-size:62px;line-height:1.08;font-weight:600;margin:0 0 18px}
h2{font-size:34px;line-height:1.2;font-weight:600;margin:0 0 24px}
p{margin:0 0 14px}ul,ol{margin:0;padding-left:1.1em}li{margin:0 0 12px}
b{font-weight:600}a{color:#2b6cb0}
code{font:17px/1.5 "Cascadia Mono",Consolas,ui-monospace,monospace;background:#eef1f5;padding:2px 7px;border-radius:5px;overflow-wrap:anywhere}
.dim{color:#5b6575}.formula{font:23px/1.5 "Cambria Math",Cambria,Georgia,serif;background:#eef1f5;border-radius:6px;padding:8px 16px}
.cols{flex:1;min-height:0;display:grid;grid-template-columns:var(--cols,400px 1fr);gap:40px;align-items:start}
.pic{position:relative;margin:0;justify-self:center;max-width:100%}
.pic img{display:block;max-width:100%;max-height:var(--h,540px);border:1px solid #dde1e8;border-radius:8px}
.mark{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#eb6834;color:#fff;font-weight:600;font-size:16px;line-height:26px;text-align:center;box-shadow:0 0 0 2px #fff}
.marks{list-style:none;padding:0}.marks li{display:grid;grid-template-columns:26px 1fr;gap:12px}.marks .mark{position:static;margin:3px 0 0;box-shadow:none}
table{border-collapse:collapse;width:100%;font-size:19px}th,td{text-align:left;padding:9px 12px;border-bottom:1px solid #dde1e8}th{color:#5b6575;font-weight:500}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.cards>div{border:1px solid #dde1e8;border-radius:8px;padding:28px 26px;min-height:360px}.cards h3{font-size:27px;font-weight:600;margin:0 0 16px}.cards p{font-size:22px}
.foot{position:absolute;left:60px;bottom:18px;margin:0;font-size:14px;color:#5b6575}
.title{background:#1f2733;color:#d8dee8;padding:0;flex-direction:row}.title>div{width:520px;padding:150px 0 0 60px}.title .dim,.title .foot{color:#8d99ab}
.title img{position:absolute;right:110px;top:50px;height:620px;border-radius:8px}
nav{display:none}
@media screen{
 .live{overflow:hidden}.live .slide{display:none;position:absolute;left:50%;top:50%;margin:0;transform:translate(-50%,-50%) scale(var(--scale,1))}.live .slide.on{display:flex}
 .live nav{position:fixed;right:14px;bottom:12px;z-index:2;display:flex;gap:6px}
 nav button{width:38px;height:32px;font-size:18px;line-height:1;border:1px solid #5b6575;border-radius:6px;background:#1f2733;color:#d8dee8;cursor:pointer;opacity:.75}nav button:hover{opacity:1}nav button:focus-visible{outline:2px solid #6ea8e6}
}
@media print{@page{size:1280px 720px;margin:0}.slide{margin:0;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''

SCRIPT = '''
const slides=[...document.querySelectorAll('.slide')];let n=0;
function show(i,write=true){n=Math.max(0,Math.min(slides.length-1,i));slides.forEach((s,k)=>s.classList.toggle('on',k===n));if(write)history.replaceState(null,'','#'+(n+1))}
function fit(){document.documentElement.style.setProperty('--scale',Math.min(innerWidth/1280,innerHeight/720))}
document.body.classList.add('live');fit();addEventListener('resize',fit);
const fromHash=()=>show((parseInt(location.hash.slice(1))||1)-1,false);fromHash();addEventListener('hashchange',fromHash);
document.getElementById('prev').onclick=()=>show(n-1);document.getElementById('next').onclick=()=>show(n+1);
addEventListener('keydown',e=>{const go={ArrowRight:n+1,ArrowDown:n+1,PageDown:n+1,ArrowLeft:n-1,ArrowUp:n-1,PageUp:n-1,Home:0,End:slides.length-1}[e.key]??(e.key===' '&&e.target.tagName!=='BUTTON'?n+1:null);if(go===null)return;e.preventDefault();show(go)});
'''

# Read in the page once the example is open: the figures quoted by the slides.
FACTS = '''()=>{const m=n=>$('metrics').children[n].querySelector('.value').textContent,r=visible.at(-1),by={};
 for(const s of allSeries()){const k=s.source+'|'+s.frequency;(by[k]??={source:s.source,frequency:t('archive.'+s.frequency),names:[],start:s.start,end:s.end}).names.push(assetName(s.asset));if(s.start<by[k].start)by[k].start=s.start;if(s.end>by[k].end)by[k].end=s.end}
 return {version:APP_VERSION,last:m(0),change:m(1),cagr:m(2),vol:m(3),dd:m(4),start:visible[0].date,end:r.date,lower:fmtValue(r.lower),upper:fmtValue(r.upper),rsi:fmt(r.rsi,0),macd:fmtValue(r.macd),signal:fmtValue(r.signal),count:allSeries().length,sources:Object.values(by)}}'''


def month(date):
    names = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
    return f'{names[int(date[5:7]) - 1]}\u00a0{date[:4]}'


def shoot(browser):
    """The pictures (data addresses), the marks of the first one, and the facts."""
    page = browser.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1.5)
    page.add_init_script("localStorage.setItem('observatoire.theme','light');localStorage.setItem('observatoire.language','fr')")
    page.goto((ROOT / 'src' / 'Observatoire.html').as_uri())
    blank, pictures = browser.new_page(), {}

    def keep(name, target=None):
        page.mouse.move(1436, 896)
        page.wait_for_timeout(350)
        png = (page.locator(target) if target else page).screenshot()
        pictures[name] = blank.evaluate('''async d=>{const i=new Image();i.src=d;await i.decode();const c=document.createElement('canvas');
          c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);return c.toDataURL('image/webp',.9)}''',
                                        'data:image/png;base64,' + base64.b64encode(png).decode())

    page.locator('#tour').wait_for()
    for _ in range(3):  # to the step « period »
        page.locator('#tourNext').click()
        page.locator('#tourDo').click()
    keep('tour')
    page.evaluate('endTour()')
    # In the margin of each part, so that no mark hides a control.
    marks = page.evaluate('''()=>['side','seriesSelect','metrics','price','momentum'].map(id=>{const e=['side','metrics'].includes(id)?$(id):$(id).closest('.card'),r=e.getBoundingClientRect();
      const [x,y]=id==='side'?[r.width/2,650]:[r.left-(id==='momentum'?5:13),r.top+Math.min(r.height/2,150)];return [100*x/innerWidth,100*y/innerHeight]})''')
    keep('screen')
    page.evaluate("showPage('overview')")
    keep('overview', '#overviewPage')
    page.evaluate("showPage('analysis');$('bb').click()")
    facts = page.evaluate(FACTS)
    keep('metrics', '#metrics')
    keep('price', '.price-card')
    keep('rsi', '.chartcard:has(#momentum)')
    keep('vol', '.chartcard:has(#risk)')
    page.evaluate('''document.querySelector('[data-momentum="macd"]').click();document.querySelector('[data-risk="draw"]').click()''')
    keep('macd', '.chartcard:has(#momentum)')
    keep('draw', '.chartcard:has(#risk)')
    page.evaluate("$('bb').click();openAsset('ratio')")
    facts['ratio'] = page.evaluate("$('metrics').children[0].querySelector('.value').textContent")
    facts['pair'] = page.evaluate('ratioName()')
    keep('ratio')
    page.add_style_tag(content='dialog::backdrop{background:#fff}')
    page.evaluate("$('importBtn').click()")
    keep('import', '#importDialog')
    page.close()
    blank.close()
    return pictures, marks, facts


def slides(pic, marks, f):
    def image(name, alt, extra=''):
        return f'<figure class="pic"><img src="{pic[name]}" alt="{alt}">{extra}</figure>'

    def two(title, text, picture, cols='400px 1fr', height=540):
        return f'<h2>{title}</h2><div class="cols" style="--cols:{cols};--h:{height}px"><div>{text}</div>{picture}</div>'

    dots = ''.join(f'<span class="mark" style="left:{x:.1f}%;top:{y:.1f}%">{i}</span>' for i, (x, y) in enumerate(marks, 1))
    parts = ['<b>Barre latérale</b> : recherche, actifs, pages', '<b>Série, unité, dates</b>', '<b>Cinq chiffres</b> de la période',
             '<b>Cours</b> et moyennes', '<b>Dynamique</b>, puis risque dessous']
    legend = ''.join(f'<li><span class="mark">{i}</span><span>{p}</span></li>' for i, p in enumerate(parts, 1))
    rows = ''.join(f'<tr><td>{html.escape(s["source"])}</td><td>{html.escape(", ".join(s["names"]))}</td><td>{s["frequency"]}</td><td>{s["start"]} – {s["end"]}</td></tr>'
                   for s in f['sources'])
    start, end = month(f['start']), month(f['end'])
    return [
        ('title', f'''<div><h1>Observatoire</h1><p>Lire les cours de l’or, de l’argent, du cuivre, du pétrole et du bitcoin.</p>
          <p class="dim">Tutoriel · version {f["version"]}<br>Louis Tomczyk</p></div><img src="{pic["price"]}" alt="Cours de l’or, moyennes mobiles et bandes de Bollinger">'''),
        ('', f'''<h2>Trois façons d’ouvrir l’application</h2><div class="cards">
          <div><h3>Dans un navigateur</h3><p>Double-clic sur <code>Observatoire.html</code>.</p><p>Windows, macOS, Linux. Rien à installer, aucune connexion.</p></div>
          <div><h3>AppImage Linux</h3><p>Rendre le fichier exécutable (Propriétés), puis double-clic.</p><p>Avec Python 3.9 ou plus, elle peut aussi récupérer les derniers cours.</p></div>
          <div><h3>Page et collecte</h3><p>Dans le dossier des sources :</p><p><code style="font-size:15px">python3 src/actualiser_cours.py<br>--serve</code></p><p>puis ouvrir <code>http://127.0.0.1:8765</code>.</p></div></div>
          <p style="margin-top:34px">Français, anglais ou russe, thème clair ou sombre : page <b>Réglages</b>.</p>'''),
        ('', two('La visite guidée s’ouvre au premier lancement', '''<p>Huit étapes sur un exemple : le cours de l’or sur dix ans.</p>
          <p>Le cadre montre où agir. Vous faites le geste, ou <b>Le faire pour moi</b> le fait.</p>
          <p>Pour la revoir : page <b>Aide</b>, bouton <b>Visite guidée</b>.</p>''', image('tour', 'Étape de la visite : choix de la période'), '330px 1fr')),
        ('', two('L’écran d’analyse', f'<ol class="marks">{legend}</ol>', image('screen', 'Page d’analyse de l’or', dots), '330px 1fr')),
        ('', f'''<h2>La vue d’ensemble compare les {f["count"]} séries</h2>
          <div class="cols" style="--cols:1fr;--h:440px">{image('overview', 'Tableau de toutes les séries')}</div>
          <p style="margin:0 0 26px">Un titre de colonne trie. <b>Filtrer…</b> réduit la liste. Une ligne ouvre la série.</p>'''),
        ('', f'''<h2>Cinq chiffres résument la période</h2>{image('metrics', 'Les cinq chiffres de la période')}
          <table style="margin-top:26px"><tr><th>Or, INSEE, {start} à {end}</th><th>Définition</th><th>Valeur</th></tr>
          <tr><td>Variation</td><td>dernier cours / premier cours − 1</td><td>{f["change"]}</td></tr>
          <tr><td>Rendement annualisé (CAGR)</td><td>taux annuel constant qui mène du premier au dernier cours</td><td>{f["cagr"]}</td></tr>
          <tr><td>Volatilité</td><td>écart-type des rendements logarithmiques mensuels × √12</td><td>{f["vol"]}</td></tr>
          <tr><td>Perte maximale</td><td>plus fort recul depuis un sommet de la période</td><td>{f["dd"]}</td></tr></table>'''),
        ('', two('Le cours, sa tendance et sa zone habituelle', f'''<ul><li><b>SMA 12 et 24</b> : moyennes des 12 et 24 derniers mois, la tendance de fond.</li>
          <li><b>Bandes de Bollinger</b> : moyenne sur 20 mois ± 2 écarts-types. {end.capitalize()} : {f["lower"]} à {f["upper"]} USD, pour un cours de {f["last"]} USD par once troy.</li>
          <li>Axe : cours, <b>base 100</b> pour comparer des évolutions, ou <b>logarithmique</b>.</li></ul>''',
                 image('price', 'Cours de l’or, moyennes et bandes'), '480px 1fr', 560)),
        ('', two('Le RSI : hausses ou baisses ?', f'''<p>Une jauge de 0 à 100, sur 14 mois.</p><ul><li><b>50</b> : hausses et baisses s’équilibrent.</li><li>Au-dessus de <b>70</b> : hausses fortes et régulières.</li>
          <li>Sous <b>30</b> : baisses dominantes.</li></ul><p>{end.capitalize()} : <b>{f["rsi"]}</b>.</p><p class="dim">Une tendance longue peut rester au-dessus de 70 des mois durant.</p>''',
                 image('rsi', 'RSI de l’or'))),
        ('', two('Le MACD : la hausse accélère-t-elle ?', f'''<p class="formula">MACD = EMA<sub>12</sub> − EMA<sub>26</sub></p>
          <p>Il se compare à son signal, sa moyenne sur 9 mois.</p><ul><li>Il passe au-dessus : la hausse accélère.</li><li>Il passe au-dessous : elle ralentit.</li></ul>
          <p>{end.capitalize()} : MACD {f["macd"]}, signal {f["signal"]} USD.</p>''', image('macd', 'MACD de l’or et son signal'))),
        ('', f'''<h2>Le risque : amplitude et recul</h2><div class="cols" style="--cols:1fr 1fr;--h:380px">
          <div>{image('vol', 'Volatilité de l’or sur 12 mois')}<p style="margin-top:16px"><b>Volatilité</b> : ampleur des variations sur 12 mois, sans leur sens.</p></div>
          <div>{image('draw', 'Recul de l’or depuis son sommet')}<p style="margin-top:16px"><b>Drawdown</b> : écart au plus haut atteint. Zéro : le cours est à son sommet.</p></div></div>'''),
        ('', two('Le ratio : un cours exprimé dans un autre', f'''<p><b>{f["pair"]}</b> vaut <b>{f["ratio"]}</b> en {end} : une once d’or s’échange contre {f["ratio"]} onces d’argent.</p>
          <p>Les deux listes choisissent la paire ; ⇄ l’inverse. L’unité est déduite.</p><p>Deux séries de même fréquence, sur leurs dates communes.</p>''', image('ratio', 'Ratio or / argent'), '330px 1fr')),
        ('', '''<h2>Zoomer, puis emporter le résultat</h2><div class="cards">
          <div><h3>Zoom</h3><p><b>Molette</b> : zoom.<br><b>Glisser</b> : une zone.<br><b>Double-clic</b> : vue entière.</p><p>Les trois graphes gardent les mêmes dates ; <b>Synchroniser les graphes</b> les sépare.</p></div>
          <div><h3>↓ SVG</h3><p>Le graphe affiché, en vectoriel, sur fond blanc. La source et la période sont notées dans la description du fichier.</p><p>Prêt pour un rapport ou un article.</p></div>
          <div><h3>↓ CSV</h3><p>Le cours et tous les indicateurs calculés, date par date, avec la source, la fréquence et l’unité.</p></div></div>'''),
        ('', two('Vos données et les derniers cours', '''<p><b>↑ Importer un CSV</b> : colonnes <code>date,prix</code>, dates <code>AAAA-MM</code>. Le fichier reste sur votre ordinateur.</p>
          <p><b>Sources &amp; mise à jour</b>, bouton <b>Rechercher les dernières données</b> : INSEE et Bitstamp. Il faut l’AppImage ou la page avec collecte, et Internet.</p>
          <p>Rien ne change avant votre accord.</p>''', image('import', 'Fenêtre d’import d’un CSV'), '520px 1fr')),
        ('', f'''<h2>D’où viennent les cours</h2><table><tr><th>Source</th><th>Séries</th><th>Fréquence</th><th>Période</th></tr>{rows}</table>
          <p style="margin-top:26px">Cours moyens par mois ou par an, pas des cotations en temps réel. Les séries de sources différentes ne sont jamais mises bout à bout.</p>
          <p><b>Ces indicateurs décrivent le passé.</b> Aucun ne prédit un cours ; rien ici n’est un conseil d’investissement.</p>'''),
        ('', f'''<h2>Pour aller plus loin</h2><ul><li><b>Aide</b> : une fiche par indicateur, ouverte aussi par le <b>?</b> de chaque graphe.</li>
          <li><b>Méthode de calcul</b> : formules, exemples chiffrés, conventions.</li><li><b>Rechercher…</b> : une série, une page ou une notion.</li></ul>
          <h2 style="margin-top:34px">Citer</h2><p>Tomczyk, L. (2026). <i>Observatoire — outils d’analyse de cours financier</i> (version {f["version"]}). Zenodo. <a href="https://doi.org/{DOI}">doi.org/{DOI}</a></p>
          <p>Code : <a href="{REPOSITORY}">{REPOSITORY.removeprefix("https://")}</a></p>'''),
    ]


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ.get('BROWSER_PATH'), headless=True)
        pictures, marks, facts = shoot(browser)
        browser.close()
    content = slides(pictures, marks, facts)
    body = '\n'.join(f'<section class="slide {kind}">{text}<p class="foot">Observatoire {facts["version"]} · {i} / {len(content)}</p></section>'
                     for i, (kind, text) in enumerate(content, 1))
    target = ROOT / 'docs' / 'studies' / f'tutorial-v{facts["version"]}.html'
    target.write_text(f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Observatoire {facts["version"]} — tutoriel</title>
<style>{STYLE}</style></head><body>
{body}
<nav aria-label="Diapositives"><button id="prev" aria-label="Précédente">‹</button><button id="next" aria-label="Suivante">›</button></nav>
<script>{SCRIPT}</script></body></html>
''', encoding='utf-8')
    print(f'{target.relative_to(ROOT)} : {len(content)} diapositives, {target.stat().st_size // 1024} Ko')


if __name__ == '__main__':
    main()
