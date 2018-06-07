import json,re,difflib
exec(open('bi_align.py',encoding='utf8').read().split("# draft RN stream")[0].replace("o=json.load","o=json.load"))
pre=o['pre']
lines=[l.strip() for l in open('draft.txt',encoding='utf8').read().replace('\f','\n').split('\n')]
i0=next(i for i,l in enumerate(lines) if l.startswith('INTANGAMARARA')); i1=next(i for i,l in enumerate(lines) if l.startswith('Ingingo ya 1 '))
def isrn(l):
    w=[nz(x) for x in l.split() if nz(x)]
    return bool(w) and sum(1 for x in w if x in V)/len(w)>=0.55 and sum(1 for x in w if x in FRS)/len(w)<0.25
D=[w for l in lines[i0:i1] if l and not re.fullmatch(r'\d{1,3}',l) and isrn(l) for w in l.split()]
body=[(pi,w) for pi,p in enumerate(pre) if 11<=pi<=27 for w in p.split()]
A=[nz(w) for pi,w in body]; B=[nz(w) for w in D]
sm=difflib.SequenceMatcher(None,A,B,autojunk=False); out={}
for tag,i1_,i2_,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for i,j in zip(range(i1_,i2_),range(j1,j2)): out.setdefault(body[i][0],[]).append(D[j])
    else:
        ca=''.join(A[i1_:i2_]); cb=''.join(B[j1:j2]); sim=difflib.SequenceMatcher(None,ca,cb).ratio() if ca and cb else 0
        if i2_>i1_ and j2>j1 and sim>=0.8:
            for w in D[j1:j2]: out.setdefault(body[i1_][0],[]).append(w)
        else:
            for i in range(i1_,i2_): out.setdefault(body[i][0],[]).append(body[i][1])
            print('pre-diff',[w for _,w in body[i1_:i2_]],D[j1:j2])
paras=[p for p in pre[4:11]]+[' '.join(out[k]) for k in sorted(out)]
json.dump(paras,open('rn_pre.json','w',encoding='utf8'),ensure_ascii=False)
for p in paras: print('|',p[:110])
