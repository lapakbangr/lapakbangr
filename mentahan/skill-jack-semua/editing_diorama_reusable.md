# Editing Diorama Reusable

Teknik editing untuk diorama 3D cel-shaded channel Naura. Struktur/teknik saja —
jangan salin aset, komposisi persis, topik khas, atau identitas kreator referensi.

## Prinsip
- Hook visual <1 detik: subjek besar sudah bergerak + paradoks/angka muncul,
  jangan tunggu VO selesai. Cover bersih, terbaca tanpa suara.
- Satu segmen = satu pertanyaan; visual mulai menjawab sebelum narasi selesai.
- Potongan mengikuti sebab-akibat, napas, dan tekanan kata — bukan durasi tetap.
- Satu warna aksen menunjuk mekanisme kunci; objek lain tidak berteriak.
- Foreground/middle/background hidup tapi tidak tabrakan; foreground besar
  (awan, pohon, kendaraan lewat) dipakai sebagai wipe alami antaradegan.
- Mekanisme tersembunyi dibuka cutaway/x-ray/partikel berwarna.
- Angka konkret menutup segmen; ending membalik premis hook, nyambung ke awal (loop Shorts).

## Kamera & gerak
- Push-in/pull-out/pan/dolly/orbit pendek selalu punya alasan cerita:
  ikuti satu kendaraan (detail) → naik/pull-out perlihatkan sistem (skala besar).
- Ease-in/ease-out, overshoot ringan, anticipation (mundur kecil sebelum melesat),
  follow-through (benda berhenti bergoyang kecil). Dilarang gerak linear robot.
- Benda raksasa bergerak lambat berbobot; keramaian loop kecil serentak.
- Match cut: bentuk, arah gerak, warna aksen, atau bunyi yang sama.
- Objek masuk/keluar frame menyambung adegan; perubahan skala detail↔sistem.

## Teks, cahaya, bunyi
- Teks/angka muncul mengikuti VO (pop + overshoot kecil), bukan menempel diam.
- Lighting bayangan lembut, subjek terbaca di layar HP, outline hitam tipis.
- Sound design di bawah VO: whoosh pendek saat wipe, klik palang, rem, klakson jauh,
  ayam/angin latar, hening singkat sebelum kejutan. Bunyi memicu transisi.
- Mute test wajib: perubahan sistem paham walau suara mati.

## QC sebelum render penuh
- Preview 3 frame (hook, sistem, punchline) untuk QC Wiwi dulu.
- Tidak ada frame kosong, tabrakan, tanda terpotong, subjek tenggelam.
- Bukti video tiap latihan + sebelum/sesudah bila membandingkan.
- Keputusan aman upload di Wiwi; laporan format Selesai/Bukti/Teknik/Masalah/Butuh keputusan.

## Latihan tercatat
- Braess Paradox 10 dtk vertikal+horizontal (preview 3 frame):
  `~/workspace/proactivity/braess-editing/` — hook antrean+palang pintas,
  kamera ikuti mobil hero lalu naik ke diamond sistem, shortcut oranye dibuka,
  kendaraan berpindah, antrean memburuk, badge 20→35 menit.
- Braess v2 diorama 3D (2026-12-28): versi flat PIL diganti Three.js cel-shaded
  isometrik tinggi, slab melayang, fasad bertekstur papan/jendela/AC/poster,
  landmark masjid/kolam/menara air/halte, kendaraan 3D bervariasi, wipe awan
  foreground, chevron pintas bergerak. Scene `braess-diorama.html`,
  render `render-diorama.mjs` di folder yang sama. Pelajaran QC: kamera terlalu
  rendah = jalan tenggelam ketutup bangunan; naikkan elevasi, lebarkan jalan,
  rendahkan bangunan dekat jalan, toren jangan hitam besar.
- Braess v3 bentuk halus membulat (2026-12-28): jangan hanya menaikkan
  segmen — bulatkan siluetnya. Semua box jadi RoundedBoxGeometry radius
  proporsional, badan bangunan + tiang sudut + lis atap + bubungan kapsul,
  kendaraan ban torus/bemper bulat, tajuk pohon bola kecil berlapis, daun
  palem kapsul pipih, orang kapsul, bibir slab pipa + bola sudut, underside
  pulau elips segmen tinggi, aspal membulat + trotoar pipa, fasad/papan
  roundRect, bayangan kontak radial, gradasi toon 6 tingkat, supersample
  pixelRatio. Pelajaran QC: zebra cross terlalu dekat simpul bertumpuk jadi
  serpihan putih — geser menjauh dan kecilkan; papan sistem (MULAI/TUJUAN)
  cek tidak kepotong di vertikal sebelum render penuh; render video
  supersample 1,25 cukup, stills 1,4.

## Kamera, transisi, warna — resep baku (dimatangkan 2026-12-28)
Detail penuh di skill `diorama_3d_hidup`. Yang mengikat di sini:
- Resep 8 detik: hook dekat 0–2 dtk → mundur+orbit 15–30° membuka sistem
  2–4,5 dtk → turun/geser mengikuti mekanisme 4,5–6,5 dtk → push halus ke
  label/angka akhir 6,5–8 dtk. Easing smootherstep/easeInOutCubic,
  lookAt dihaluskan lerp 0,08–0,15, target pindah antar titik cerita.
- 24 fps murni render asli; interpolasi ffmpeg dilarang (ghosting saat
  kamera mundur, terbukti tes sumur).
- Empat transisi baku: foreground wipe 0,4–0,8 dtk searah kamera, match cut
  bentuk/arah/warna, perubahan skala detail↔sistem + cutaway, objek
  penghubung/hero konsisten. Arah layar tidak berbalik tanpa alasan.
- Angka/label di akhir segmen, bukan dari awal; pop + overshoot 2–4%.
- Warna 60-30-10, satu aksen mekanisme, value berjenjang depan gelap
  belakang pudar; cek thumbnail kecil subjek tetap paling menonjol.
- Latihan wajib per teknik (orbit bedah, wipe+match, skala, palet) 5–10 dtk
  bukti video sebelum kandidat episode; teknik lolos QC Wiwi masuk library ini.
- Latihan kamera/transisi Warung Bu Sari 8 dtk (2026-12-28):
  `~/workspace/proactivity/latihan-kamera-transisi/` — keyframe kamera
  cubic ease: hook dekat papan/counter (anticipation) -> pull-out+orbit
  ungkap sistem -> motor foreground wipe (skala 1,65, jalur depan) ->
  push-in detail counter ikut anak -> orbit balik -> settle wide overshoot.
  Pelajaran QC: wipe foreground harus besar/dekat kamera, bukan kendaraan
  kecil di jalan belakang; target kamera naikkan agar bawah frame terisi
  jalan, bukan kosong peach. Preview 6 beat still sebelum render video.
- Latihan Warung Bu Sari Blender (2026-12-28): basis Blender Eevee+Freestyle,
  `~/workspace/proactivity/latihan-warung-blender/` — pelajaran: warna material
  Principled harus sRGB→linear (pangkat 2,2) atau pucat; wipe motor foreground
  di jalan y=-2,55 skala 1,18 (terlalu jauh/bawah frame = tak terlihat, terlalu
  besar = menelan frame); papan nama lebar 3,05 agar utuh di vertikal lensa 46;
  render 720×1280 samples 4 + freestyle ±7 dtk/frame, 2 potongan paralel.
