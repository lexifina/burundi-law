import json,re,os,sys
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=json.load(open('rn_final.json',encoding='utf8')); pre=json.load(open('rn_pre.json',encoding='utf8'))
def fixp(t):
    t=re.sub(r'\bruh onyanganda\b','ruhonyanganda',t)
    t=re.sub(r'\b(rise|ve)\b ','',t) if False else t
    return re.sub(r'\s+',' ',t).strip()
def w(name,lines): open(os.path.join(out,name),'w',encoding='utf8',newline='\n').write('\n\n'.join(lines)+'\n')
pre=[fixp(p).replace('“ ','') for p in pre]
pre.append('TWEMEJE KU MUGARAGARO IRI BWIRIZWA SHINGIRO ARI NA RYO BWIRIZWA RIKURU RYA REPUBURIKA Y’UBURUNDI.')
w('preambule.md',['# Itegeko Nshingiro rya Repuburika y’Uburundi ryo ku wa 7 Ruheshi 2018','Ryemejwe mu matora yo ku wa 17 Rusama 2018, ritangajwe ku wa 7 Ruheshi 2018']+pre)
for k in range(1,293):
    ps=[fixp(p) for p in f[str(k)]]
    if k==292: ps=ps[:1]
    if k==280: ps=[re.sub(r'^onyanganda (Amasezerano.*?)\bruh\b',r'\1ruhonyanganda',p) for p in ps]
    if k==164: ps=[re.sub(r'\brise\b ?','',p) for p in ps]
    if k==112: ps=[re.sub(r'\bve\b ?','',p) for p in ps]
    ps=[p for p in ps if p]
    w('article-%03d.md'%k,['# Ingingo ya %d'%k]+ps)
print('ok')
