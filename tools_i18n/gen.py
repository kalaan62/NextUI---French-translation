# Régénère workspace/all/common/i18n_fr.h depuis tools_i18n/fr.py
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.dont_write_bytecode = True
from fr import T

def real(s):  # interprète \n et \uXXXX
    s = s.replace('\\n', '\n')
    return re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m[1], 16)), s)

def c(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'

pairs = {}
for line in T.split('\n'):
    if not line: continue
    en, fr = map(real, line.split('|', 1))
    spec = lambda x: re.findall(r'%[\d.]*[udsif]', x.replace('%%', '').replace('%.0s', '%s'))
    if 'Unlocked %B' not in en and spec(en) != spec(fr):
        sys.exit('Format différent : %r / %r' % (en, fr))
    if en != fr: pairs[en] = fr

out = os.path.join(here, '..', 'workspace', 'all', 'common', 'i18n_fr.h')
with open(out, 'w') as f:
    f.write('/* Fichier généré par tools_i18n/gen.py : ne pas modifier à la main */\n')
    for en, fr in pairs.items(): f.write('{%s, %s},\n' % (c(en), c(fr)))
print(len(pairs), 'traductions')
