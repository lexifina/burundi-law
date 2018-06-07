"""Corrections to constitution/rn/ after checking every article against the page images of the promulgated scan.

    python -X utf8 tools/constitution/append_rn_corrections.py [constitution/rn]

Run once, after append_rn.py (it fails if a text it expects is not there). The articles were read against renderings of
the Kirundi column of the scan; the draft-based alignment of append_rn.py had put the draft's spellings in places (for
example Republika for the scan's Repuburika, abarundi for Abarundi, abanyagihugu for abenegihugu), dropped list punctuation
and bullets, and left OCR strays (lntwaro, an `NE`, `my`, a page number 47 in Article 234). The edits are listed below.
"""
import re, os, io, sys
D = sys.argv[1] if len(sys.argv) > 1 else 'constitution/rn'
log = []
def path(n): return os.path.join(D, 'article-%03d.md' % n)
def rd(n): return io.open(path(n), encoding='utf-8').read()
def wr(n, s): io.open(path(n), 'w', encoding='utf-8', newline='').write(s)
def rep(n, old, new, count=1):
    s = rd(n)
    assert s.count(old) == count, (n, old, s.count(old))
    wr(n, s.replace(old, new)); log.append(n)

# word-level corrections
rep(8, 'ni abarundi bose', 'ni Abarundi bose')
rep(10, 'bw’ ibendera', 'bw’ibendera')
rep(96, 'UMUKURU w’Igihugu', 'Umukuru w’Igihugu')
rep(147, 'lntwaro', 'Intwaro')
rep(231, 'lbwirizwa', 'Ibwirizwa')
rep(161, 'Amabanga y umushingamateka', 'Amabanga y’umushingamateka')
rep(161, 'ikoranye canke iyo', 'ikoranye , canke iyo')
rep(169, 'INAMA NSHINGAMATEKA igizwe', 'Inama Nshingamateka igizwe')
rep(169, '60 b’Abahutu na 40 b’Abatutsi', '60 % b’Abahutu na 40 % b’Abatutsi')
rep(169, 'abakenyezi 30 batowe', 'abakenyezi 30 % batowe')
rep(208, "n'Umukuru", 'n’Umukuru')
rep(214, 'y’ Ubucamanza', 'y’Ubucamanza')
rep(233, 'bashashe mu gihe', 'bashashe ; mu gihe')
rep(243, 'ajejwe. my\n', 'ajejwe.\n')
rep(261, 'w’abanyagihugu', 'w’abenegihugu')
rep(16, 'bayiserukirwamwo na yo ikabaserukira bose abarundi bose baranganya uburenganzira bwo kuja muri Reta abenegihugu',
        'bayiserukirwamwo na yo ikabaserukira bose ; Abarundi bose baranganya uburenganzira bwo kuja muri Reta ; abenegihugu')

# list punctuation and layout as in the scan
s = rd(98)
s = s.replace('rigenga amatora\n\n2. Kuba', 'rigenga amatora ;\n\n2. Kuba')
s = s.replace('igihe c’amatora 4. Kuba aba mu Burundi igihe yiyandikisha ngo yitoze\n\n5.', 'igihe c’amatora ;\n\n4. Kuba aba mu Burundi igihe yiyandikisha ngo yitoze ;\n\n5.')
assert s.count(' ;\n\n') == 3, s
wr(98, s); log.append(98)

rep(168, 'kugira ngo 1. Bumvirize ijambo bashikirizwa n’Umukuru w’Igihugu 2. Bagirize',
        'kugira ngo :\n\n1. Bumvirize ijambo bashikirizwa n’Umukuru w’Igihugu ;\n\n2. Bagirize')
rep(168, 'iishirwa', 'ishirwa')
rep(168, 'Umuhuza; w’abenegihugu', 'Umuhuza w’abenegihugu')

rep(218, 'bikurikira:\n\n1. gutegura ibizorangurwa mu rwego rw’ubutungane\n\n2. gukurikirana ingene ivyerekeye uguca imanza n’agateka ka zina muntu vyifashe mu gihugu\n\n3.',
         'bikurikira:\n\n1. gutegura ibizorangurwa mu rwego rw’ubutungane ;\n\n2. gukurikirana ingene ivyerekeye uguca imanza n’agateka ka zina muntu vyifashe mu gihugu ;\n\n3.')

rep(222, 'bakurikira:\n\nabacamanza bane bo muri Sentare nkurunkuru\n\nabacamanza babiri bo muri Sentare z’intango\n\nabantu bane',
         'bakurikira:\n\n- abacamanza bane bo muri Sentare nkurunkuru ;\n- abacamanza babiri bo muri Sentare z’intango ;\n- abantu bane')

rep(272, 'uku gukurikira\n\n1.', 'uku gukurikira :\n\n1.')
rep(272, 'ku giti cabo\n\n2.', 'ku giti cabo ;\n\n2.')

rep(275, 'zikurikira\n\nInama Nkuru y’Ubumwe n’Ukunywanisha abarundi\n\nUmugwi w’igihugu wo gukinga no kurandurana n’imizi ihonyabwoko, ivyaha bikorwa mu ngwano n’ivyaha vy’agahomera bunwa\n\nInama nkuru ishinzwe umutekano mu gihugu\n\nInama nkuru y’ubutunzi n’imibano\n\nInama nkuru',
         'zikurikira :\n\n- Inama Nkuru y’Ubumwe n’Ukunywanisha Abarundi ;\n- Umugwi w’igihugu wo gukinga no kurandurana n’imizi ihonyabwoko, ivyaha bikorwa mu ngwano n’ivyaha vy’agahomera bunwa ;\n- Inama nkuru ishinzwe umutekano mu gihugu ;\n- Inama nkuru y’ubutunzi n’imibano ;\n- Inama nkuru')

# article 234
s = rd(234)
head, rest = s.split('ifise ububasha bukurikira\n\n', 1)
items, tail = rest.split('Kwemeza ko intebe', 1)
items = [x for x in items.split('\n\n') if x.strip()]
assert len(items) == 6, items
items = [x.rstrip(';') for x in items]
bul = ['- ' + x + (' ;' if i < 4 else ';') for i, x in enumerate(items)]
bul.append('- Kwemeza ko intebe z’abashingamateka n’abakenguzamateka zigaragara.')
tail = tail.split('zigaragara.\n\n', 1)[1]
wr(234, head + 'ifise ububasha bukurikira :\n\n' + '\n'.join(bul) + '\n\n' + tail); log.append(234)

# article 192
body = '''Inama Nkenguzamateka ifise ububasha bukurikira :

1. Kwemeza ibihinduwe mw’Ibwirizwa Shingiro no mu yandi mabwirizwa yunganira Ibwirizwa Shingiro harimwo n’amabwirizwa agenga amatora ,

2. Gushikirizwa icegeranyo c’Umuhuza w’abenegihugu na Reta kuri ico cose cerekeye intwaro y’igihugu ;

3. Kwemeza amabwirizwa yerekeye imbibe, ivyo intara zijejwe n’ububasha bwazo ;

4. Gutohoza ibikorwa mu ntwaro y’igihugu, kandi bikenewe, bagashikiriza ibikwiye gukorwa kugira ngo ntihagire intara n’imwe canke umugwi n’umwe ukumirwa mu vyo Reta irangurira abanyagihugu ;

5. Kugenzura ko ibitegekanijwe n’Ibwirizwa Shingiro vyerekeye ingene amoko n’ibitsina biserukiwe bikwiye mu nzego zose za Reta na cane cane mu kazi ka Reta, mu basirikare no mu bajejwe umutekano ;

6. Kugira inama Umukuru w’Igihugu n’Umukuru w’Inama Nshingamateka ku bibazo vyose, cane cane ivyerekeye gushinga amabwirizwa ;

7. Gushikiriza ivyohinduka mu mabwirizwa yemejwe n’Inama Nshingamateka ;

8. Gutegura n’ugushikiriza integuro z’amabwirizwa kugira ngo zihwezwe n’Inama Nshingamateka ;

9. Kwemeza abagenwa mu mabanga akurikira yonyene :

- abarongora inzego zo kwivuna abansi n’iz’umutekano;
- ba Buramatari b’intara ;
- abaserukira igihugu mu bindi bihugu ;
- Umuhuza w’abenegihugu na Reta;
- abagize Inama nkuru y’abacamanza ;
- Umukuru wa Sentare ntahinyuzwa n’abacamanza ba Sentare ntahinyuzwa ;
- Umukuru wa Sentare yubahiriza Ibwirizwa Shingiro n’abacamanza ba Sentare yubahiriza Ibwirizwa Shingiro,
- Umushikirizamanza kizigenza wa Repuburika n’abashikirizamanza bakukira Sentare ntahinyuzwa ;
- Umukuru wa Senatre igwanya ibiturire n’abacamanza b’iyo sentare;
- Umushikirizamanza mukuru akukira Sentare irwanya ibiturire n’abashikirizamanza bayikukira ;
- Umukuru wa Sentare nkuru Isubiramwo Imanza n’Umukuru wa Sentare ica imanza za Reta ;
- Umushikirizamanza mukuru akukira Sentare nkuru isubiramwo Imanza ;
- abarongoye Sentare nkuru z’igihugu, Sentare y’ubudandaji na Sentare y’akazi n’abarongoye izindi Sentare ziri ku rugero nk’urwo canke rwisumbuye n’abacamanza n’ashikirizamanza bivanye n’urugero izo sentare ziriko ;
- abashikirizamanza bakukira Sentare nkuru z’igihugu;
- abagize Umugwi w’Igihugu wigenga utunganya amatora.
'''
wr(192, '# Ingingo ya 192\n\n' + body); log.append(192)

# article 164
body = '''Ibitegerezwa kuringanizwa n’amabwirizwa ni ibi :

1° Ivyubahiriza umwenegihugu n’ivyo asabwa ngenderwako :

- kwubahiriza ukwishira n’ukwizana kwa zina muntu ;
- gukingira ukwishira n’ukwizana kw’abenegihugu;
- ibitegetswe umwenegihugu wese ku neza yo kurwanira igihugu n’ukubungabunga umutekano, gukingira abenegihugu n’amatungo yabo ;
- ivyerekeye ugukingira imigenzo myiza n’imico kama.

2° Ivyerekeye abantu n’ibintu :

- ibiraba ubwenegihugu, akamere k’abantu n’ubushobozi bemerewe n’amategeko ;
- ivyerekeye amatungo y’ababiranye ingene aganzwa, ugutorana n’ukugabira uwundi amatungo;
- ivyerekeye itunga bwite ry’umuntu, ayandi matungo aboneka, ivyo umuntu asabwa mu masezerano y’amatungo n’ubudandaji.

3° Itunganywa rya poritike, intwaro, ubutegetsi n’ubutungane n’imigenderanire n’ibindi bihugu:

- ingene akazi ka Reta gatunganijwe muri rusangi ;
- ivyerekeye imigenderanire n’amakungu;
- ingene intwaro yo hagati mu gihugu iringanijwe, ugushinga n’uguhindura iringanizwa ry’intara n’ugushinga uturere two kwitozamwo;
- ivyerekeye amatora ;
- ivyerekeye ibidari vy’iteka n’ibindi bimenyetso biranga abatewe iteka n’igihugu;
- ivyerekeye iringanizwa ry’urwego rwo kwivuna abansi ;
- ivyerekeye iringanizwa ry’urwego rujejwe umutekano mu gihugu;
- ivyerekeye abakozi bo mu rwego rwokwivuna abansi n’abo mu rwego rujejwe umutekano ;
- ivyerekeye abakozi bo mu rwego rujejwe igendereza;
- ivyerekeye abakozi bo mu Nama Nshingamateka n’abo mu Nama Nkenguzamateka ;
- ingingo nkurunkuru zerekeye abakozi ba Reta ;
- ivyerekeye abakozi ba Reta ;
- ibikurikizwa mu gihe igihugu kigeramiwe, gisa n’ikiri mu ndwano ;
- ishingwa n’ifutwa ry’ amashirahamwe ya Reta n’ubuzi bwa Reta vyigenga;
- itunganywa ry’amasentare n’ingene arutarutana, amategeko atomora ingene abantu baburana n’ingene imanza zicibwa, ugushinga amasentare mashasha, ivyerekeye abacamanza n’abashikirizamanza, hamwe n’inzego zindi zifasha ubutungane ;
- ugushinga urutonde rw’ivyaha hamwe n’ibihano bijanye;
- ugutunganya ivyerekeye abashingwamanza n’abahagarikizi b’amasezerano ;
- uburyo bwo gutatura amatati biciye mu mwumvikano;
- iringanizwa ry’amabohero ;
- ikigongwe gihabwa abagirizwa n’abakoze ivyaha gitangwa n’Inama Nshingamateka.

4° Ugukingira ibidukikije n’ukubungabunga itunga kamere ry’igihugu;

5° Ivyerekeye amahera n’ayandi matungo :

- ivyerekeye gukora amafaranga ;
- ivyerekeye ugutegekanya amafaranga Reta ikoresha ;
- gushinga ibintu bitangirwa ikori n’urugero rw’amakori n’amatagisi ;
- igenzurwa n’isuzumwa ry’ ikigega ca Reta ;
- gushinga ingene amatongo ya Reta atunganywa n’ingene atangwa.

6° Kugarurira igihugu amashirahamwe yigenga canke kuyasubiza abikorera ivyabo n’ukugurisha ku bikorera ivyabo amashirahamwe asanzwe ari aya Reta ;

7° Ivyerekeye inyigisho n’ubushakashatsi ;

8° Ivyerekeye iterambere rirama ;

9° Ivyerekeye akazi, ugutegekaniriza kazoza abakozi n’uburenganzira bwo gushinga amashirahamwe y’abakozi aharanira inyungu zabo hamwe n’ingene abakozi bashobora guhagarika akazi bakagira yegereyegere.
'''
wr(164, '# Ingingo ya 164\n\n' + body); log.append(164)

# global word-level corrections
tot = {'Republika': 0, 'abarundi': 0}
for f in sorted(os.listdir(D)):
    if not f.endswith('.md') or f == 'README.md': continue
    p = os.path.join(D, f)
    s = io.open(p, encoding='utf-8').read()
    t = re.sub(r'(?<![A-Za-z])Republika', 'Repuburika', s)
    tot['Republika'] += len(re.findall(r'(?<![A-Za-z])Republika', s))
    n = len(re.findall(r'(?<![A-Za-z])abarundi(?![a-z])', t))
    tot['abarundi'] += n
    t = re.sub(r'(?<![A-Za-z])abarundi(?![a-z])', 'Abarundi', t)
    if t != s: io.open(p, 'w', encoding='utf-8', newline='').write(t)

# found by comparing every page with an independent reading of the scan: missing percent signs, a garbled word,
# list punctuation and layout
rep(128, 'ibice 30 vy’abakenyezi', 'ibice 30 % vy’abakenyezi')
rep(148, 'bitarenga 60 ubwoko', 'bitarenga 60 %, ubwoko')
s148 = rd(148)
assert s148.endswith('bugaserukirwa ku bice bitarenga\n')
wr(148, s148[:-1] + ' 40 %.\n'); log.append(148)
rep(174, 'ibice 2 vy’abatoye', 'ibice 2 % vy’abatoye')
rep(284, 'Snhikiranganji', 'Nshikiranganji')
rep(185, 'ni aba\n\n1° ', 'ni aba :\n\n1° ')
rep(185, 'agize iyo ntara\n\n2° ', 'agize iyo ntara ;\n\n2° ')
rep(185, 'bw’abatwa\n\nMu bagize', 'bw’abatwa ;\n\nMu bagize')
rep(250, 'nta n’umwe arekuriwe\n\n1. ', 'nta n’umwe arekuriwe :\n\n1. ')
rep(250, 'wemewe n’amategeko\n\n2. ', 'wemewe n’amategeko ;\n\n2. ')
rep(250, 'mu vya poritike\n\n3. ', 'mu vya poritike ;\n\n3. ')
rep(250, 'y’igihugu\n\n5. ', 'y’igihugu ;\n\n5. ')
rep(255, 'hagakoreshwa ibirwanisho\n\n1. Mu kwivuna abansi\n\n2. Mu kugarukana umutekano mu gihugu\n\n3.',
         'hagakoreshwa ibirwanisho :\n\n1. Mu kwivuna abansi ;\n\n2. Mu kugarukana umutekano mu gihugu ;\n\n3.')
rep(256, 'ibi bikurikira\n\n1. icatumye canke ivyatumye hakoreshwa urwego rujejwe kurwanira igihugu\n\n2. aho hose urwo rwego ruriko rurakorera\n\n3.',
         'ibi bikurikira :\n\n1. icatumye canke ivyatumye hakoreshwa urwego rujejwe kurwanira igihugu ;\n\n2. aho hose urwo rwego ruriko rurakorera ;\n\n3.')
s92 = rd(92)
assert s92.count('amatati') == 1 and s92.rstrip().endswith('gutatura amatati')
head92 = s92.split('Uwo mugwi ujejwe amabanga akurikira')[0]
wr(92, head92 + """Uwo mugwi ujejwe amabanga akurikira :

a. Kuringaniza amatora ku rwego rw’igihugu, urw’amakomine n’urwo ku mitumba canke urw’amakaritiye ;

b. Gucungera ko abenegihugu batora mu mwidegemvyo, hakurikijwe amategeko kandi ku mugaragaro ;

c. Gutangaza ivy’imfatakibanza ivyavuye mu matora mu kiringo gitegekanijwe n’ibwirizwa ;

d. Gutangaza ibitegekanijwe, inyifato n’ido n’ido ry’ingene ibintu bitegerezwa kugenda harimwo ibibanza vy’ugutoreramwo n’amasaha amatora atangurirako ;

e. Kwakira ibirego vy’abitwara ku vyerekeye iyubahirizwa ry’amabwirizwa agenga amatora n’ukubaha inyishu ;

f. Ingingo zishinzwe n’uwo mugwi ntizigira iyungururizo ;

g. Gucungera hakurikijwe amategeko avyerekeye ko kwiyamamaza bidakorwa ku buryo bwo kwosha abantu badasangiye ubwoko ngo batane mu mitwe canke mu bundi buryo bwose buteye kubiri n’iri Bwirizwa Shingiro;

h. Kwubahiriza ingingo z’iri Bwirizwa shingiro zerekeye ubudasa bw’amoko hamwe n’ibitsina no gutatura amatati azerekeye.
"""); log.append(92)

# preamble
p = os.path.join(D, 'preambule.md')
s = io.open(p, encoding='utf-8').read()
a = ' TWEMEJE KU MUGARAGARO IRI BWIRIZWA SHINGIRO ARI NA RYO BWIRIZWA RIKURU RYA REPUBLIKA Y’UBURUNDI.\n'
assert s.count(a) == 1
s = s.replace(a, '\n')
b = '(EAC) ; Twongeye kwemeza'
assert s.count(b) == 1
s = s.replace(b, '(EAC) ;\n\nTwongeye kwemeza')
s = s.replace('# Itegeko Nshingiro rya', '# Ibwirizwa Shingiro rya')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print(tot, len(set(log)), 'articles edited by hand-listed rules')
