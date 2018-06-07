import json,re,os,collections
a=json.load(open('align2.json',encoding='utf8')); res=a['res']
o=json.load(open('ocr_paras.json',encoding='utf8'))
nz=lambda w: re.sub(r"[\W_]","",w.lower())
ocrtok={k:set(nz(w) for p in v for w in p.split()) for k,v in o.items()}
MAP={'1zo':'izo','irl':'iri',"n’1yo":"n’iyo",'1gizwe':'igizwe','rirn':'riri','tyo':'iyo','Tyo':'Iyo','lyo':'Iyo','afi':'ari','ivo':'iyo','kinngo':'kiringo','1bisabwe':'ibisabwe','Kkurindira':'kurindira',"w’lgihugu":"w’Igihugu",'gushirwamungiro':'gushirwa mu ngiro','nn':"n’",'urw':"urw’",'oh':'','db':'','hb':'','ok':''}
drop=0; arts=collections.OrderedDict(); manual=[]
for art,pi,w,t in res:
    if t=='ins':
        chunk_ok=nz(w) not in ocrtok[art] and nz(w)!='ingino' and not re.fullmatch(r'[\d\W]+',w) and len(nz(w))>2
        if not chunk_ok: continue
        manual.append((art,w))
    if not re.search(r'[^\W_]',w): drop+=1; continue
    w=MAP.get(w,w)
    if not w: continue
    arts.setdefault(art,collections.OrderedDict()).setdefault(pi,[]).append(w)
print('dropped junk',drop,'inserted',manual)
out={k:[' '.join(v[p]) for p in sorted(v)] for k,v in arts.items()}
json.dump(out,open('rn_final.json','w',encoding='utf8'),ensure_ascii=False)
print(len(out))
