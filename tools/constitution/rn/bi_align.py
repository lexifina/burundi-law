import json,re,difflib,csv,collections
o=json.load(open('ocr_paras.json',encoding='utf8'))
FRS=set('le la les de des du et est sont un une au aux en pour par que qui dans sur ou à ne pas se ses son sa leur toute tout tous cette ce il elle être peut peuvent doit lorsque ainsi aussi sans entre avec comme'.split())
nz=lambda w: re.sub(r"[\W_]","",w.lower())
V=set(nz(w) for k,v in o.items() for p in v for w in p.split())
# draft RN stream (ordered)
lines=[l.strip() for l in open('draft.txt',encoding='utf8').read().replace('\f','\n').split('\n')]
def isrn(l):
    w=[nz(x) for x in l.split() if nz(x)]
    if not w: return False
    return sum(1 for x in w if x in V)/len(w)>=0.55 and sum(1 for x in w if x in FRS)/len(w)<0.25
D=[]; started=False
for l in lines:
    if not l or re.fullmatch(r'\d{1,3}',l): continue
    m=re.match(r'^Ingingo ya (\d+)\s*(.*)$',l)
    if m: started=True; l=m.group(2)
    if not started or re.match(r'^Article \d+',l) or re.match(r'^(TITRE|CHAPITRE|SECTION|IKIGABANE|UMUTWE)',l): continue
    if l and isrn(l): D+=l.split()
# OCR stream
O=[]  # (article, para, word)
for k in [str(i) for i in range(1,293)]:
    for pi,p in enumerate(o[k]):
        for w in p.split(): O.append((k,pi,w))
A=[nz(w[2]) for w in O]; B=[nz(w) for w in D]
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
res=[]; log=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for i,j in zip(range(i1,i2),range(j1,j2)): res.append((O[i][0],O[i][1],D[j],'eq'))
    else:
        oa=O[i1:i2]; db=D[j1:j2]
        ca=''.join(A[i1:i2]); cb=''.join(B[j1:j2])
        sim=difflib.SequenceMatcher(None,ca,cb).ratio() if ca and cb else 0
        if oa and db and sim>=0.8 and len(set((a,p) for a,p,w in oa))==1:
            for w in db: res.append((oa[0][0],oa[0][1],w,'fix'))
            log.append(('fix',oa[0][0],' '.join(w for a,p,w in oa),' '.join(db)))
        else:
            for a,p,w in oa: res.append((a,p,w,'ocr'))
            if oa or db:
                art=oa[0][0] if oa else (res[-1][0] if res else '1')
                log.append(('ocronly' if not db else ('draftonly' if not oa else 'conflict'),art,' '.join(w for a,p,w in oa),' '.join(db),O[i1][2] if False else ''))
json.dump({'res':res,'log':log},open('align.json','w',encoding='utf8'),ensure_ascii=False)
c=collections.Counter(l[0] for l in log); print(c)
