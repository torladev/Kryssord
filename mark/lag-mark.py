"""Lager mark/index.html fra dagens-ord/index.html.

Marks versjon er samme app, men med flere temaer for en voksen som lærer norsk,
egen lagring og et design inspirert av en irsk pub. Kjør fra repoets rotmappe:
    python3 mark/lag-mark.py
Kjør skriptet på nytt når dagens-ord/index.html er endret, så får Mark rettelsene.
"""
import pathlib
rot = pathlib.Path(__file__).resolve().parent.parent
s = (rot / 'dagens-ord/index.html').read_text()

def rep(o, n):
    global s
    assert s.count(o) == 1, o
    s = s.replace(o, n)

# Nye temaer: ord, vanlig hint og kort hint
t = (rot / 'mark/ord-mark.txt').read_text()
parts, cur, lines = [], None, []
for l in t.splitlines():
    if l.startswith('@'):
        if cur: parts.append(f"{cur}:`" + "\n".join(lines) + "`")
        cur, lines = l[1:], []
    elif l: lines.append(l)
parts.append(f"{cur}:`" + "\n".join(lines) + "`")
a = s.index('const RAW={'); b = s.index('};', a)
s = s[:b] + ',\n' + ',\n'.join(parts) + s[b:]
rep("['fortid','Før i tiden'],", "['fortid','Før i tiden'],['pub','På puben'],['jobb','Jobb og kontor'],['by','Byen og transport'],"
    "['reise','Reise og ferie'],['fritid','Fritid og sport'],['kropp','Kropp og helse'],['folk','Følelser og familie'],"
    "['tid','Tid og datoer'],['sprak','Skole og språk'],['tekno','Mobil og internett'],['handel','Handel og penger'],")

# Egen lagring, så Mark og mamma ikke deler fremdrift på samme nettsted
rep("const KEY='dagensord.v1';", "const KEY='norskord.v1';")
# Begge spill starter på Lett
rep("lvCw:'mer',lvWs:'lett'", "lvCw:'lett',lvWs:'lett'")
rep("S.lvCw=ok(S.level)?S.level:'mer';", "S.lvCw=ok(S.level)?S.level:'lett';")

# Tekster
rep("<title>Dagens ord</title>", "<title>Norsk ord</title>")
rep('<h1 id="ttl">Dagens ord</h1>', '<h1 id="ttl">Norsk ord</h1>')
rep("v==='ws'?'Ordjakt':'Dagens ord'", "v==='ws'?'Ordjakt':'Norsk ord'")
rep('<p class="hello" id="hello">God dag! Hva har du lyst til i dag?</p>', '<p class="hello" id="hello">Hei! Klar for litt norsk i dag?</p>')
rep("+' Hva har du lyst til i dag?';", "+' Klar for litt norsk i dag?';")
rep("<span>Store ruter og enkle hint. Du kan alltid få hjelp med en bokstav.</span>",
    "<span>Løs kryssord med enkle hint på norsk. Trykk «Vis ordet» hvis du står fast.</span>")

# Design: irsk pub, stout-svart, kremhvitt skum, gull og kløvergrønt
pub = '''
/* ---------- Irsk pub: stout-svart, kremhvitt skum, gull og kløvergrønt ---------- */
:root{color-scheme:dark;
--bg:#15100c;--paper:#221913;--ink:#f3e8d0;--line:#cdb48a;--blank:#0b0806;--soft:#2c2119;--soft2:#cdb48a;
--sel:#e2b24a;--word:#28402a;--ok:#221913;--okInk:#a6dc8f;--giv:#e2b24a;--bad:#6a3512;--muted:#bba985;
--blk1:#0a0705;--blk2:#2b1e15;--cell:#f6eedb;
--cellBg:#f6eedb;--cellInk:#1d140e;--cellOk:#2d6a2a;--cellGiv:#8a5512;--cellWord:#cfe6bd;--cellBad:#f09a4e;
--gridLine:#1d140e;--gridEdge:#cdb48a;
--serif:"Playfair Display","Source Serif 4",Georgia,serif}
:root[data-theme]{color-scheme:dark}
body{background:radial-gradient(120% 80% at 50% -10%,#2a1d14 0%,var(--bg) 60%) fixed}
header{border-bottom:4px double var(--sel)}
.hello{color:var(--sel)}
.card{border-color:var(--line);background:linear-gradient(180deg,#261c15,#1d1510)}
.card em,.btn.pri{border-color:#1d140e}
.wc{border-color:#f6eedb}
.tema{border:1px solid #3d5c3d}
/* Illustrasjonene på forsiden: mørke bokstaver på de lyse rutene */
.card svg{--ink:#1d140e;--word:#cfe6bd}
'''
rep("</style>", pub + "</style>")
rep("family=Atkinson+Hyperlegible:wght@400;700&", "family=Atkinson+Hyperlegible:wght@400;700&family=Playfair+Display:wght@700;800&")
(rot / 'mark/index.html').write_text(s)
print('Laget mark/index.html')
