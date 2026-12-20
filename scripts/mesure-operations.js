/* Mesure de l'usage des opérations dans les copies de dissertation.
   Lecture seule : ne modifie rien. Usage : node scripts/mesure-operations.js [id] [--strict]
   Quatre contrôles objectifs, phrase par phrase :
   1. couverture : chaque sous-partie a au moins deux phrases et se termine par une analyse ; chaque partie cite au moins deux passages ;
   2. économie : pas de phrase sans fonction, pas de phrase qui redit la précédente, pas de phrase trop longue ;
   3. rendement des citations : chaque citation est suivie, dans les deux phrases suivantes, d'une analyse qui en reprend un mot ;
   4. chaînage : chaque transition reprend un mot de la phrase qui la précède et de celle qui la suit. */
const { load } = require('./dissertations-v16.js');

const STOP = new Set('dans pour avec cette comme mais donc plus tout tous être sont elle elles leur leurs sans sous entre aussi alors ainsi encore même celui celle ceux depuis vers chez ainsi quand dont ce que qui quoi lequel puis car'.split(' '));
const stems = s => new Set((s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').match(/[a-z]{5,}/g) || []).filter(w => !STOP.has(w)).map(w => w.slice(0, 5)));
const shared = (a, b) => { const A = stems(a), B = stems(b); return [...A].filter(x => B.has(x)); };
const hasQuote = t => /«[^»]{8,}»/u.test(t);
const sub = f => { const m = /^\s*(III|II|I)\.(\d)/.exec(f || ''); return m ? m[1] + '.' + m[2] : ''; };
const isTr = f => /^\s*Transition\b/i.test(f || '');

function mesure(d) {
  const warn = [];
  let n = 0, ok = 0;
  const test = (cond, msg) => { n++; if (cond) ok++; else warn.push(msg); };
  const parts = (d.copy || []).slice(1, 4);
  parts.forEach(([h, ss], pi) => {
    const groups = {}; const order = [];
    ss.forEach(([t, f], i) => {
      if (isTr(f)) return;
      const s = sub(f); if (!groups[s]) { groups[s] = []; order.push(s); }
      groups[s].push([t, f, i]);
    });
    test(ss.filter(([t, f]) => !isTr(f) && hasQuote(t)).length >= 2, `${h.split('.')[0]}. : moins de deux citations dans la partie`);
    for (const s of order) {
      const g = groups[s];
      // 1. couverture
      test(g.length >= 2, `${s} : une seule phrase`);
      test(!hasQuote(g[g.length - 1][0]), `${s} : se termine sur une citation, sans analyse`);
      // 2. économie
      const labels = g.map(([, f]) => f);
      test(new Set(labels).size === labels.length, `${s} : deux phrases portent la même fonction`);
      g.forEach(([t, f], k) => {
        test(t.split(/\s+/).length <= 62, `${s} : phrase de ${t.split(/\s+/).length} mots (« ${t.slice(0, 40)}… »)`);
        if (k > 0) {
          const a = stems(t), b = stems(g[k - 1][0]);
          const j = [...a].filter(x => b.has(x)).length / Math.max(1, Math.min(a.size, b.size));
          test(j < 0.7 || a.size < 4, `${s} : redit la phrase précédente (« ${t.slice(0, 40)}… »)`);
        }
        // 3. rendement des citations
        if (hasQuote(t) && k < g.length - 1) {
          const quoted = (t.match(/«([^»]+)»/gu) || []).join(' ');
          const next = g.slice(k + 1, k + 3).map(x => x[0]).join(' ');
          test(shared(quoted, next).length > 0 || shared(t, next).length >= 2, `${s} : la citation de « ${t.slice(0, 40)}… » n'est reprise ni par la phrase suivante ni par la suivante encore`);
        }
      });
    }
    // 4. chaînage
    const tr = ss.findIndex(([, f]) => isTr(f));
    if (tr > 0 && parts[pi + 1]) {
      const prev = ss[tr - 1][0], tt = ss[tr][0], next = parts[pi + 1][1][0][0];
      test(shared(prev, tt).length > 0, `transition après ${h.split('.')[0]} : ne reprend rien de la phrase qui la précède`);
      test(shared(tt, next).length > 0 || shared(tt, parts[pi + 1][1].slice(0, 3).map(x => x[0]).join(' ')).length > 0, `transition après ${h.split('.')[0]} : la partie suivante ne la reprend pas`);
    }
  });
  return { n, ok, warn };
}

const arg = process.argv.slice(2);
const strict = arg.includes('--strict');
const only = arg.find(a => !a.startsWith('--'));
const all = load();
let bad = 0;
for (const [id, d] of Object.entries(all)) {
  if (only && id !== only) continue;
  const r = mesure(d);
  const pct = Math.round(100 * r.ok / r.n);
  console.log(`${String(pct).padStart(3)} %  ${id}  (${r.ok}/${r.n})`);
  if (only || r.warn.length <= 4) r.warn.forEach(w => console.log('       - ' + w));
  else r.warn.slice(0, 4).forEach(w => console.log('       - ' + w)), console.log(`       … et ${r.warn.length - 4} autres (id en argument pour tout voir)`);
  if (pct < 90) bad++;
}
if (strict && bad) process.exitCode = 1;
