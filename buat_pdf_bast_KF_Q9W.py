from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, Image as RLImage, HRFlowable,
                                 PageBreak, KeepTogether)
from reportlab.platypus.flowables import Flowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

LOGO = '/sessions/gifted-nice-goldberg/mnt/Dinkes/logo_clean.png'
OUT  = '/sessions/gifted-nice-goldberg/mnt/Dinkes/OBAT/epurchasing/KF/EP-01KP2A6SKSY49JB4R2328WSQ9W/BAST_OBAT_KF_Q9W.pdf'

W, H = A4
ML = 30*mm; MR = 10*mm; MT = MB = 7.5*mm
TW = W - ML - MR

def S(name='n', size=10, bold=False, align=TA_LEFT, leading=None, spaceAfter=0, spaceBefore=0):
    return ParagraphStyle(name, fontSize=size,
        fontName='Helvetica-Bold' if bold else 'Helvetica',
        alignment=align, leading=leading or size*1.35,
        spaceAfter=spaceAfter, spaceBefore=spaceBefore)

sN   = S('n',10); sNB  = S('nb',10,True); sNJ  = S('nj',10,align=TA_JUSTIFY)
sCtr = S('c',10,align=TA_CENTER); sCtrB = S('cb',10,True,TA_CENTER)
sCtrBL= S('cbl',12,True,TA_CENTER); sSm  = S('sm',9); sSmB = S('smb',9,True)
sSmC = S('smc',9,align=TA_CENTER); sSmBC= S('smbc',9,True,TA_CENTER)
sR   = S('r',10,align=TA_RIGHT); sRB   = S('rb',10,True,TA_RIGHT)

def P(txt, style=None): return Paragraph(str(txt), style or sN)
def SP(h):              return Spacer(1, h*mm)

class FillToBottom(Flowable):
    """Spacer fleksibel: mengisi sisa halaman, menyisakan `reserve` pt di bawah."""
    def __init__(self, reserve=38*mm):
        Flowable.__init__(self)
        self.reserve = reserve
    def wrap(self, availWidth, availHeight):
        self.height = max(0, availHeight - self.reserve)
        return (0, self.height)
    def draw(self):
        pass

def NP(no, txt, style=None):
    """Numbered paragraph dengan hanging indent — teks wrap sejajar."""
    st = style or sNJ
    t = Table([[P(no, S('nn',10)), P(txt, st)]],
              colWidths=[8*mm, TW - 8*mm])
    t.setStyle(TableStyle([
        ('VALIGN',       (0,0),(-1,-1),'TOP'),
        ('TOPPADDING',   (0,0),(-1,-1),1),
        ('BOTTOMPADDING',(0,0),(-1,-1),1),
        ('LEFTPADDING',  (0,0),(-1,-1),0),
        ('RIGHTPADDING', (0,0),(-1,-1),2),
    ]))
    return t

d = {
    'pekerjaan'    : 'OBAT-OBATAN DINAS KESEHATAN',
    'nomor_sp'     : '01/Dinkes/EP-01KP2A6SKSY49JB4R2328WSQ9W/2026',
    'tgl_sp'       : '14 APRIL 2026',
    'tgl_sp_p'     : '14 April 2026',
    'tgl_selesai'  : '11 AGUSTUS 2026',
    'tgl_selesai_p': '11 Agustus 2026',
    'nilai'        : 'Rp 33.599.700',
    'terbilang'    : 'TIGA PULUH TIGA JUTA LIMA RATUS SEMBILAN PULUH SEMBILAN RIBU TUJUH RATUS RUPIAH',
    'volume'       : '1 PAKET',
    'lokasi'       : 'GUDANG FARMASI KESEHATAN KABUPATEN SUMBA BARAT',
    'penyedia'     : 'PT. KIMIA FARMA T&D KUPANG',
    'penyedia_adr' : 'Jl. Herewila No. 38, Kel. Naikoten II, Kecamatan Kota Raja, Kota Kupang - NTT',
    'dir_nama'     : 'RUDI GUSTHIAN, S.SOS',
    'dir_nama_p'   : 'Rudi Gusthian, S.Sos',
    'dir_jabatan'  : 'Kepala Cabang PT. Kimia Farma T&D Kupang',
    'ppk_nama'     : 'EKKLESIA DJAHA ASALAKA',
    'ppk_nip'      : '198509192009041002',
    'ppk_jabatan'  : 'Pejabat Pembuat Komitmen',
    'ppk_adr'      : 'Jl. Wee Karou No. -',
    'kadis_nama'   : 'drg. BONAR B. SINAGA, M.Kes',
    'kadis_nip'    : '196802201993121002',
    'no_baphp'     : '01/PPK-Dinkes/OBAT/KF-Q9W/2026',
    'no_bappk'     : '02/PPK-Dinkes/OBAT/KF-Q9W/2026',
    'no_bast3'     : '03/PPK-Dinkes/OBAT/KF-Q9W/2026',
    'no_und'       : '01/Und/Dinkes/Obat/KF-Q9W/2026',
    'no_pho'       : '001/33/RG/OPL/V/2026',
    'tgl_pho'      : '18 Mei 2026',
    'tgl_und'      : '18 Mei 2026',
    'tgl_bast'     : '19 Mei 2026',
    'hari_bast'    : 'Selasa',
    'tgl_bast_long': 'Sembilan Belas',
    'bln_bast_long': 'Mei',
    'thn_bast_long': 'Dua Ribu Dua Puluh Enam',
    'items': [
        ('BIOSAT 1.5 SERUM ANTI TETANUS INJEKSI', '30', 'Pcs', 'Cocok/Lengkap'),
        ('BIOSAVE SERUM ANTI BISA ULAR INJEKSI',  '30', 'Vial','Cocok/Lengkap'),
    ],
    'tim_teknis': [
        ('Apliana Duka Moro, S.Farm',         'Ketua'),
        ('Yosias K. Umbu Paty, SKM',          'Wakil Ketua'),
        ('Yermias Teni Hawu, S.KM',           'Sekretaris'),
        ('Frederika H. Radja, AMD.F',         'Anggota'),
        ('Ester Marintah Purba, S. Farm, Apt','Anggota'),
    ],
}

# ── KOP SURAT (logo kiri, teks kanan, garis bawah saja) ──────────────────────
def kop():
    logo = RLImage(LOGO, width=22*mm, height=22*mm)
    txt_col = [
        P('<b>PEMERINTAH KABUPATEN SUMBA BARAT</b>', S('k1',12,True,TA_CENTER)),
        P('<b>DINAS KESEHATAN</b>',                  S('k2',12,True,TA_CENTER)),
        P('<b>PEJABAT PEMBUAT KOMITMEN</b>',          S('k3',10,True,TA_CENTER)),
        P(d['ppk_adr'],                               S('k4',8,align=TA_CENTER)),
        P('Telepon (0387) - 21093 Fax. (0387) - 21093 Email wesumba@yahoo.com',
          S('k5',8,align=TA_CENTER)),
    ]
    t = Table([[logo, txt_col]], colWidths=[22*mm, TW-22*mm])
    t.setStyle(TableStyle([
        ('VALIGN',      (0,0),(-1,-1),'MIDDLE'),
        ('LINEBELOW',   (0,0),(-1,-1), 2, colors.black),   # hanya garis bawah
        ('TOPPADDING',  (0,0),(-1,-1), 4),
        ('BOTTOMPADDING',(0,0),(-1,-1), 4),
    ]))
    return t

# ── HAL 1: COVER ─────────────────────────────────────────────────────────────
def hal1():
    s = []
    s.append(kop()); s.append(SP(8))
    s.append(P('<u><b>BERITA ACARA SERAH TERIMA PEKERJAAN</b></u>', S('t1',14,True,TA_CENTER)))
    s.append(P(f'<b>Nomor : {d["no_bappk"]}</b>',  S('t2',11,True,TA_CENTER)))
    s.append(P(f'Tanggal : {d["tgl_bast"]}',         S('t3',11,align=TA_CENTER)))
    s.append(SP(6))
    s.append(P('PROGRAM', sCtr))
    s.append(P('<b>PROGRAM PEMENUHAN UPAYA KESEHATAN PERORANGAN DAN UPAYA KESEHATAN MASYARAKAT</b>', S('p1',11,True,TA_CENTER)))
    s.append(SP(4))
    s.append(P('KEGIATAN', sCtr))
    s.append(P('<b>PENYEDIAAN LAYANAN KESEHATAN UNTUK UKM DAN UKP RUJUKAN TINGKAT DAERAH KABUPATEN/KOTA</b>', S('p2',11,True,TA_CENTER)))
    s.append(SP(4))
    s.append(P('<b>DINAS KESEHATAN<br/>KABUPATEN SUMBA BARAT<br/>TAHUN ANGGARAN 2026</b>', S('p3',11,True,TA_CENTER)))
    s.append(SP(8))
    cw=[45*mm,5*mm,TW-50*mm]
    for lbl,val in [
        ('NAMA PEKERJAAN',  d['pekerjaan']),
        ('NOMOR KONTRAK',   d['nomor_sp']),
        ('TANGGAL KONTRAK', d['tgl_sp']),
        ('TANGGAL SELESAI', d['tgl_selesai']),
        ('NILAI KONTRAK',   f'{d["nilai"]}\n({d["terbilang"]})'),
        ('VOLUME',          d['volume']),
        ('LOKASI',          d['lokasi']),
    ]:
        row = Table([[P(lbl,sN),P(':',sCtr),P(val.replace('\n','<br/>'),sN)]], colWidths=cw)
        row.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
                                  ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
        s.append(row)
    s.append(FillToBottom(reserve=38*mm))
    s.append(P('PENYEDIA JASA  :', sN))
    pbox = Table([
        [P(f'<b>{d["penyedia"]}</b>', S('pb',14,True,TA_CENTER))],
        [P(d['penyedia_adr'],          S('pa',9,align=TA_CENTER))],
    ], colWidths=[TW])
    pbox.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,colors.black),
                               ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    s.append(pbox)
    s.append(SP(5))
    s.append(PageBreak())
    return s

# ── HAL 2: BA PPK ─────────────────────────────────────────────────────────────
def hal2():
    s = []
    f9=9; ld=12
    sc =S('c2',f9,align=TA_JUSTIFY,leading=ld)
    scn=S('cn',f9,leading=ld)
    scc=S('cc',f9,align=TA_CENTER,leading=ld)

    s.append(kop()); s.append(SP(1.5))
    s.append(P('<u><b>BERITA ACARA SERAH TERIMA HASIL PEKERJAAN</b></u>',S('h2t',12,True,TA_CENTER)))
    s.append(P(f'<b>NOMOR : {d["no_bappk"]}</b>',S('hn',11,True,TA_CENTER)))
    s.append(SP(1.5))
    s.append(P(f'Pada hari ini {d["hari_bast"]}, tanggal {d["tgl_bast_long"]} bulan {d["bln_bast_long"]} tahun {d["thn_bast_long"]}, yang bertanda tangan dibawah ini :',sc))
    s.append(SP(1))
    cw=[8*mm,32*mm,5*mm,TW-45*mm]
    def rw(a,b,v): return [P(a,scn),P(b,scn),P(':',scc),P(v,scn)]
    for rows in [
        [rw('1.','Nama',f'<b>{d["ppk_nama"]}</b>'),rw('','NIP',d['ppk_nip']),
         rw('','Jabatan',d['ppk_jabatan']),rw('','Alamat',d['ppk_adr']),
         [P('',scn),P('',scn),P('',scn),P('<b>Yang selanjutnya disebut sebagai PIHAK KESATU</b>',scn)]],
        [rw('2.','Nama',f'<b>{d["dir_nama"]}</b>'),
         rw('','Jabatan',d['dir_jabatan']),rw('','Alamat',d['penyedia_adr']),
         [P('',scn),P('',scn),P('',scn),P('<b>Yang selanjutnya disebut sebagai PIHAK KEDUA</b>',scn)]],
    ]:
        t=Table(rows,colWidths=cw)
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        s.append(t)
    s.append(SP(1))
    s.append(P('Bahwa sehubungan dengan selesainya pelaksanaan pekerjaan :',scn))
    s.append(SP(0.5))
    cw2=[55*mm,5*mm,TW-60*mm]
    for lbl,val in [('Nama pekerjaan',f'<b>{d["pekerjaan"]}</b>'),('Nomor Kontrak/SPK',d['nomor_sp']),
        ('Tanggal Kontrak/SPK',d['tgl_sp_p']),('Nomor Addendum Kontrak/SPK','-'),
        ('Tanggal Addendum Kontrak/SPK','-'),('Lama/Tanggal Pelaksanaan','120 (Seratus Dua Puluh) Hari Kalender')]:
        t=Table([[P(lbl,scn),P(':',scc),P(val,scn)]],colWidths=cw2)
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),0.5),('BOTTOMPADDING',(0,0),(-1,-1),0.5)]))
        s.append(t)
    s.append(Table([[P('',scn),P('',scn),P(f'Mulai tanggal {d["tgl_sp_p"]} sampai dengan tanggal {d["tgl_selesai_p"]}.',scn)]],colWidths=cw2))
    s.append(SP(1.5))
    s.append(P(f'Dengan memperhatikan Berita Acara Pemeriksaan Hasil Pekerjaan nomor : {d["no_baphp"]}, tanggal {d["tgl_bast"]}, maka dengan ini menyatakan sebagai berikut :',sc))
    s.append(SP(0.5))
    s.append(NP('1.','PIHAK KEDUA melakukan penyerahan barang sebagaimana dimaksud kepada PIHAK KESATU.'))
    s.append(NP('2.','PIHAK KESATU menerima penyerahan barang yang diserahkan oleh PIHAK KEDUA.'))
    s.append(NP('3.',f'Terhadap hal-hal yang berkenaan dengan pasca serah terima hasil pekerjaan ini tetap mengacu pada ketentuan Surat Pesanan nomor : {d["nomor_sp"]} tanggal {d["tgl_sp_p"]} serta ketentuan peraturan yang berlaku.'))
    s.append(SP(1))
    s.append(P('Demikian Berita Acara Serah Terima Barang ini dibuat dengan sebenarnya guna bahan selanjutnya.',sc))
    s.append(SP(1.5))
    # TTD — tanpa KeepTogether, signature pakai rowHeight
    SM=TW*0.16; COL=TW*0.42; CW2t=[COL,SM,COL]
    SIG_H = 30*mm
    ttd=[
        [P('Yang Menyerahkan :',S('wm',f9,align=TA_CENTER)),P('',scn),P('Yang Menerima :',S('wn',f9,align=TA_CENTER))],
        [P('PIHAK KEDUA',S('pk3',f9,align=TA_CENTER)),P('',scn),P('PIHAK KESATU',S('pk4',f9,align=TA_CENTER))],
        [P(f'<i><b>{d["penyedia"]}</b></i>',S('pn',f9,False,TA_CENTER)),P('',scn),P('<i><b>PEJABAT PEMBUAT KOMITMEN,</b></i>',S('pm',f9,False,TA_CENTER))],
        [P('',scn),P('',scn),P('',scn)],
        [P(f'<u><b>{d["dir_nama"]}</b></u>',S('dn2',f9,True,TA_CENTER)),P('',scn),P(f'<u><b>{d["ppk_nama"]}</b></u>',S('pn2',f9,True,TA_CENTER))],
        [P('Kepala Cabang',S('dj',f9,align=TA_CENTER)),P('',scn),P(f'NIP. {d["ppk_nip"]}',S('ni',f9,align=TA_CENTER))],
    ]
    t2=Table(ttd,colWidths=CW2t,rowHeights=[ld+2,ld+2,ld+2,SIG_H,ld+2,ld+2])
    t2.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    s.append(t2)
    s.append(SP(1.5))
    s.append(P('Mengetahui :',S('mg',f9,align=TA_CENTER)))
    s.append(P('<b>KEPALA DINAS KESEHATAN KABUPATEN SUMBA BARAT,</b>',S('kd2',f9,True,TA_CENTER)))
    s.append(SP(10))
    s.append(P(f'<u><b>{d["kadis_nama"]}</b></u>',S('kn',f9,True,TA_CENTER)))
    s.append(P(f'NIP. {d["kadis_nip"]}',S('kni',f9,align=TA_CENTER)))
    s.append(PageBreak())
    return s

# ── HAL 3: BA PHP ─────────────────────────────────────────────────────────────
def hal3():
    s = []
    f9=9; ld=12
    sc =S('c3',f9,align=TA_JUSTIFY,leading=ld)
    scn=S('n3',f9,leading=ld)
    scc=S('cc3',f9,align=TA_CENTER,leading=ld)
    s8 =S('s8',8,leading=11)
    s8c=S('s8c',8,align=TA_CENTER,leading=11)
    s8b=S('s8b',8,True,align=TA_CENTER,leading=11)

    s.append(kop()); s.append(SP(1.5))
    s.append(P('<u><b>BERITA ACARA PEMERIKSAAN PEKERJAAN</b></u>',S('bap',12,True,TA_CENTER)))
    s.append(P(f'NOMOR : {d["no_baphp"]}',S('bn',f9,align=TA_CENTER)))
    s.append(SP(2))
    s.append(P(f'Berdasarkan surat Direktur {d["penyedia"]} Nomor : {d["no_pho"]} tanggal {d["tgl_pho"]} perihal Permohonan Penerimaan Hasil Pekerjaan, maka pada hari ini {d["hari_bast"]} tanggal {d["tgl_bast_long"]} bulan {d["bln_bast_long"]} tahun {d["thn_bast_long"]}, yang bertanda tangan dibawah ini :',sc))
    s.append(SP(1))
    cw=[30*mm,5*mm,TW-35*mm]
    for lbl,val in [('Nama',d['ppk_nama'].title()),('Jabatan',d['ppk_jabatan'])]:
        t=Table([[P(lbl,scn),P(':',scc),P(val,scn)]],colWidths=cw)
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        s.append(t)
    s.append(SP(1.5))
    s.append(P(f'Yang berdasarkan Surat Keputusan Kepala Dinas Kesehatan Kabupaten Sumba Barat Nomor : DINKES/002.a/KEP/2026 tentang Penunjukan Pejabat Pembuat Komitmen, Pejabat Pengadaan Barang / Jasa Pada Dinas Kesehatan Kabupaten Sumba Barat Tahun Anggaran 2026 tanggal 05 Januari 2026, bersama - sama dengan Tim Teknis telah melakukan penilaian dan pemeriksaan secara langsung terhadap hasil pekerjaan {d["pekerjaan"].title()}, yang dilaksanakan oleh {d["penyedia"]} dan dengan memperhatikan :',sc))
    s.append(SP(1))
    s.append(NP('1.',f'Surat Pesanan Nomor : {d["nomor_sp"]} tanggal {d["tgl_sp_p"]};'))
    s.append(NP('2.','Kelengkapan lainnya.'))
    s.append(NP('3.','Pemeriksaan visual Barang sebagai berikut :'))
    s.append(SP(1))
    hdr=[P('<b>No</b>',s8b),P('<b>Nama Barang / Item Pekerjaan</b>',s8b),
         P('<b>Kuantitas</b>',s8b),P('<b>Satuan</b>',s8b),P('<b>Keterangan</b>',s8b)]
    rows_i=[hdr]+[[P(str(i),s8c),P(n,s8),P(q,S('iq',8,align=TA_RIGHT,leading=11)),
                   P(sat,s8c),P(ket,S('ik',8,align=TA_CENTER,leading=11))]
                  for i,(n,q,sat,ket) in enumerate(d['items'],1)]
    cw_i=[10*mm,TW-10*mm-22*mm-16*mm-25*mm,22*mm,16*mm,25*mm]
    t_i=Table(rows_i,colWidths=cw_i)
    t_i.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.5,colors.black),('INNERGRID',(0,0),(-1,-1),0.5,colors.black),
        ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2),('LEFTPADDING',(0,0),(-1,-1),2),
    ]))
    s.append(t_i); s.append(SP(1.5))
    s.append(NP('4.',f'Dari hasil pemeriksaan {d["penyedia"]} telah menyelesaikan seluruh pekerjaan {d["pekerjaan"].title()} sesuai dengan volume 1 Paket dan ketentuan-ketentuan yang termuat dalam SP.'))
    s.append(SP(0.5))
    s.append(NP('5.','Terhadap hal-hal yang berkenaan dengan layanan purna jual, tetap mengacu pada ketentuan dalam SPK/kontrak dan/atau jaminan lain yang mengikuti atas barang tersebut dari PIHAK KEDUA .'))
    s.append(SP(1))
    s.append(P('Demikian Berita Acara Pemeriksaan Hasil Pekerjaan ini dibuat dengan sebenarnya guna bahan selanjutnya.',sc))
    s.append(SP(1.5))
    tim_rows=[[P('<b>Nama</b>',s8b),P('<b>Jabatan</b>',s8b),P('<b>Tanda Tangan</b>',s8b)]]
    for nm,jb in d['tim_teknis']:
        tim_rows.append([P(nm,s8),P(jb,s8c),P('',scn)])
    n_data = len(d['tim_teknis'])
    tim_t=Table(tim_rows,colWidths=[48*mm,24*mm,24*mm],
                rowHeights=[None] + [12*mm]*n_data)
    tim_t.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.5,colors.black),('INNERGRID',(0,0),(-1,-1),0.5,colors.black),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2),
    ]))
    kiri=[P('<b>Pejabat Pembuat Komitmen</b>',S('pkl3',f9,True)),SP(12),
          P(f'<b>{d["ppk_nama"]}</b>',S('pkn3',f9,True)),
          P(f'NIP. {d["ppk_nip"]}',S('pkni3',f9))]
    kanan=[P('Turut Bersama - sama membantu pemeriksaan :',scn),
           P(f'Tim Teknis Dinas Kesehatan T.A 2026',S('tt3',8,True)),tim_t]
    ttd=Table([[kiri,kanan]],colWidths=[TW*0.36,TW*0.64])
    ttd.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP')]))
    s.append(ttd)
    s.append(PageBreak())
    return s

# ── HAL 4: SURAT UNDANGAN ────────────────────────────────────────────────────
def hal4():
    s = []
    s.append(kop()); s.append(SP(5))
    s.append(P(f'Waikabubak, {d["tgl_und"]}', sR)); s.append(SP(3))
    cw=[25*mm,5*mm,TW-30*mm]
    for lbl,val in [('Nomor',d['no_und']),('Lampiran','--'),
                    ('Perihal','<u>Permohonan Pemeriksaan Hasil Pekerjaan</u>')]:
        t=Table([[P(lbl,sN),P(':',sCtr),P(val,sN)]],colWidths=cw)
        t.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
        s.append(t)
    s.append(SP(5))
    s.append(P('Kepada Yth.', sN)); s.append(P('Tim Teknis pada Dinas Kesehatan T.A 2026', sN))
    s.append(P('di-', sN)); s.append(P('<u>Tempat</u>', sN))
    s.append(SP(5))
    s.append(P(f'Sehubungan dengan Surat dari Direktur {d["penyedia"]} nomor : {d["no_pho"]} tanggal {d["tgl_pho"]}, perihal Permohonan Penerimaan Hasil Pekerjaan, maka kami dari pihak Pejabat Pembuat Komitmen ingin mengajukan permintaan kepada Tim Teknis untuk secara bersama - sama memeriksa kelengkapan barang dimaksud, yang akan dilaksanakan pada :', sNJ))
    s.append(SP(3))
    for lbl,val in [('Hari/tanggal',f'{d["hari_bast"]}, {d["tgl_bast"]}'),
                    ('Pukul','09.00 WITA'),('Tempat','Gudang Farmasi Kesehatan Kabupaten Sumba Barat'),
                    ('Alamat',d['ppk_adr'])]:
        t=Table([[P(lbl,sN),P(':',sCtr),P(val,sN)]],colWidths=cw)
        t.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
        s.append(t)
    s.append(SP(4))
    s.append(P('Demikian Undangan ini disampaikan untuk maklum dan diindahkan.', sNJ))

    # TTD PPK — kolom kanan (sedikit lebih kiri dari penyedia di hal5)
    COL_UND_L = TW * 0.50; COL_UND_R = TW * 0.50
    ttd_und_rows = [
        [P('',sN), P('<b>PEJABAT PEMBUAT KOMITMEN</b>', S('pu1',10,True,TA_CENTER))],
        [P('',sN), P('<b>DINAS KESEHATAN</b>',           S('pu2',10,True,TA_CENTER))],
        [P('',sN), P('<b>TAHUN ANGGARAN 2026</b>',        S('pu3',10,True,TA_CENTER))],
        [P('',sN), SP(15)],
        [P('',sN), P(f'<u><b>{d["ppk_nama"]}</b></u>', S('pun',10,True,TA_CENTER))],
        [P('',sN), P(f'NIP. {d["ppk_nip"]}',            S('punip',10,align=TA_CENTER))],
    ]
    t_und = Table(ttd_und_rows, colWidths=[COL_UND_L, COL_UND_R])
    t_und.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
                                ('TOPPADDING',(0,0),(-1,-1),1),
                                ('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    ttd_und = KeepTogether([SP(8), t_und])
    s.append(ttd_und)
    s.append(SP(8))
    s.append(P('<u>Tembusan disampaikan dengan hormat kepada :</u>', sN))
    s.append(P('1.  Kepala Dinas Kesehatan Kabupaten Sumba Barat', sN))
    s.append(PageBreak())
    return s

# ── HAL 5: SURAT PHO PENYEDIA ────────────────────────────────────────────────
def hal5():
    s = []
    # Header
    s.append(P('<b>PT. KIMIA FARMA T&amp;D KUPANG</b>', S('s1',18,True,TA_CENTER)))
    s.append(P('Jl. Herewila No. 38, Kel. Naikoten II, Kecamatan Kota Raja, Kota Kupang - NTT', S('s2',8,align=TA_CENTER)))
    s.append(P('Telp: (0380) 831618', S('s3',8,align=TA_CENTER)))
    s.append(HRFlowable(width=TW, thickness=2, color=colors.black))
    s.append(SP(8))

    # Sisi kiri: Nomor / Lampiran / Perihal — ':' sejajar pakai tabel
    sK = S('sk',10,leading=13)
    sKC = S('skc',10,align=TA_CENTER,leading=13)
    meta_rows = [
        [P('Nomor',   sK), P(':',sKC), P(d['no_pho'],              sK)],
        [P('Lampiran',sK), P(':',sKC), P('3 (tiga) berkas',        sK)],
        [P('Perihal', sK), P(':',sKC), P('Permohonan Penerimaan Hasil Pekerjaan', sK)],
    ]
    kiri_tbl = Table(meta_rows, colWidths=[22*mm, 6*mm, TW*0.55-28*mm])
    kiri_tbl.setStyle(TableStyle([
        ('VALIGN',       (0,0),(-1,-1),'TOP'),
        ('TOPPADDING',   (0,0),(-1,-1),0),
        ('BOTTOMPADDING',(0,0),(-1,-1),1),
        ('LEFTPADDING',  (0,0),(-1,-1),0),
        ('RIGHTPADDING', (0,0),(-1,-1),0),
    ]))
    kiri_blok = [kiri_tbl]

    # Sisi kanan: Kepada
    kanan_blok = [
        P('Kepada', sN),
        P('Yth. Pejabat Pembuat Komitmen', sN),
        P('pada Dinas Kesehatan', sN),
        P('Kabupaten Sumba Barat', sN),
        P('Tahun Anggaran 2026', sN),
        P('di-', sN),
        P('<u>Tempat</u>', sN),
    ]

    # Gabungkan kiri dan kanan dalam 2 kolom
    meta_tbl = Table([[kiri_blok, kanan_blok]], colWidths=[TW*0.55, TW*0.45])
    meta_tbl.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('TOPPADDING',(0,0),(-1,-1),0),
        ('BOTTOMPADDING',(0,0),(-1,-1),0),
    ]))
    s.append(meta_tbl)
    s.append(SP(8))

    # Isi surat
    s.append(P('Dengan hormat,', sN))
    s.append(SP(4))
    s.append(P('Sesuai dengan perihal diatas dengan ini kami mohon dilakukan pembayaran hasil pekerjaan, untuk paket pekerjaan sbb :', sNJ))
    s.append(SP(2))
    for lbl,val in [
        ('Nama Paket Pekerjaan', d['pekerjaan'].title()),
        ('Nomor Kontrak',        d['nomor_sp']),
        ('Tanggal Kontrak',      d['tgl_sp_p']),
        ('Waktu Pelaksanaan',    '120 Hari Kalender'),
    ]:
        t = Table([[P(lbl,sN),P(':',sCtr),P(val,sN)]], colWidths=[45*mm,5*mm,TW-50*mm])
        t.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
        s.append(t)
    s.append(SP(4))
    s.append(P('Bahwa sesuai surat pesanan diatas penyedia telah mengirimkan barang sampai ke Gudang Farmasi Kesehatan Kabupaten Sumba Barat Sejumlah 1 Paket', sNJ))
    s.append(SP(4))
    s.append(P('bersama surat ini, kami lampirkan beberapa dokumen pendukung guna pelaksanaan pembayaran 100% atas pekerjaan dimaksud, yaitu :', sNJ))
    for i,v in enumerate(['Faktur / Invoice mengiriman barang','Faktur Pajak dan NPWP','FC Rekening Giro Perusahaan'],1):
        s.append(P(f'{i}. {v}', sN))
    s.append(SP(4))
    s.append(P('Demikian surat ini kami sampaikan atas perhatian kami ucapkan terima kasih', sNJ))

    # TTD kanan
    COL_R = TW * 0.45; COL_L = TW - COL_R
    ttd_rows = [
        [P('',sN), P(f'Waikabubak, {d["tgl_pho"]}', S('wp2',10,align=TA_CENTER))],
        [P('',sN), SP(2)],
        [P('',sN), P(f'<b>{d["penyedia"]}</b>', S('pn3',10,True,TA_CENTER))],
        [P('',sN), SP(15)],
        [P('',sN), P(f'<u><b>{d["dir_nama"]}</b></u>', S('dn3',10,True,TA_CENTER))],
        [P('',sN), P('Kepala Cabang', S('dj2',10,align=TA_CENTER))],
    ]
    t_pho = Table(ttd_rows, colWidths=[COL_L, COL_R])
    t_pho.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
                                ('TOPPADDING',(0,0),(-1,-1),1),
                                ('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    s.append(KeepTogether([SP(6), t_pho]))
    return s


# ── BUILD ─────────────────────────────────────────────────────────────────────
story = hal1() + hal2() + hal3() + hal4() + hal5()
def cover_border(canv, doc):
    canv.saveState()
    W2,H2=A4
    gL=ML-5*mm; gR=8*mm; gT=8*mm; gB=8*mm   # kiri 0,5cm dari teks; kanan 8mm dari tepi
    canv.setLineWidth(1.2); canv.rect(gL, gB, W2-gL-gR, H2-gT-gB)
    canv.setLineWidth(0.5); canv.rect(gL+3, gB+3, W2-gL-gR-6, H2-gT-gB-6)
    canv.restoreState()
def other_pages(canv,doc): pass
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB)
doc.build(story, onFirstPage=cover_border, onLaterPages=other_pages)
print('PDF selesai:', OUT)
