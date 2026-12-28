"""Builds content/meditation.json from a decompiled Wurm Unlimited server.
Usage: python extract_meditation.py <path to .../com/wurmonline/server>"""
import json, os, re, sys

text = open(sys.argv[1] + '/players/Cults.java', encoding='utf-8', errors='replace').read()
PATHS = ['Love', 'Hate', 'Knowledge', 'Insanity', 'Power']
STRING = r'"((?:[^"\\]|\\.)*)"'


def cases(method):
    """{case number: body} of the switch in a method; None is the default."""
    start = re.search(r'static [\w\[\]]+ %s\(' % method, text).start()
    end = re.compile(r'\n    }\n').search(text, start).start()
    parts = re.split(r'\n            (?=case \d+:|default:)', text[start:end])
    out = {}
    for p in parts[1:]:
        m = re.match(r'case (\d+):', p)
        out[int(m[1]) if m else None] = p
    return out


def one(body):
    m = re.search(STRING, body)
    if not m:
        print('no text in:', ' '.join(body.split()))
        return None
    return json.loads('"%s"' % m[1])


data = {'paths': {}, 'waiting': {}}
for p in PATHS:
    q, a = cases('getQuestionForLevelFor%sPath' % p), cases('getAnswerAlternativesForLevelFor%sPath' % p)
    c, s = cases('getCorrectAnswerForNextLevelFor%sPath' % p), cases('getCorrectAnswerStringForNextLevelFor%sPath' % p)
    wait = cases('getMeditationStringFor%sPath' % p)
    data['paths'][p] = [dict(level=n, question=one(q[n]), answers=[json.loads('"%s"' % x) for x in re.findall(STRING, a[n])],
                             correct=int(re.search(r'(?:return|=) (\d+);', c[n])[1])) for n in sorted(k for k in q if k is not None) if n in a and n in c]
    data['waiting'][p] = [one(wait[n]) for n in sorted(k for k in wait if k is not None)]
wait = cases('getMeditationStringForNoPath')
data['waiting']['Any'] = [one(wait[n]) for n in sorted(k for k in wait if k is not None)]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'meditation.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print({p: (len(data['paths'][p]), len(data['waiting'][p])) for p in PATHS}, len(data['waiting']['Any']))
