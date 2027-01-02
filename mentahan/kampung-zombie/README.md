# Contact sheet 4x3 — zombie kentongan (12 panel)

12 panel vertikal 9:16, masing-masing **360x640**, sheet gabungan **1440x1920**.
Blender 5.2.6 Eevee, nol generate, **tanpa subtitle, tanpa audio, bukan render video**.
Nomor kuning di pojok panel hanya penanda urutan cek, bukan subtitle.

Kualitas dipertahankan dari close-up terakhir: tekstur prosedural pos ronda
(kayu serat, genteng grid, aspal voronoi, tembok noise), Shade Smooth
(Auto Smooth 40°) di kepala/badan/lengan, soft contact shadow gradasi radial,
lighting hangat pos ronda + warung, AgX, Ambient Occlusion, kabut kedalaman
tipis, rim light, wajah 2D 1024px (panik/kaget/senyum/bingung), poni
hitam-putih dirapikan (helai pendek berjarak, bersih di atas kacamata),
tanpa pink pipi. Kamera 3/4 agak miring + depth of field tipis (f/2.8–5.6)
di tiap panel.

## Isi panel
1. Wide 3/4 kampung malam ramai, lampu menyala (Syauqi, Pak RT, Bu Febby, warga).
2. Gerbang belakang malam, zombie bermata menyala muncul.
3. Close-up 3/4 Syauqi pegang kentongan, tongkat nempel tangan kanan;
   kentongan gantung di tiang pos ronda disembunyikan.
4. Over-the-shoulder garis kapur: zombie berhenti di seberang garis,
   1 zombie angkat tangan garuk kepala.
5. Close-up kentongan retak + kaleng kerupuk kosong (tutup terlepas, remah).
6. Zombie memegang perut menghadap Warung Bu Febby.
7. Depan Warung Bu Febby terang: Bu Febby buka toples kerupuk (tutup terangkat).
8. Zombie antre rapi depan warung, Pak RT bengong di samping.
9. Gang sempit berjemuran: zombie keluar dengan celana Pak RT di kepala.
10. Subuh biru muda: zombie tua melambai di gerbang pohon kamboja.
11. Syauqi menunduk kaget sandal kirinya hilang (kaki telanjang);
    Bu Febby memegang sandal merah.
12. Wide subuh ceria: Syauqi, Pak RT, Bu Febby depan pos ronda,
    kentongan baru berpita merah tergantung.

## File
- `contact-sheet-4x3.jpg` — sheet final ringan buat HP (1440x1920)
- `contact-sheet-4x3.png` — sheet final asli
- `panel/panel-01.png` … `panel-12.png` — panel asli 360x640
- `buat_contact_sheet_12.py` — script scene + 12 panel
  (`-- preview` = 180x320 cepat; `-- 3 7` = panel tertentu saja)
- `wajah-*.png` — tekstur wajah Syauqi

Render ulang: `xvfb-run -a ~/blender-5.2.6-linux-x64/blender -b --python buat_contact_sheet_12.py`
(jangan paralel 3 jalur: sempat OOM, panel sisanya dirender satu jalur).

## QC sendiri
Beberapa putaran preview sebelum final: kamera panel 2/10 sempat di dalam
badan warung, gang sempat tertutup rumah yang tumpang tindih, kabut
dikecilkan, sandal panel 11 digeser sampai terbaca, Bu Febby panel 7 dan
kentongan baru panel 12 digeser sampai kelihatan.

Catatan jujur:
- Panel 3 badan Syauqi sebagian kena bayangan atap pos ronda jadi pink-nya
  lebih gelap; wajah, kentongan, dan papan POS RONDA terbaca.
- Panel 9 gang memang gelap; mata zombie menyala dan celana di kepala
  terbaca, jemuran di atasnya jelas.
- Panel 4 Syauqi foreground OTS sebagian besar di luar frame kiri;
  garis kapur + zombie berhenti + garuk kepala yang jadi fokus.
- File `.blend` tidak tersimpan (proses paralel kena OOM sebelum simpan);
  scene bisa dibangun ulang persis dari script.
- Belum animasi, belum VO/subtitle, belum QC Wiwi/Mega-chan, belum upload.
  Render video penuh menunggu keputusan Bang R.

## Perbaikan panel 3, 5, 6, 7, 9, 11 (2027-01-02)
- Panel 3: Syauqi digeser keluar bayangan atap pos ronda, kamera lebih dekat,
  cahaya kunci diarahkan ke tokoh (tidak ketutup bangunan); wajah panik,
  kentongan dipegang, dan papan POS RONDA terbaca.
- Panel 5: kentongan retak + kaleng kerupuk dimajukan ke foreground, retakan
  diperlebar + serpih kayu terang, label KERUPUK menghadap kamera, Syauqi
  menunduk di belakang.
- Panel 6: zombie pegang perut diputar 3/4 menghadap kamera/warung (tidak
  membelakangi kamera lagi), warung Bu Febby di latar kiri.
- Panel 7: tokoh penghalang foreground dibuang, Bu Febby digeser agar toples
  kerupuk + tutup terangkat dan papan warung terbaca, exposure dinaikkan.
- Panel 9: zombie dimajukan keluar dari bawah jemuran, celana Pak RT dibuat
  coklat terang dengan kaki celana menjuntai di sisi kepala, gang diterangkan.
- Panel 11: kamera ditarik mundur, sandal merah diperkecil dan diposisikan
  di tangan Bu Febby (tidak seperti papan), kaki kiri Syauqi terangkat.
- Panel lama sebelum perbaikan disimpan di `panel/sebelum-perbaikan/`.
- Contact sheet 4x3 dirakit ulang dari 12 panel final 360x640.
- Catatan jujur: panel 7 dinding warteg masih masuk tepi kiri frame dan
  papan warung terpotong huruf awalnya; panel 6 Syauqi di luar frame kanan.
  Belum animasi/gerak kamera, belum QC Wiwi/Mega-chan, belum upload.
