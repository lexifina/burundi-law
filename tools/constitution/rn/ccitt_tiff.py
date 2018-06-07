"""Wrap the CCITT G4 page images of a PDF into TIFF files (stdlib + pypdf), for OCR.
    python -X utf8 ccitt_tiff.py IN.pdf OUTPREFIX"""
import struct, sys
import pypdf

def tiff(data, w, h, k, black1):
    # Little-endian TIFF, one strip, CCITT G4 (compression 4) or G3 (3)
    comp = 4 if k < 0 else 3
    entries = [(256, 4, 1, w), (257, 4, 1, h), (258, 3, 1, 1), (259, 3, 1, comp),
               (262, 3, 1, 1 if black1 else 0), (273, 4, 1, 0), (277, 3, 1, 1), (278, 4, 1, h),
               (279, 4, 1, len(data)), (282, 5, 1, 0), (283, 5, 1, 0), (296, 3, 1, 2)]
    n = len(entries)
    ifd_off = 8
    data_off = ifd_off + 2 + n * 12 + 4 + 16
    res_off = ifd_off + 2 + n * 12 + 4
    out = bytearray(b'II*\x00' + struct.pack('<I', ifd_off) + struct.pack('<H', n))
    for tag, typ, cnt, val in entries:
        if tag == 273: val = data_off
        if tag in (282, 283): val = res_off if tag == 282 else res_off + 8
        if typ == 3: out += struct.pack('<HHIHH', tag, typ, cnt, val, 0)
        else: out += struct.pack('<HHII', tag, typ, cnt, val)
    out += struct.pack('<I', 0) + struct.pack('<IIII', 300, 1, 300, 1) + data
    return bytes(out)

r = pypdf.PdfReader(sys.argv[1])
for i, p in enumerate(r.pages):
    xo = p['/Resources']['/XObject']
    for k in xo:
        o = xo[k].get_object()
        if o.get('/Filter') != '/CCITTFaxDecode': continue
        dp = o.get('/DecodeParms') or {}
        black1 = bool(dp.get('/BlackIs1', False))
        dec = o.get('/Decode')
        if dec and list(dec)[0] == 1: black1 = not black1
        open(f'{sys.argv[2]}-{i+1:03d}.tif', 'wb').write(tiff(o._data, o['/Width'], o['/Height'], dp.get('/K', 0), black1))
        print('page', i + 1, o['/Width'], o['/Height'])
