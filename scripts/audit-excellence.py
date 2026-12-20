#!/usr/bin/env python3
"""Audit d'excellence de commentaire-plan.com (voir AUDIT-EXCELLENCE.md).

Usage : python3 scripts/audit-excellence.py DOSSIER_DU_SITE_CONSTRUIT [--rapport FICHIER.md]
Le dossier est la copie jetable produite par le build de test (AGENTS.md, § 5).
Sortie : liste des écarts, classés en ERREUR (à corriger avant fusion) et À REVOIR
(à examiner ; un écart justifié est consigné dans la liste EXCEPTIONS ci-dessous).
Code de sortie : 1 s'il reste au moins une ERREUR, 0 sinon.
"""
import html, re, shutil, subprocess, sys, tempfile
from collections import Counter, defaultdict
from pathlib import Path

SITE = 'https://commentaire-plan.com/'

# Écarts examinés et acceptés, avec leur raison (critère -> pages).
EXCEPTIONS = {
    # Guillemets qui ne citent pas le texte étudié : traduction d'un titre, titre d'un autre poème.
    'citation-hors-texte': {
        'bac-commentaire-verlaine-nevermore-melancholia.html': ('jamais plus', 'après trois ans'),
    },
    'copie-structure': {
        'bac-commentaire-cioran-spermatozoide.html': 'microlecture d’un aphorisme en deux parties, assumée par la conclusion',
    },
}

# Vocabulaire réservé aux documents internes (AGENTS.md, § 2).
JARGON = [r'double aporie', r'\baporie', r'reprobl[ée]matis', r'noyau spécifique',
          r'Dictionnaire paradoxal', r'\bcondensation\b']
# Restes techniques visibles par les élèves (leçons du 26 octobre 2026).
DEBRIS = [r'\bundefined\b', r'\bNaN\b', r'\[object ', r"\['<", r'\{\{', r'\}\}']
# Termes de méthode retirés des pages élèves (décision du 17 octobre 2026), dans les fonctions de phrases.
METHODE_RETIREE = [r'\ble donné\b', r'\btransformation\b', r'\bTHÈSE\b']

def txt(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))

def norm(s):
    s = html.unescape(s).replace("'", '’').replace('\u00a0', ' ').replace('\u202f', ' ')
    s = re.sub(r'<br\s*/?>', ' / ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower()

def phrases(t):
    return [p for p in re.split(r'(?<=[.!?…])\s+(?=[«A-ZÀÂÉÈÊÎÔÛÇ])', t.strip()) if p.strip()]

class Audit:
    def __init__(self, root):
        self.root = Path(root)
        self.out = []          # (niveau, critère, page, détail)
    def add(self, niveau, critere, page, detail):
        if page in EXCEPTIONS.get(critere, {}):
            return
        self.out.append((niveau, critere, page, detail))

    # --- 1. Technique et référencement ---------------------------------------------
    def technique(self, pages):
        titles = defaultdict(list)
        for f, s in pages.items():
            noindex = re.search(r'name="robots"[^>]*noindex', s)
            if noindex or f in ('404.html', 'merci.html') or f.startswith('google'):
                continue
            can = re.search(r'<link rel="canonical" href="([^"]*)"', s)
            if not can:
                self.add('ERREUR', 'canonical', f, 'balise canonical absente')
            elif can.group(1) not in (SITE + f, SITE) or (can.group(1) == SITE and f != 'index.html'):
                self.add('ERREUR', 'canonical', f, 'canonical vers ' + can.group(1).replace(SITE, ''))
            t = re.search(r'<title>(.*?)</title>', s, re.S)
            if not t or not t.group(1).strip():
                self.add('ERREUR', 'titre', f, 'title absent')
            else:
                titles[html.unescape(t.group(1).strip())].append(f)
            if not re.search(r'<h1\b', s):
                self.add('ERREUR', 'titre', f, 'h1 absent')
            d = re.search(r'<meta name="description" content="([^"]*)"', s)
            if not d:
                self.add('ERREUR', 'description', f, 'meta description absente')
            elif not 70 <= len(html.unescape(d.group(1))) <= 170:
                self.add('À REVOIR', 'description', f, f'meta description de {len(html.unescape(d.group(1)))} caractères (70 à 170)')
        for t, fs in titles.items():
            if len(fs) > 1:
                for f in fs:
                    self.add('ERREUR', 'titre', f, f'title identique à {len(fs)-1} autre(s) page(s) : « {t[:60]} »')

    # --- 2. Langue visible par l'élève ---------------------------------------------
    def langue(self, pages):
        for f, s in pages.items():
            if f.startswith(('enseignants', 'hlp-professeurs', 'philosophie-professeurs', 'pot-bouille-professeurs')):
                continue
            body = s[s.find('<body'):]
            visible = txt(body)
            for rx in DEBRIS:
                m = re.search(rx, visible)
                if m:
                    self.add('ERREUR', 'débris technique', f, 'texte visible : « …' + visible[max(0, m.start()-40):m.end()+20].strip() + '… »')
            for rx in JARGON:
                m = re.search(rx, visible, re.I)
                if m:
                    self.add('ERREUR', 'jargon interne', f, '« …' + visible[max(0, m.start()-40):m.end()+20].strip() + '… »')
            # consignes : vouvoiement (étiquettes, aides, titres d'étapes, placeholders)
            consignes = ' '.join(re.findall(r'<label[^>]*>(.*?)</label>', body, re.S) +
                                 re.findall(r'placeholder="([^"]*)"', body) +
                                 re.findall(r'data-feedback-instruction="([^"]*)"', body))
            c = re.sub(r'«.*?»', ' ', txt(consignes), flags=re.S)
            c = re.sub(r'[–—]\s[^.!?]*[.!?]', ' ', c)      # répliques de dialogue citées
            m = re.search(r"\b(tu|ton|ta|tes|toi|t[’'])(?=\s|\b)", c, re.I)
            if m:
                self.add('ERREUR', 'vouvoiement', f, 'consigne : « …' + c[max(0, m.start()-50):m.end()+30].strip() + '… »')

    # --- 3. Copies modèles rédigées dans la page -----------------------------------
    def copies(self, pages):
        for f, s in pages.items():
            for art in re.finditer(r'<article class="model-commentary"[^>]*>(.*?)</article>', s, re.S):
                self.copie(f, s, art.group(1))

    def copie(self, f, s, a):
        ps = [(re.search(r'data-h="([^"]*)"', at).group(1) if 'data-h=' in at else '', t)
              for at, t in re.findall(r'<p((?:\s+[\w-]+="[^"]*")*)\s*>(.*?)</p>', a, re.S)]
        n = len(ps)
        trans = [(h, t) for h, t in ps if h and h.upper().startswith('TRANSITION')]
        if n != 13 or len(trans) != 2:
            self.add('ERREUR', 'copie-structure', f, f'{n} paragraphes et {len(trans)} transitions (attendu : 13 et 2)')
        for h, t in trans:
            q = txt(t).strip()
            if not q.endswith('?'):
                self.add('ERREUR', 'transition', f, f'{h} n’est pas une question : « {q[:80]} »')
            if re.search(r'suffi(t|sent)-(il|elle|ils|elles)', q):
                self.add('ERREUR', 'transition', f, f'{h} en « suffit-il » : « {q[:80]} »')
        labels = re.findall(r'data-f="([^"]*)"', a)
        for lab in labels:
            for rx in METHODE_RETIREE:
                if re.search(rx, lab):
                    self.add('ERREUR', 'fonction', f, f'fonction de phrase avec un terme de méthode retiré : « {lab[:80]} »')
        plain = txt(a)
        # sous-parties : de 3 à 5 phrases ; aucun paragraphe d'une phrase hors transitions
        for h, t in ps:
            if h.upper().startswith('TRANSITION'):
                continue
            k = len(re.findall(r'data-f=', t)) or len(phrases(txt(t)))
            if k == 1:
                self.add('ERREUR', 'copie-structure', f, f'paragraphe d’une phrase : « {txt(t).strip()[:70]} »')
            elif k > 6 and not h.lower().startswith(('intro', 'conclu')):
                self.add('À REVOIR', 'brièveté', f, f'sous-partie de {k} phrases ({h[:40] or "sans titre"})')
        # brièveté
        words = len(plain.split())
        if words > 1300:
            self.add('À REVOIR', 'brièveté', f, f'copie de {words} mots (repère : 1 300 au plus)')
        for p in phrases(plain):
            sans_cit = re.sub(r'«.*?»', '«»', p)          # les vers cités ne comptent pas
            if len(sans_cit.split()) > 50:
                self.add('À REVOIR', 'brièveté', f, f'phrase de {len(sans_cit.split())} mots hors citations : « {p[:70]}… »')
        # redites : une même citation reprise plus de deux fois
        titre = norm(' '.join(re.findall(r'<(?:h1|title)[^>]*>(.*?)</(?:h1|title)>', s, re.S)))
        qs = Counter(norm(q) for q in re.findall(r'«\s*(.*?)\s*»', plain) if len(q.split()) >= 2 and norm(q) not in titre)
        for q, c in qs.items():
            if c > 2:
                self.add('À REVOIR', 'redite', f, f'citation « {q[:50]} » reprise {c} fois')
        # procédés reliés au Petit manuel
        if 'commentaire' in f and len(re.findall(r'data-m="', a)) < 3:
            self.add('À REVOIR', 'procédés', f, f'{len(re.findall(r"data-m=", a))} procédé(s) relié(s) au Petit manuel (repère : 3 au moins)')
        # exactitude des citations quand le texte étudié est publié dans la page
        vers = re.findall(r'<p class="vers">(?:<span class="line-no">\d+</span>)?(.*?)</p>', s)
        source = ' / '.join(vers)
        if not source:
            r = re.search(r'<div class="programme-reading"[^>]*>(.*?)</div>\s*(?:<p class="micro">|</div>)', s, re.S)
            source = r.group(1) if r else ''
        if source:
            ref = norm(source) + ' ' + norm(' / '.join(re.split(r'</p>\s*<p[^>]*>', source)))
            head = norm(' '.join(re.findall(r'<(?:h1|h3|title)[^>]*>(.*?)</(?:h1|h3|title)>', s, re.S)))
            for q in re.findall(r'«\s*(.*?)\s*»', plain):
                qn = norm(q).lstrip('— ').rstrip(' ,;.')
                if len(qn.split()) < 2 or qn in head or qn in ref.replace(' / ', ' ') or qn in ref:
                    continue
                if qn in EXCEPTIONS.get('citation-hors-texte', {}).get(f, ()):
                    continue
                self.add('ERREUR', 'citation', f, f'« {q[:70]} » introuvable dans le texte publié')
        # cohérence de la problématique
        lede = re.search(r'<p class="lede">(.*?)</p>', s, re.S)
        if lede and txt(lede.group(1)).strip().endswith('?') and ps:
            l = norm(lede.group(1))
            if l not in norm(ps[0][1]):
                self.add('ERREUR', 'problématique', f, 'la problématique de l’en-tête diffère de celle de l’introduction')

    # --- 4. Scripts publiés : syntaxe valide (script classique ou module) ----------
    def scripts(self):
        if not shutil.which('node'):
            return
        tmp = Path(tempfile.mkdtemp()) / 'm.mjs'
        for js in sorted(self.root.glob('*.js')):
            ok = subprocess.run(['node', '--check', str(js)], capture_output=True).returncode == 0
            if not ok:
                tmp.write_bytes(js.read_bytes())
                r = subprocess.run(['node', '--check', str(tmp)], capture_output=True, text=True)
                if r.returncode:
                    ligne = (r.stderr.strip().splitlines() or [''])[-1][:100]
                    self.add('ERREUR', 'script', js.name, f'syntaxe JavaScript invalide : {ligne}')

    def run(self):
        pages = {p.name: p.read_text(encoding='utf-8', errors='ignore') for p in sorted(self.root.glob('*.html'))}
        self.technique(pages); self.langue(pages); self.copies(pages); self.scripts()
        return pages

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    a = Audit(sys.argv[1]); pages = a.run()
    err = [x for x in a.out if x[0] == 'ERREUR']; rev = [x for x in a.out if x[0] != 'ERREUR']
    lines = [f'# Rapport d’audit d’excellence', '', f'{len(pages)} pages · {len(err)} erreur(s) · {len(rev)} point(s) à revoir', '']
    for niveau, group in (('ERREUR', err), ('À REVOIR', rev)):
        lines += [f'## {niveau}', '']
        by = defaultdict(list)
        for _, c, p, d in group: by[c].append((p, d))
        for c in sorted(by):
            lines.append(f'### {c} ({len(by[c])})')
            lines += [f'- `{p}` : {d}' for p, d in sorted(by[c])]
            lines.append('')
    rep = '\n'.join(lines)
    if '--rapport' in sys.argv:
        Path(sys.argv[sys.argv.index('--rapport') + 1]).write_text(rep, encoding='utf-8')
    print(rep if len(rep) < 6000 else rep[:6000] + '\n…')
    sys.exit(1 if err else 0)

if __name__ == '__main__':
    main()
