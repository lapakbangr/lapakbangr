# Domotion Rasa Nyata — naik kelas visual Three.js

Target: rasa tampak nyata sekelas frame Blender/Domotion, bukan meniru topik/asetnya, bukan Three.js mainan plastik. Blender hanya aset, Three.js jalur gerak/final ringan, Remotion kemasan teks/subtitle/VO. Tidak balik Cycles final tanpa keputusan Naura.

## 8 skill wajib + cara buktikan
1. **Art direction** — palet tenang/dewasa, desaturasi material warisan (saturasi ±55%), satu aksen (mis. mobil merah redup), langit pucat bergradasi, kabut menyatu horizon. Tolak: biru norak, warna permen.
2. **Material/tekstur nyata** — beton/aspal/kontainer/lambung diberi bump noise halus + roughness beda per bahan (beton 0,8; aspal 0,95; kontainer satin 0,5; lambung kilau basah 0,35; kaca 0,08; kabel slate gelap metalik). Environment PMREM secukupnya (envMapIntensity 0,3–0,8), jangan plastik mengkilat rata.
3. **Cahaya/bayangan** — hemisphere lembut + matahari hangat, shadow PCFSoft radius besar, fog tipis untuk kedalaman, exposure ACES ±0,95. Bayangan harus jatuh di air/dek.
4. **Air hidup** — pantulan planar nyata (Reflector) di bawah overlay air transparan bergradasi kedalaman + normal riak frekuensi rendah bergerak; buih/wake tekstur alpha lembut (radial/streak), bukan plane kotak, bukan bintik sparkle, bukan garis putih komik.
5. **Kamera/gerak** — rig kamera diinterpolasi antar-frame (bukan floor per frame), easing halus, parallax foreground seperlunya (tanpa cone/pelampung norak), kapal/mobil mulus sejak detik pertama, komposisi lega satu fokus.
6. **Finishing** — render supersample (720×1280 → 540×960 lanczos) untuk anti-alias kabel, koreksi warna ffmpeg ringan (saturasi/kontras/vignette tipis), motion blur hanya bila tidak ghosting.
7. **Editing/suara** — hook bergerak detik pertama, sebab-akibat antar-shot, SFX/VO menyatu di Remotion (tahap kemasan, bukan preview bisu).
8. **QC diri sebelum kirim** — bandingkan frame dengan patokan Blender/Domotion. Cek: warna norak? air hidup? kapal sendat? awan aneh/kapas? foreground cone? buih kotak? Satu saja gagal = perbaiki internal, jangan minta Naura/Wiwi review. Naura bukan tempat uji revisi sampah; target enak dilihat skala YouTube + layak portofolio, bukan sekadar lebih bagus dari revisi lalu.

## Bukti standar
Satu frame Three.js mendekati rasa Blender + preview gerak 8 detik + estimasi waktu render disebut jujur.
