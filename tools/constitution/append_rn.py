"""Rebuild constitution/rn/ (the Kirundi text of the Constitution of 7 June 2018).

    python -X utf8 tools/constitution/append_rn.py [--work DIR] [--out constitution/rn] [--tesseract PATH]

Sources (sha256 checked): the promulgated bilingual scan (59 pages, French left, Kirundi right) published by the
Presidency, and the bilingual referendum draft published by the electoral commission, which has a text layer.
Needs `pypdf`, `pdftotext` and Tesseract (models eng and fra; no Kirundi model exists, Latin script is read with eng+fra;
set TESSDATA_PREFIX if needed). Steps, all in tools/constitution/rn/:
  1. ccitt_tiff.py       wrap the CCITT page images of the scan as TIFF files
  2. tesseract           pass 1 (psm 4) and pass 2 (psm 6), word boxes as TSV; only words right of x=1225 (Kirundi column) are used
  3. bi_build.py         lines of the Kirundi column grouped as Tesseract lines, headings and page numbers dropped, articles split
  4. bi_align2.py        word-level alignment of the OCR text against the Kirundi paragraphs of the draft; OCR misreadings
                         are replaced by the draft's word where the two are similar, words only the draft has are added only
                         if the second OCR pass also reads them
  5. bi_final.py, bi_pre.py, bi_write.py   fixed list of single-character OCR confusions, preamble, one file per article
Passing --work with a directory that already holds tif/ and tif2/ (the TSV files) and draft.txt skips steps 1, 2 and the downloads.
"""
import argparse, hashlib, os, shutil, subprocess, sys, tempfile, urllib.request
SRC = {'pres.pdf': ('https://www.presidence.gov.bi/wp-content/uploads/2018/07/constitution-promulguee-le-7-juin-2018.pdf',
                    'd47a7b4e0c18f3e67f814ede8688cd5a2d6fc11ab57fe2e2c34afa4e673e06f8'),
       'draft.pdf': ('https://www.arib.info/ceni_burundi_projet_de_constitution_de_2018.pdf',
                     '47efcf8c116c88f8bbe98f90c772b5830b8fe09c1aec828a7db31d4eac4e7eac')}
ap = argparse.ArgumentParser(); ap.add_argument('--work'); ap.add_argument('--out', default='constitution/rn'); ap.add_argument('--tesseract', default='tesseract'); a = ap.parse_args()
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rn')
work = a.work or tempfile.mkdtemp(); os.makedirs(work, exist_ok=True)
for f in os.listdir(here):
    if f.endswith('.py'): shutil.copy(os.path.join(here, f), os.path.join(work, f))
def py(*args): r = subprocess.run([sys.executable, '-I', '-X', 'utf8', *args], cwd=work, capture_output=True, text=True, encoding='utf-8'); print(r.stdout.strip()[-400:]); r.check_returncode()
if not os.path.isdir(os.path.join(work, 'tif2')):
    for name, (url, sha) in SRC.items():
        p = os.path.join(work, name)
        if not os.path.exists(p): open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=180).read())
        assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == sha, name + ' changed'
    subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(work, 'draft.pdf'), os.path.join(work, 'draft.txt')], check=True)
    os.makedirs(os.path.join(work, 'tif'), exist_ok=True); os.makedirs(os.path.join(work, 'tif2'), exist_ok=True)
    py('ccitt_tiff.py', 'pres.pdf', 'tif/p')
    for i in range(1, 60):
        for d, psm in (('tif', '4'), ('tif2', '6')):
            subprocess.run([a.tesseract, 'tif/p-%03d.tif' % i, '%s/p-%03d' % (d, i), '-l', 'eng+fra', '--psm', psm, '-c', 'tessedit_create_tsv=1', '-c', 'tessedit_create_txt=0'],
                           cwd=work, env=dict(os.environ, OMP_THREAD_LIMIT='1'), capture_output=True)
py('bi_build.py', 'tif', 'draft.txt', 'out_rn'); py('bi_align2.py'); py('bi_final.py'); py('bi_pre.py'); py('bi_write.py', 'rn_out')
os.makedirs(a.out, exist_ok=True)
for f in os.listdir(os.path.join(work, 'rn_out')): shutil.copy(os.path.join(work, 'rn_out', f), os.path.join(a.out, f))
