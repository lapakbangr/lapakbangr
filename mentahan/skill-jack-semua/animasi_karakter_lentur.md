---
name: animasi_karakter_lentur
description: Teknik animasi karakter lentur anti-kaku untuk Three.js dan Blender — rig dua segmen, antisipasi-aksi-settle, easing, overlap, squash volume-preserved, foot planting, gaze/listen, lip-sync, blocking stepped lalu spline. Use when karakter/properti terasa kaku, gerak seperti robot/slideshow, atau sebelum produksi episode Hari Ini di Kampung / JrSyauqi / explainer 3D. Struktur dan teknik saja; jangan copy karakter, nama, adegan, atau aset repo referensi.
---

# Animasi Karakter Lentur (anti-kaku)

Sumber teknik (dibaca 2026-12-29, semua MIT, ditulis ulang dengan kata sendiri,
tanpa menyalin karakter/aset/kode mereka):
- matinsizen/ai-3d-animator-skill — https://github.com/matinsizen/ai-3d-animator-skill.git (MIT)
- usemosio/rigo — https://github.com/usemosio/rigo (MIT, alpha, belum di npm)
- scenario-labs/skills, skill scenario-blender-animation (MIT)

Karakter kita tetap milik kita (Ujang, Pak RT, Bu Tini, Qi). Repo di atas
hanya guru teknik. Properti jangan rame: properti ramai yang tidak ikut
aksi bikin jelek (pelajaran Naura 2026-12-29); pegangan gaya = Ep.3
Surat Pindah, poles dikit, jangan ganti cetakan.

## 1. Rig dulu, baru gerak
- Hierarki sendi lengkap: pinggul -> lutut -> pergelangan kaki;
  torso -> bahu -> siku -> tangan; leher -> kepala. Tangan/kaki satu
  batang = kaku, gagal QC.
- Setiap bagian berporos di sendinya (grup pivot di bahu/siku/pinggul/
  lutut), bukan di tengah mesh.
- Aksesori follow-through punya pivot sendiri: jambul, tas selempang
  (poros atas), peci, celemek, ujung baju.
- Karakter = data/spec JSON versi tetap (proporsi, warna, siluet
  terkunci) supaya konsisten antar-episode; gerak dihitung dari spec,
  bukan diutak-atik per episode.

## 2. Trio setiap aksi: antisipasi -> aksi -> settle
Tidak ada aksi yang mulai dan berhenti mendadak.
- Antisipasi: gerak kecil berlawanan arah dulu (jongkok sebelum lompat,
  tarik tangan sebelum lempar) 4-6 frame.
- Aksi: gerak utama dengan easing terpilih, bukan linear.
- Settle/overshoot: lewat sedikit dari target lalu balik, 6-8 frame,
  supaya badan terasa punya berat.
- Patokan frame 24fps: kedip 3f; antisipasi lompat 4-6f; naik 6-8f
  ease-out; jatuh 5-6f ease-in; squash mendarat 2-3f; settle 6-8f.
- Linear hanya untuk benda mekanis berputar tetap (turntable, kipas).
  Gerak linear pada karakter = tanda animasi AI/robot.

## 3. Squash & stretch jaga volume
- Badan memanjang -> menyempit; memendek -> melebar.
  Rumus: scale.y = s, maka scale.x = scale.z = 1/sqrt(s).
- Poros squash di titik kontak (telapak kaki saat mendarat), bukan di
  tengah badan, supaya tidak melayang/tenggelam.
- Kecil saja untuk dialog (2-5%), besar hanya untuk beat komedi
  (skid, lompat, kaget). Berlebihan = norak.

## 4. Overlap: bagian badan tidak bergerak serentak
- Offset waktu antar-bagian: badan mulai f0, kepala +2f, lengan +4f,
  aksesori/ekor/jambul +6f. Serentak = kaku.
- Kepala telat dari badan; siku melambai, bukan bahu saja; lutut
  menekuk saat jalan/lompat; pinggul berputar berlawanan bahu saat
  jalan (counter-rotation) + badan naik-turun kecil (hip bob).
- Idle tidak diam: napas (dada naik-turun halus), kedip berkala,
  berat badan geser sedikit. Diam total = patung.

## 5. Jalan: kaki menapak, bukan meluncur
- Foot planting: kaki yang menyentuh tanah diam di tempat selama
  fase kontak; badan yang bergerak melewatinya. Kaki ikut geser =
  skating, gagal QC.
- Kecepatan badan harus cocok dengan panjang langkah x frekuensi
  langkah. Cek: tandai posisi kaki kontak di 3 frame berurutan,
  harus sama.
- Lutut menekuk saat kaki mengayun ke depan, lurus saat menahan berat.
- Lengan ayun berlawanan kaki sesisi.

## 6. Akting dialog: gaze, listen, ekspresi, lip-sync
- Yang bicara: mulut bergerak hanya saat dia bicara, gestur mengikuti
  tekanan kata, kepala angguk/miring kecil di kata penting.
- Yang mendengar tidak diam: tatapan ke pembicara (gaze), angguk
  kecil, alis naik, reaksi telat 2-4f setelah punchline. Ini yang
  bikin adegan hidup, bukan properti latar.
- Ekspresi berubah per beat (senang/kaget/bingung/netral), transisi
  3-5f, jangan ganti mendadak; asimetri kecil (satu alis) terasa
  manusia. Sudut mulut yang bergerak, bukan mulut di tengah saja.
- Lip-sync: tepat bila ada timing fonem dari VO; dari teks saja hanya
  pendekatan — jujur soal itu, jangan klaim sinkron penuh. Minimal
  amplitudo VO menggerakkan buka-tutup mulut per frame.
- Personalisasi gerak per tokoh: energi, ukuran gestur, tempo beda
  (Ujang lincah, Pak RT berat-tenang, Bu Tini hangat-sibuk). Semua
  tokoh bergerak sama = template.

## 7. Deterministik dan terencana (Three.js)
- Gerak = fungsi murni dari waktu t: evaluate(t) menghasilkan frame
  yang sama dalam urutan render apa pun. Tanpa random wall-clock.
  QC still harus sama dengan frame video final.
- Rencanakan gerak sekali di awal (timeline cue: siapa jalan/gestur/
  bicara/lihat siapa, kapan), lalu evaluasi per frame. Jangan
  mengarang gerak di tengah render.
- Urutan menang: pose manual (poseKeys/faceKeys) mengalahkan gerak
  prosedural, lalu blend balik halus — untuk koreksi titik tertentu
  tanpa membongkar sistem.
- Diagnostik sebelum render: tokoh menembus tokoh/meja, handover di
  luar jangkauan, label/subtitle tertutup, kepala/tangan kepotong
  tepi. Perbaiki dari pesan diagnostiknya, bukan tebak-tebakan.
- Objek berpindah tangan: penerima mulai bergerak sebelum pemberi
  melepas; kepemilikan objek ganti tepat sekali; tangan mencapai
  (reach + grasp), bukan objek melompat ke tangan.

## 8. Blender: blocking stepped, spline belakangan
- Blok pose kunci dulu dalam mode stepped (tanpa interpolasi): pose
  yang terbaca penonton, hold dan snap ditaruh sengaja.
- Spline (haluskan kurva) belakangan dan per bagian: badan dulu,
  lalu kepala/lengan, wajah terakhir. Spline semua sekaligus =
  gerak mengambang (floaty).
- Nilai dari kamera shot pada kecepatan asli (playblast), bukan
  scrub pelan. Ukur, jangan kira-kira: posisi per frame, spacing
  (jarak antar-frame), arc (lintasan tangan/kepala melengkung,
  bukan garis lurus), kontak kaki, framing.
- Wajah/lip-sync juga stepped dulu: ritme rahang, sudut mulut,
  bentuk dari pose library wajah bawah, aksen kecil, lidah terakhir,
  baru spline wajah.
- Gejala -> sebab: floaty = spline terlalu dini/spacing rata;
  kaku = pose kunci kurang/overlap nol; kaki meluncur = kontak
  tidak dikunci; pop = spacing loncat; chatter = key terlalu rapat
  tanpa hold.

## 9. Kamera dan properti
- Kamera mengikuti aksi: push-in saat beat penting, arc kecil antar-
  beat, follow saat jalan; napas kamera sangat tipis. Kamera
  diparkir = slideshow, gagal. Tapi kamera goyang = gagal juga.
- Close-up jaga jarak aman: kepala/tangan tidak kepotong tepi.
- Properti hanya yang ikut aksi atau menjelaskan tempat (spatula di
  tangan, gorengan terbang, asap wajan). Latar ramai diam = jelek.
  Maksimal tiga gerak latar jelas di 2 detik pertama, kecil, di sisi,
  tidak menutup tokoh/subtitle/papan.
- Papan/sign tidak tertutup dan tidak kepotong; tokoh dikenali
  tanpa label nama.

## 10. Gerbang QC sebelum kirim (wajib)
Revisi sampah jangan dikirim. Satu kandidat, QC sendiri dulu:
- [ ] Tangan/kaki dua segmen, siku/lutut benar-benar menekuk.
- [ ] Setiap aksi punya antisipasi + settle; tidak ada gerak linear
      pada karakter.
- [ ] Overlap terlihat: kepala/aksesori telat dari badan.
- [ ] Kaki kontak tidak meluncur; badan tidak melayang.
- [ ] Yang mendengar bereaksi (gaze/angguk/alis), mulut hanya
      pembicara yang bergerak.
- [ ] Idle bernapas + kedip; tidak ada tokoh patung.
- [ ] Properti tidak rame; yang ada ikut aksi.
- [ ] Kamera bergerak mengikuti aksi, kepala/tangan tidak kepotong,
      papan terbaca utuh.
- [ ] Playblast/preview ditonton kecepatan asli; beda dari versi
      kaku terlihat sekilas. Kalau tidak terlihat bedanya, belum
      selesai — jangan kirim, jangan klaim 3D/lentur.
- [ ] Laporan Selesai / Bukti / Masalah / Butuh keputusan Naura.
      Jangan klaim aman YPP/monetisasi sendiri.

## Catatan jujur
- Skill ini teknik, belum bukti hasil. Bukti hanya video yang lolos
  QC Naura; tes lentur 2026-12-29 belum terasa lentur menurut Naura,
  jadi standar di atas adalah target perbaikan, bukan klaim tercapai.
- Rigo masih alpha dan belum tersedia di npm (per README repo);
  jangan jadikan ketergantungan produksi sebelum terverifikasi jalan
  lokal. Ambil idenya (deterministik, foot planting, gaze/listen,
  diagnostik), bangun di set kita sendiri.

## 11. Literasi animasi modern (2026-12-29, banyak sumber, teknik saja)

Ditulis ulang dengan kata sendiri. Jangan menyalin karakter, cerita,
komposisi, aset, atau kode sumber mana pun.

### A. Prinsip gerak universal
- 12 prinsip (Thomas & Johnston, diringkas banyak sumber): squash &
  stretch, antisipasi, staging, pose-to-pose, follow-through/overlap,
  slow-in/out, arcs, secondary action, timing, exaggeration, solid
  drawing, appeal. Tanpa itu badan terasa kayu/robot.
- Timing = berapa frame aksi berlangsung; spacing = jarak gerak tiap
  frame. Timing menentukan berat; spacing menentukan rasa percepatan.
  Perbaiki timing/spacing dulu sebelum menambah detail/properti.
- Staging: satu ide terbaca dalam satu shot. Mata penonton harus tahu
  melihat ke mana dalam <1 detik. Shot ramai = ide hilang.
- Arcs: tangan/kepala/benda terbang mengikuti lengkung, bukan garis
  lurus kaku. Secondary action mendukung aksi utama, bukan menyaingi.

### B. Rig berlapis modern (Three.js/Blender)
Urutan evaluasi per frame yang sehat:
1. Pose dasar (keyframe/blend locomotion: idle-walk-run).
2. Wajah (morph target/blendshape: rahang, bibir, alis, kedip).
3. IK override terbatas (tangan meraih benda, kaki menapak tanah).
4. Prosedural terakhir (napas, head-bob, jambul/celemek/tas spring).
Lapisan akhir mengalahkan lapisan awal hanya pada tulang/saluran yang
dimilikinya. Prosedural sebelum IK menyebabkan tangan ditarik balik
frame berikutnya (jitter).
- Gerak dan badan dipisah: klip gerak bisa dipakai ulang antar-tokoh
  lewat retarget nama tulang kanonis, tapi tempo/energi tetap
  dipersonalisasi per tokoh agar tidak template.
- Idle bukan diam: napas, kedip, geser berat, tatapan berpindah.

### C. Lip-sync yang jujur
Tingkat kualitas, dari lemah ke kuat:
1. Loudness audio -> rahang buka-tutup (bibir tidak pernah menutup/
   membulat; terasa robot bila sendirian).
2. Aturan fonem -> viseme, diblend antar-bentuk (terbaca, masih kaku).
3. Viseme bertiming dari TTS/VO asli (baik, terikat layanan suara).
4. Kurva blendshape per frame (paling manusia: penutupan bibir,
   pembulatan, antisipasi bunyi berikutnya).
Praktik kita: minimal amplitudo VO asli per frame + penutupan bibir di
bunyi p/b/m + bentuk bulat di o/u + ease masuk/keluar 0,2-0,3 detik
agar mulut tidak snap. Jam mulut mengikuti jam audio, bukan jam render.
Interpolasi antar-frame kurva agar tidak stepping. Jangan klaim
sinkron penuh bila hanya dari teks.

### D. Blender: passes, bukan sekali jadi
1. Blocking stepped (Constant): pose kunci saja, cerita terbaca diam.
2. Blocking-plus/breakdown: pose perantara yang menentukan arc dan
   spacing, masih stepped sampai gerak terbaca.
3. Spline (Bezier): haluskan, lalu rebut kembali timing stepped di
   Graph Editor — perbaiki overshoot, tambah hold, rapatkan spacing
   agar berat kembali. Spline tanpa rebut timing = floaty.
4. Polish: overlap rambut/pakaian, jari, kedip/eye-dart, napas di
   hold, kontak tidak meluncur, hapus pop/twins satu frame sekali.
- Nilai playblast kecepatan asli dari kamera shot. Ukur spacing/arc/
  kontak, jangan mengira-ngira.
- Kurva padat/noisy dirapikan (decimate/smooth seperlunya); modifier
  siklus tidak ikut ekspor, harus di-bake bila dipakai.

### E. Kamera & format pendek modern (9:16)
- 0-2 detik: gerak belum selesai (tangan meraih, tokoh mid-stride,
  benda jatuh) + kontras tokoh-latar jelas. Frame diam = di-skip.
- Satu sudut kamera per kalimat/beat; potongan 2,5-5 detik, hard cut
  untuk punchline, whip/zoom hanya sebagai tanda baca, bukan hiasan.
  Pattern interrupt: ganti ukuran shot (wide -> close) saat beat baru.
- Komposisi aman ponsel: subjek di tengah ~60% lebar dan ~55% tinggi;
  atas ~12% dan bawah ~20% jangan taruh makna (UI platform/caption).
  Detail tipis hilang di layar kecil + kompresi — siluet besar menang.
- Konsistensi antar-potongan: kostum, geometri set, cahaya, properti
  sama dari hook sampai twist (keunggulan scene 3D deterministik atas
  gambar generate yang berubah tiap frame).
- Caption kata-per-kata besar terbaca tanpa suara; teks pembuka maks
  3-5 kata satu ide. VO cepat tegas, tapi jangan pitch-shift tokoh.

### F. Gaya visual modern yang bersih (bukan jadul)
- Rounded/chibi: siluet besar terbaca, kepala besar, anggota tubuh
  tebal, ekspresi besar. Proporsi adalah keputusan siluet, bukan
  detail permukaan.
- Cel/toon shading: cahaya dikuantisasi jadi 2-3 blok warna tegas +
  outline tipis di siluet/tepi utama. Palet tiap wilayah 2-3 nada.
  Detail permukaan berlebihan merusak rasa flat — turunkan tekstur ke
  tingkat abstraksi yang sama dengan bentuknya.
- Properti sedikit tapi bersih dan ikut aksi; latar jauh blur tipis,
  tokoh tetap fokus; bayangan kontak mengikat tokoh ke tanah.
- Warna hangat terkendali 60-30-10, cahaya lembut satu arah jelas,
  rim tipis untuk pisah dari latar. Saturasi norak = jadul/murahan.
- Diorama/isometrik untuk explainer: kamera tinggi lega, detail kecil
  padat hanya di sekitar fokus, ruang kosong disengaja untuk napas.

### G. Peta gejala -> perbaikan (QC cepat)
- Kaku/robot: overlap nol, gerak linear, semua bagian serentak.
  -> offset +2/+4/+6 frame, easing, antisipasi-settle.
- Floaty/melayang: spline terlalu dini, spacing rata, tanpa hold.
  -> rebut timing, tambah hold, squash di kontak.
- Meluncur/skating: kaki kontak ikut geser. -> foot planting/IK pin.
- Pop/loncat: spacing melonjak, mulut snap. -> breakdown perantara,
  ease masuk/keluar wajah.
- Rame tapi jelek: properti diam bersaing dengan tokoh. -> hapus
  sampai tinggal yang ikut aksi; staging satu ide.
- Datar/2,5D: kamera tidak berparalaks, lapisan ditumpuk. -> orbit/
  dolly kecil membuktikan volume, kontak bayangan, arc gerak.
- Template: semua tokoh tempo/energi sama, cetakan shot sama lawan
  5 video terakhir. -> personalisasi gerak, ubah >=3 elemen paket.

### Sumber literasi putaran ini (teknik saja)
- 12 prinsip: https://charmotion.app/guides/12-principles-of-animation ;
  https://www.pluralsight.com/resources/blog/software-development/understanding-12-principles-animation ;
  https://www.mimiccartoon.com/post/12-principles-of-animation ;
  https://cgiacademyhub.com/blog/easy-explanation-of-animation-principles-for-beginners
- Rig berlapis Three.js: https://www.masterallarts.com/learn/threejs-from-zero/s3-10-full-character-rig/ ;
  retarget klip: https://three.ws/tutorials/animate-your-avatar
- Lip-sync Three.js: https://abratabia.com/ai-talking-characters/lip-sync-in-threejs.php ;
  https://lobbyface.com/articles/lip-sync-threejs
- Blender passes: https://anim.works/blocking-spline-polish-animation-passes/ ;
  https://www.skillopedia.ai/skills/blender-animation-shinyobjectz
- Format pendek/kamera: https://domer.io/blog/beyond-the-thumbnail-motion-design-for-engagement ;
  https://domer.io/blog/engaging-short-video-transitions-effects ;
  https://ourcodeworld.com/articles/read/6476/how-creators-build-in-this-town-and-in-this-world-3d-story-shorts-without-blender-2026-workflow-breakdown
- Cel-shading: https://jurnal.umk.ac.id/index.php/simet/article/download/752/727 ;
  https://figmee.com/en/wiki/understanding-celshading-bringing-the-anime-look-from-2d-art-to-3d-figures
