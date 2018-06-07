"""Second stage: global alignment of OCR (pass 1) against the referendum-draft text layer, with pass-2 OCR used to verify any
words that only the draft has."""
import json,re,difflib,csv,collections,os
exec(open('bi_align.py',encoding='utf8').read().split("sm=difflib")[0])
# pass-2 right-column word stream
P2=[]
for i in range(1,60):
    ws=[]
    for r in csv.DictReader(open('tif2/p-%03d.tsv'%i,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['level']=='5' and r['text'].strip() and int(r['left'])>=1225: ws.append((int(r['top'])+int(r['height'])//2,int(r['left']),r['text'].strip()))
    ws.sort(); cl=[]
    for w in ws:
        if cl and abs(cl[-1][0]-w[0])<=22: cl[-1][1].append(w)
        else: cl.append([w[0],[w]])
    for y,l in cl:
        l.sort(key=lambda w:w[1]); P2+=[nz(w[2]) for w in l]
P2s=P2
def verified(chunk):
    toks=[nz(w) for w in chunk if nz(w)]
    if not toks: return False
    # contiguous (fuzzy) match in P2
    n=len(toks); 
    for s in range(len(P2s)-n+1):
        if P2s[s]!=toks[0] and difflib.SequenceMatcher(None,P2s[s],toks[0]).ratio()<0.8: continue
        ok=0
        for a,b in zip(P2s[s:s+n],toks):
            if a==b or difflib.SequenceMatcher(None,a,b).ratio()>=0.8: ok+=1
        if ok>=n-max(0,n//8): return True
    return False
A=[nz(w[2]) for w in O]; B=[nz(w) for w in D]
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
res=[]; log=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    oa=O[i1:i2]; db=D[j1:j2]
    if tag=='equal':
        for i,j in zip(range(i1,i2),range(j1,j2)): res.append((O[i][0],O[i][1],D[j],'eq'))
        continue
    ca=''.join(A[i1:i2]); cb=''.join(B[j1:j2])
    sim=difflib.SequenceMatcher(None,ca,cb).ratio() if ca and cb else 0
    if oa and db and sim>=0.8 and len(set((a,p) for a,p,w in oa))==1:
        for w in db: res.append((oa[0][0],oa[0][1],w,'fix'))
        log.append(('fix',oa[0][0],' '.join(w for a,p,w in oa),' '.join(db)))
        continue
    for a,p,w in oa: res.append((a,p,w,'ocr'))
    if db and not oa:
        txt=' '.join(db)
        upper=sum(1 for c in txt if c.isupper())>0.6*max(1,sum(1 for c in txt if c.isalpha()))
        if upper or re.match(r'^\d+\.',txt) or 'Dans les' in txt: log.append(('skip-heading',res[-1][0] if res else '1',txt,'')); continue
        if verified(db) and res:
            for w in db: res.append((res[-1][0],res[-1][1],w,'ins'))
            log.append(('ins',res[-1][0],'',txt))
        else: log.append(('UNVERIFIED-draftonly',res[-1][0] if res else '1','',txt))
    elif db and oa:
        log.append(('conflict',oa[0][0],' '.join(w for a,p,w in oa),' '.join(db)))
json.dump({'res':res,'log':log},open('align2.json','w',encoding='utf8'),ensure_ascii=False)
print(collections.Counter(l[0] for l in log))
for l in log:
    if l[0] in('UNVERIFIED-draftonly',): print(l[1],'|',l[3][:100])
