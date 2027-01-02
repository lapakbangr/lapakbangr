# Diorama 3D Hidup — Detail Membulat Padat, Kamera Hidup, Transisi Nyambung, Warna Rapi

Skill inti eksekusi visual Naura, dimatangkan 2026-12-28 setelah rangkaian tes
sumur kering ditolak: 2D datar → 2,5D lapisan bertumpuk → 3D kaku. Pelajaran
kerasnya: **simpel di komposisi, bukan simpel di eksekusi.** Satu fokus lega,
tapi 3D beneran yang bisa diorbit dan dibedah. 2,5D datar tidak laku untuk
porto jualan dan tidak lolos pegangan visual. Struktur/teknik saja dari
referensi (maz.annaz dkk) — jangan tiru karya, karakter, komposisi persis,
teks papan, naskah, atau topik khas kreator mana pun.

Mode QC ketat berlaku di semua tahap skill ini: iterasi internal sampai lolos
standar sendiri, revisi sampah jangan dikirim ke Naura, maksimal 2 putaran
revisi dari Naura/Wiwi, laporan Selesai / Bukti / Masalah / Butuh keputusan
Naura. Wiwi QC final; eksekusi tidak memutuskan aman/lolos sendiri.

## 0. Uji 3D beneran (gagal satu = belum 3D, jangan kirim)

- **Uji orbit:** putar kamera azimuth ±20–35° dari posisi utama. Semua objek
  utama harus tetap masuk akal: punya sisi, ketebalan, atap, kaki yang menapak.
  Kalau ada yang jadi garis/kertas/tembus, itu lapisan 2,5D — bangun ulang
  sebagai volume, bukan ditambal.
- **Uji bedah:** mekanisme inti (pipa, garis air, jalan pintas, isi mesin)
  bisa dibuka cutaway/x-ray dan tetap terbaca saat kamera bergerak, bukan
  gambar tempel di muka depan slab.
- **Uji paralaks:** foreground, subjek, background bergerak dengan kecepatan
  beda yang terasa saat kamera geser. Semua bergerak seirama = datar.
- **Uji bayangan:** bayangan kontak menempel di bawah tiap objek dan berubah
  masuk akal mengikuti cahaya; objek melayang tanpa bayangan kontak = tempelan.
- Slab/pulau diorama boleh, tapi muka depan + sisi + permukaan + underside
  semua bervolume dan berdetail; ceruk potongan (cutaway) punya dinding dalam,
  bukan lubang kosong.

## 1. Detail membulat padat

### Bentuk membulat (siluet dulu, segmen kemudian)
- Dilarang box/cylinder mentah bersudut tajam untuk objek yang terlihat dekat.
  Three.js: `RoundedBoxGeometry` radius 4–10% sisi terpendek objek, segmen 3–5.
  Blender: Bevel modifier width 0,01–0,05 relatif skala objek, segments 3,
  shade smooth + auto-smooth/weighted normal. Naikkan segmen saja tanpa
  membulatkan siluet tidak cukup (pelajaran Braess v3).
- Proporsi chibi terkendali: bangunan agak gemuk (tinggi 0,8–1,2× lebar),
  atap tebal berlis + bubungan kapsul, tiang sudut krem, kendaraan badan/kabin
  radius besar + ban torus + hub bola + bemper bulat, pohon tajuk bola kecil
  berlapis 3–5 (bukan satu bola polos), daun palem kapsul pipih melengkung,
  orang kapsul anggota tebal (bukan stick), bibir slab pipa + bola sudut.
- Tepi papan/jendela/pintu/poster pakai bentuk roundRect; papan tidak boleh
  persegi tajam menempel dinding.
- Outline hitam tipis konsisten (inverted hull / Freestyle / Grease Pencil,
  satu cara per proyek). Ketebalan outline diskalakan jarak: objek jauh lebih
  tipis, jangan sampai detail kecil tenggelam jadi blob hitam di layar HP.

### Padat tapi mata tidak capek
- Anggaran detail per lapisan: foreground 3–6 benda besar terbaca, midground
  subjek + 8–15 detail pendukung, background 10–20 detail kecil berulang
  (rumah berlapis, kabel, jemuran, pohon, tiang). Detail mengecil dan
  kontrasnya menurun makin ke belakang — padat di belakang, lega di fokus.
- Tiap permukaan besar wajib punya minimal satu cerita kecil: dinding →
  jendela bergorden + kotak bunga / AC / poster harga; tanah → retakan,
  tambalan, rumput tepi, genangan, bayangan pohon; atap → genteng berbaris,
  talang, antena/parabola, jemuran. Permukaan polos selebar >15% frame = gagal.
- Detail spesifik Indonesia yang spesifik, bukan generik: tabung melon,
  galon, rak sachet, toples kerupuk, kentongan, umbul-umbul, kabel semrawut
  tiang listrik, sandal di teras, motor parkir. Spesifik = terasa nyata.
- Anti-tabrakan: detail tidak menutupi papan nama, label, wajah, atau
  mekanisme inti. Cek di frame vertikal paling sempit, bukan hanya horizontal.
  Orang/hewan latar diberi jalur dan jarak; tidak saling tumpuk/nabrak.
- Variasi terkendali: rumah beda warna dinding/tekstur/atap tapi satu keluarga
  palet; ulangi motif (genteng, pagar, pot) dengan variasi kecil, jangan acak
  total sampai terlihat seperti aset tempelan dari banyak sumber.

## 2. Kamera hidup

- Kamera tidak pernah diam >1,5 detik tanpa alasan; gerak selalu punya alasan
  cerita: dekat ke hook → mundur membuka sistem → turun/naik mengikuti
  mekanisme → push halus ke punchline. Satu gerakan utama per segmen.
- Resep gerak baku (8 detik): 0–2 dtk hook dekat subjek bergerak (kamera
  push-in pelan 5–10% atau orbit kecil ±8°), 2–4,5 dtk mundur + orbit
  15–30° membuka diorama, 4,5–6,5 dtk turun/geser mengikuti mekanisme,
  6,5–8 dtk push halus + berhenti di label/angka akhir. Sesuaikan, jangan
  kaku mengikuti angka bila cerita lain.
- Easing wajib: smootherstep / easeInOutCubic untuk mulai-berhenti kamera,
  overshoot ringan (2–4%) hanya untuk pop teks/objek, anticipation mundur
  kecil sebelum melesat, follow-through goyangan kecil saat berhenti.
  Gerak linear konstan = robot = gagal.
- `lookAt` dihaluskan (lerp target 0,08–0,15 per frame) supaya tidak patah;
  target kamera pindah antar titik cerita (pompa → pulau → garis air), bukan
  selalu titik tengah slab.
- Elevasi isometrik/agak tinggi untuk keterbacaan sistem, tapi hook boleh
  lebih rendah/dekat untuk rasa. Kamera terlalu rendah = jalan/mekanisme
  tenggelam ketutup bangunan (pelajaran Braess); terlalu tinggi = mainan datar.
- Frame penuh: subjek + diorama mengisi 70–90% tinggi frame vertikal di
  segmen sistem; ruang kosong besar di bawah/atas (>20% frame) = gagal,
  kecuali memang disengaja satu fokus dan tetap ada penyeimbang visual.
- 24 fps murni dari render asli. Interpolasi ffmpeg untuk menaikkan fps
  menimbulkan ghosting saat kamera mundur (terbukti di tes sumur) — dilarang
  sebagai jalan pintas; render frame asli atau terima fps script dan laporkan.
- Kehidupan latar: minimal 3 gerak loop terbaca di 2 detik pertama (jemuran
  berkibar, ayam/kucing jalan, asap, daun goyang, kendaraan lewat, burung,
  air beriak) dengan fase berbeda, tidak serentak seperti metronom, dan tidak
  mencuri fokus dari mekanisme.

## 3. Transisi nyambung

- Potongan mengikuti sebab-akibat dan napas/VO, bukan durasi tetap 3–4 detik.
  Satu segmen = satu pertanyaan, visual mulai menjawab sebelum narasi selesai.
- Empat transisi baku, pilih yang sebabnya jelas:
  1. **Foreground wipe:** awan/pohon/kendaraan besar lewat menutup frame
     0,4–0,8 dtk, adegan berganti di baliknya. Arah wipe sama arah gerak kamera.
  2. **Match cut:** bentuk/arah gerak/warna aksen sama antaradegan
     (lingkaran ember → lingkaran sumur; panah turun → garis air turun).
  3. **Skala:** detail kecil → kamera mundur jadi sistem besar, atau sebaliknya
     push masuk ke mekanisme (cutaway/x-ray dibuka saat kamera mendekat).
  4. **Objek penghubung:** satu objek/maskot/hero sama masuk-keluar frame
     menyambung adegan; hero konsisten, lingkungan yang berubah.
- Arah layar konsisten: gerak kiri→kanan jangan tiba-tiba berbalik tanpa
  alasan; garis air/panah/angka bergerak searah mekanisme.
- Bunyi memicu transisi (whoosh wipe, klik, rem, hening singkat sebelum
  kejutan) di bawah VO, tidak menutupi VO. VO final urusan Wiwi/Gemini;
  contoh VO hanya untuk timing.
- Angka/label muncul di akhir segmen sebagai penutup bukti (pop + overshoot
  kecil), bukan menempel dari awal menutupi mekanisme. Label besar, utuh,
  tidak kepotong, margin aman dari tepi frame dan area UI Shorts.
- Ending membalik premis hook dan nyambung loop ke frame awal Shorts;
  berhenti di klimaks/punchline, tidak ada ekor diam.

## 4. Warna rapi tidak norak

- Aturan 60-30-10: ±60% warna dasar netral hangat (krem, terakota muda,
  sage, biru langit lembut), ±30% warna pendukung satu keluarga, ±10% aksen.
  Satu warna aksen saja menunjuk mekanisme kunci (mis. oranye jalan pintas,
  biru air, merah kering); objek lain tidak berteriak.
- Saturasi terkendali: warna dasar saturasi sedang-rendah, aksen boleh
  jenuh. Semua warna jenuh bersamaan = norak dan mata capek. Cek thumbnail
  kecil: subjek harus tetap paling menonjol.
- Nilai (value) berjenjang: foreground lebih gelap/kontras, background lebih
  terang/pudar (atmospheric depth). Hero hangat terang melawan latar yang
  makin dingin/gelap saat eskalasi.
- Air bukan bidang biru datar: gradasi kedalaman, strata/kerikil terlihat,
  gelembung naik, riak muka air, tembus pandang sebagian. Tanah bukan bidang
  cokelat datar: strata berlapis, batu, akar, retakan, fosil/detail terkubur.
- Cahaya satu arah konsisten + bayangan lembut + bayangan kontak radial di
  bawah objek; gradasi toon 4–6 tingkat, bukan shading realistis kusam.
  Supersample render (pixelRatio 1,25 video / 1,4 still) supaya tepi bersih.
- Palet berubah antar episode (waktu hari/aksen) supaya tidak kembar, tapi
  identitas lane dan tokoh tidak berubah. Warna label tokoh tetap per tokoh.

## 5. Alur kerja hemat render

1. Preview resolusi rendah (360px) 3 frame: hook, sistem, punchline.
   Cek mata: hook kebaca tanpa angka, kamera bergerak, tidak ada orang kaku
   mengganggu mekanisme, uji orbit lolos, label besar, angka konsisten.
2. Satu kriteria preview gagal = perbaiki internal, jangan render penuh,
   jangan kirim ke Naura.
3. Render tes 8 detik hanya setelah preview lolos. Verifikasi ffprobe:
   durasi tepat, fps, frame count, resolusi. Cek frame dari video final
   (bukan hanya still scene) di t hook/tengah/akhir.
4. Kirim satu kandidat: video tes + 3 frame + contact sheet. Laporan
   Selesai / Bukti / Masalah / Butuh keputusan Naura, masalah disebut jujur
   (mis. belum sehalus referensi), jangan klaim mirip kalau belum mirip.
5. Angka tidak boleh beda antarframe/label/naskah (pelajaran 32 lawan 35;
   sumur: 12 / 8 / 13 / 18 / 30 m konsisten). Cek angka terakhir sebelum kirim.

## 6. Latihan wajib sebelum kandidat berikutnya

Latihan 5–10 detik per teknik di set sendiri, bukti video, bukan laporan saja:
1. Orbit bedah: satu objek hero diorbit 35° sambil cutaway dibuka.
2. Foreground wipe + match cut menyambung dua adegan.
3. Skala: detail pompa/keran → mundur sistem kampung → turun garis mekanisme.
4. Warna: satu scene yang sama dirender 3 palet, pilih yang subjeknya paling
   menonjol di thumbnail kecil; simpan palet lolos sebagai bank.
Teknik yang lolos QC Wiwi disimpan ke library reusable
(`editing_diorama_reusable`); yang gagal dicatat penyebabnya, tidak diulang
buta. Bedah referensi per detik (hook, kamera, cut, easing, skala, arah
gerak, teks, warna, cahaya, bunyi pemicu) sebelum latihan — tekniknya saja,
bukan isinya.

## Checklist QC kandidat

- [ ] Uji orbit/bedah/paralaks/bayangan lolos — 3D beneran, bukan 2,5D
- [ ] Siluet membulat, tidak ada box tajam dekat kamera, outline konsisten
- [ ] Detail padat berjenjang, tidak ada permukaan polos besar, tidak tabrakan
- [ ] Kamera bergerak beralasan + easing, tidak diam >1,5 dtk, frame penuh
- [ ] ≥3 gerak latar terbaca di 2 detik pertama, fase tidak serentak
- [ ] Transisi sebab-akibat (wipe/match/skala/penghubung), arah layar konsisten
- [ ] Warna 60-30-10, satu aksen mekanisme, air/tanah bertekstur bukan bidang datar
- [ ] Label/angka di akhir, besar utuh tidak kepotong, angka konsisten semua frame
- [ ] Preview lolos dulu, ffprobe terverifikasi, frame final dicek mata
- [ ] Satu kandidat saja dikirim; masalah jujur disebut, tidak klaim mirip
