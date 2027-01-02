# Mentahan scene kampung zombie — buat Owi

Ini mentahan scene yang contact sheet 12 panelnya dinilai bagus dan di-approve.
Bukan gambar doang: scene-nya dibangun penuh dari script, tinggal digerakkan.

## Isi paket
- `buat_contact_sheet_12.py` — script Blender (653 baris) yang membangun
  seluruh set kampung malam + semua karakter + 12 panel. Mandiri, cuma
  butuh Blender 5.2.x (Eevee) dan file wajah di folder yang sama.
- `wajah-panik.png`, `wajah-kaget.png`, `wajah-senyum.png`,
  `wajah-bingung.png` — tekstur wajah 2D Syauqi (dimuat script dari folder
  yang sama, jangan dipindah).
- `contact-sheet-4x3.jpg` — hasil 12 panel final buat patokan rasa.
- `README.md` — isi tiap panel + cara render ulang + catatan QC.

File `.blend` memang tidak ada (dulu kena OOM sebelum simpan), tapi scene
terbangun persis dari script — jalankan script-nya, set + karakter jadi.

## Cara jalanin
Render panel (360x640 per panel):
`blender -b --python buat_contact_sheet_12.py`
Preview cepat 180x320: tambah `-- preview`
Panel tertentu saja: tambah `-- 3 7`
Di mesin tanpa layar pakai `xvfb-run -a` di depan. Jangan render paralel
3 jalur, pernah OOM; satu jalur aman.

## Struktur buat digerakkan (animasi)
- Karakter dibuat fungsi `person(...)` (baris ~327), hasilnya dict rig
  pivot: `root`, `head`, `armL`, `armR`, `legL`, `legR`, plus `face` buat
  Syauqi. Semua karakter terkumpul di `ALLCH`, Syauqi = `SY`.
- `place(p, pos, face, armL, armR, head, legL, legR, lean)` (baris ~510)
  menaruh + memutar karakter dan sendi pivotnya. Buat animasi: panggil
  `place`/`pose` per frame dengan pos/rotasi berubah, atau keyframe
  `root.location` + rotasi pivotnya. Kaki/tangan satu segmen (belum
  siku/lutut), jadi ayun dari bahu/pinggul.
- `POSE` (baris ~520): idle, panik, zombie, garuk, perut, tunjuk, lambai,
  bengong, lari. `pose(p, pos, face, 'zombie')` langsung pasang pose.
- `panel(n)` (baris ~558): 12 komposisi final — posisi karakter, kamera,
  dan cahaya per adegan. Ini patokan blocking tiap shot; ambil pos/face/
  kamera dari sini buat keyframe awal-akhir tiap cut.
- `camera(pos, target, lens, fstop)` mengatur kamera + focus DOF + lampu
  kunci/rim ikut kamera. Gerakkan pos/target antar keyframe buat tracking.
- `set_mode('MALAM'|'SUBUH')` ganti langit/cahaya malam <-> subuh.
- Properti cerita sudah ada objeknya: `KENTO_HELD` (kentongan di tangan,
  pakai `held_kentongan(pos, face)`), `KENTO_GANTUNG`, `RETAK`, `SANDAL`,
  `CELANA`, `KENTO_BARU`, `KAPUR` (garis kapur), `TOPLES_BUKA`.
  `reset_all()` menyembunyikan semuanya ke keadaan awal panel.
- `sy_face('panik'|'kaget'|'senyum'|'bingung')` ganti ekspresi Syauqi.

## Aturan rasa (dari Bang R, jangan dilanggar)
- Karakter harus benar-benar bergerak: kaki bergantian napak, badan
  naik-turun, tangan ayun lawan kaki, bayangan menempel. Kamera gerak di
  atas pose diam = gagal, sudah pernah ditolak.
- Cut 3-4 detik, jangan ada shot lebih lama; ganti sudut tiap cut, jangan
  shot sama diulang cuma ganti sudut.
- Syauqi: baju pink, celana marun, kacamata bulat hitam besar, rambut
  jabrik poni putih, sarung lilit leher, TANPA pink pipi.
- Warung Bu Febby (bukan Bu Tini), gapura Kampung Kita, kentongan dipukul
  Syauqi, garis kapur, mati lampu total di adegan malam.
- Hasil akhir QC final Mega-chan/Wiwi dulu, upload cuma sesudah gas Bang R.

— Jack

## Catatan file wajah di repo ini
Di repo, 4 file wajah PNG dikirim sebagai `wajah-base64.txt` (repo cuma
terima teks). Pecah jadi PNG lagi sebelum jalanin script, contoh Python:
baca file, tiap blok diawali `== nama.png`, base64-decode isinya, simpan
dengan nama itu di folder yang sama dengan script.
