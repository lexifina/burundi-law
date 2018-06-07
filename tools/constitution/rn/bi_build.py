"""Kirundi (rn) text of the Constitution of Burundi (promulgated 7 June 2018): OCR of the right-hand column of the
promulgated bilingual scan, corrected word by word against the text layer of the bilingual referendum draft.
usage: bi_build.py tifdir draft.txt outdir"""
import csv,json,re,sys,os,difflib
tif,draftf,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True)
SPLIT=1225
# ---- OCR right column lines
lines=[]  # (page,y,x,text)
for i in range(1,60):
    g={}
    for r in csv.DictReader(open(os.path.join(tif,'p-%03d.tsv'%i),encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['level']=='5' and r['text'].strip() and int(r['left'])>=SPLIT:
            g.setdefault((int(r['block_num']),int(r['par_num']),int(r['line_num'])),[]).append((int(r['top'])+int(r['height'])//2,int(r['left']),r['text'].strip()))
    cl=[]
    for k,l in g.items():
        l.sort(key=lambda w:w[1]); y=sorted(w[0] for w in l)[len(l)//2]; cl.append((y,l))
    cl.sort(key=lambda c:c[0])
    for y,l in cl:
        if y>3240 and len(l[0][2])<=6 and len(l)<=2: continue
        lines.append((i,y,l[0][1],' '.join(w[2] for w in l)))
HDR=re.compile(r'^\W*[Il1]ngin\w*\s*ya\s*(\d+)\W*$')
paras=[]  # (article or 'pre', text)
cur='pre'; prev=None; buf=[]
def flush():
    global buf
    if buf: paras.append((cur,' '.join(buf))); buf=[]
for pg,y,x,t in lines:
    if pg==1: continue
    letters=[c for c in t if c.isalpha()]
    up=sum(1 for c in letters if c.isupper())
    if cur!='pre' and cur!=292 and letters and len(letters)>=5 and up/len(letters)>0.8 and not HDR.match(t): continue
    if not re.search(r'[^\W_]{2}',t) and not HDR.match(t): continue
    if re.fullmatch(r'\W*\d{1,3}\W*',t): continue
    m=HDR.match(t)
    if m: flush(); cur=int(m.group(1)); prev=(pg,y); continue
    if cur==2 and t.startswith('Uburundi bugizwe') : flush(); cur=3; prev=None
    gap=(y-prev[1]) if prev and prev[0]==pg else None
    if (gap is not None and gap>78) or re.match(r'^(\d{1,2}\s?[°.)]|[a-z]\)|[-–—•]\s)',t): flush()
    buf.append(t); prev=(pg,y)
flush()
# join paragraphs split by a page break
merged=[]
for a,t in paras:
    if merged and merged[-1][0]==a and not merged[-1][1].rstrip().endswith(('.',';',':','»')) and t[:1].islower(): merged[-1]=(a,merged[-1][1]+' '+t)
    else: merged.append((a,t))
arts={}
for a,t in merged: arts.setdefault(a,[]).append(t)
json.dump({str(k):v for k,v in arts.items()},open(os.path.join(out,'..','ocr_paras.json'),'w',encoding='utf8'),ensure_ascii=False)
print('articles',len([k for k in arts if k!='pre']),'missing',[n for n in range(1,293) if n not in arts])
