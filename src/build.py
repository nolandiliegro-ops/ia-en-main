#!/usr/bin/env python3
"""IA EN MAIN — génère <racine du dépôt>/<slug>/index.html (site GitHub Pages) pour chaque clients/<slug>.json."""
import json, glob, os, sys, html
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, '..')
import hashlib, shutil
tpl = open(os.path.join(ROOT, 'page.html'), encoding='utf-8').read()
V = hashlib.md5((open(os.path.join(ROOT,'app.js')).read()+open(os.path.join(ROOT,'app.css')).read()).encode()).hexdigest()[:8]
only = sys.argv[1:]
for f in sorted(glob.glob(os.path.join(ROOT, 'clients', '*.json'))):
    c = json.load(open(f, encoding='utf-8'))
    if only and c['slug'] not in only:
        continue
    out = (tpl.replace('__V__', V).replace('__TITLE__', html.escape(c['title']))
              .replace('__OGDESC__', html.escape(c['ogdesc']))
              .replace('__OGIMG__', html.escape(c['ogimg']))
              .replace('__FONTS__', html.escape(c['fonts']))
              .replace('__VARS__', ';'.join(f'{k}:{v}' for k, v in c['vars'].items()))
              .replace('__CONFIG__', json.dumps(c, ensure_ascii=False).replace('</', '<\\/')))
    if c.get('vous'):
        out = out.replace('../app.js?v=', '../app-vous.js?v=')
    d = os.path.join(OUT, c['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    print('ok', c['slug'], len(out))
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(
    '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>IA EN MAIN</title></head>'
    '<body style="font-family:sans-serif;padding:40px">IA EN MAIN</body></html>')
for n in ('app.js','app.css','db.js'): shutil.copy(os.path.join(ROOT,n),os.path.join(OUT,n))
open(os.path.join(OUT,'.nojekyll'),'w').close()
# Variante au vouvoiement : mêmes écrans, textes de l'interface au « vous ».
VOUS = [
 ("Sur ton téléphone, appuie sur le micro du clavier et parle", "Sur votre téléphone, appuyez sur le micro du clavier et parlez"),
 ("'Ta réponse…'", "'Votre réponse…'"),
 ('placeholder="Ton prénom"', 'placeholder="Votre prénom"'),
 ("Indique ton prénom pour que je sache que c\\'est toi.", "Indiquez votre prénom pour que je sache que c\\'est vous."),
 ("Reviens un écran en arrière et coche d\\'abord ce que tu voudrais.", "Revenez un écran en arrière et cochez d\\'abord ce que vous voudriez."),
 ("Envoyé ✓ (tu peux renvoyer si tu modifies)", "Envoyé ✓ (vous pouvez renvoyer si vous modifiez)"),
 ("Appuie sur « Copier mes réponses » et envoie-les-moi sur WhatsApp.", "Appuyez sur « Copier mes réponses » et envoyez-les-moi sur WhatsApp."),
 ("Copié ✓ — colle-le sur WhatsApp", "Copié ✓"),
 ("Copie impossible : sélectionne le texte ci-dessous", "Copie impossible : sélectionnez le texte ci-dessous"),
 ("Sélectionne ce texte à la main et copie-le", "Sélectionnez ce texte à la main et copiez-le"),
 ('Coche tout ce qui te parle. Recliquer décoche.', 'Cochez tout ce qui vous parle. Recliquer décoche.'),
 ("touche dans l\\'ordre : 1, 2, 3.", "touchez dans l\\'ordre : 1, 2, 3."),
 ('placeholder="Autre chose ? Écris-le ici"', 'placeholder="Autre chose ? Écrivez-le ici"'),
]
js = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
manquants = [a for a, b in VOUS if a not in js]
if manquants:
    sys.exit('app-vous.js : textes introuvables dans app.js : ' + ' | '.join(manquants))
for a, b in VOUS:
    js = js.replace(a, b)
open(os.path.join(OUT, 'app-vous.js'), 'w', encoding='utf-8').write(js)
