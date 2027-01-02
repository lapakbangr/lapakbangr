# Three.js Animasi Karakter

- Use Three.js for fast, deterministic episode animation on the reusable kampung set: character walks, gestures, expressions, mouth movement, camera pan/follow, and background life. Blender is the detail master; Three.js is where episodes move.

- Keep the scene a single reusable module with a stable API: named views (wide, pos ronda, warung, house, close), time-of-day modes (siang, sore, malam), a deterministic setTime(t) idle-life function, subtitle setter, and expression setter. Episodes script cues on top; the set itself stops changing once it passes QC.

- Animate deterministically from time t, never from wall-clock randomness. The same t must render the same frame so renders are reproducible and QC stills match the final video.

- Characters keep locked silhouettes and thick limbs. Walk cycles swing arms and legs visibly; gestures (wave, point, shrug) read at phone size; expressions change per beat (senang, kaget, bingung, netral); the mouth moves only while that character speaks.

- Background life is reusable and must not steal focus: walking residents, a slow motorbike, chicken and cat crossing, warung steam, swaying laundry/trees/flag, drifting clouds. Keep foreground passers small and at the sides so they never cover main characters, subtitles, or labels. Show at least three clear background motions in the first two seconds.

- Camera moves like the proven episode formula: smooth pan, follow, and dolly between beats, never static slideshow cuts and never shaky handheld. Pull the vertical camera back until signs, edge characters, and the shopkeeper are never cropped.

- Name labels stay small, offset outward, at different heights, clamped inside frame, collision-free in close-ups. Subtitle boxes hug sentence length and sit inside the Shorts safe area; verify with a safe-area overlay view.

- Render both 720x1280 vertical and 1280x720 horizontal from the same scene and cues. Check both formats visually before reporting done; a scene that only works vertical is not finished.

- Deliver proof every revision: before-after comparison in one frame, a 9-second vertical motion sample, a 9-second horizontal motion sample, and a list of changes actually visible. If the difference is not obvious at a glance, it is not done.

- Never produce an episode before the idea passes manager QC, and never claim a video is safe only because an AI disclosure exists.

## Checklist detail
- [ ] API reusable: setView/setMode/setTime(t) deterministik, setSub, setExpr, mulut hanya saat tokohnya bicara.
- [ ] Gerak jalan kaki/tangan ayun, pan-follow kamera, gestur+ekspresi berubah; kehidupan latar reusable tidak mencuri fokus dialog.
- [ ] Label anti-tabrakan + clamp tepi frame; papan auto-fit terbaca utuh.
- [ ] Bukti gerak 9 detik vertikal + horizontal tiap revisi besar; QC frame sebelum lapor selesai.
## Contoh
Set kampung hidup: warga, Bu Tini+asap, ayam/kucing, motor pelan, jemuran/bendera/awan — diperkecil/digeser ke sisi agar tidak menutupi tokoh.

## Standar QC Wiwi (wajib)
- Wiwi = kepala manager/QC final. Ide lolos QC Wiwi dulu sebelum produksi; QC final sebelum upload di Wiwi. Eksekusi tidak memutuskan aman sendiri; risiko dilaporkan ke Naura untuk diteruskan ke Wiwi.
- Tiga lapisan tidak boleh kosong: depan tokoh utama jelas, tengah jalan/warung/pos ronda terasa dipakai, belakang rumah padat terasa dihuni. Satu lapisan kosong = belum lolos.
- Bukti wajib: perbandingan sebelum–sesudah satu frame, contoh gerak vertikal 9 detik, horizontal 9 detik, daftar perubahan yang benar-benar terlihat. Jangan bilang selesai kalau bedanya tidak terlihat oleh Naura.
- Jangan bilang aman YPP hanya karena disclosure AI ada. Pola antarvideo empat channel tidak boleh kembar.
- Laporan: Selesai / Bukti-link / Masalah / Butuh keputusan Naura.

## Pelajaran referensi maz.annaz (struktur saja, jangan tiru karya)
- Satu subjek utama dipertahankan sepanjang video; lingkungan/ujiannya yang berubah ekstrem (mis. warung tetap, tempatnya yang berganti-ganti mustahil) — hook dari kontras itu, bukan ganti subjek tiap adegan.
- Detail padat: papan terbaca, harga, rak, tabung gas, bendera — detail kecil yang spesifik Indonesia membuat set terasa nyata. Tema boleh beda tiap hari, identitas subjek tetap.
- Penutup manusiawi: setelah uji ekstrem, alasan emosional sederhana yang menutup cerita.
- Model bisnisnya: skill.md sendiri yang matang + jual jasa animasi, bukan jual skill. Skill dimatangkan dari produksi nyata, bukan ditulis sekali jadi.
- Dilarang meniru karakter, judul, naskah, atau adegan persisnya; ambil struktur/detail saja.

## Rig lentur anti-kaku (tes 2026-12-29)
- Tangan/kaki WAJIB dua segmen: bahu->siku->tangan, pinggul->lutut->betis. Satu batang = kaku, gagal QC.
- Squash & stretch badan (scale y + xz kebalikan) di setiap beat: jongkok antisipasi, melesat stretch, mendarat/skid squash.
- Follow-through telat dari badan: jambul, tas selempang (grup berporos atas), peci memantul, celemek bergoyang, kepala telat 0,5-0,9 rad fase dari badan.
- Overlapping: siku melambai (bukan bahu saja), lutut menekuk saat jalan/lompat, badan miring + putar pinggul saat lari.
- Properti ikut aksi: spatula di tangan, gorengan terbang busur parabola+putaran mendarat di contong, gelembung minyak, asap, debu skid, jemuran/bendera/umbul hembusan angin finale.
- Kamera dolly+arc antar-beat mengikuti aksi (tracking lari, push lambai, geser warung saat lempar, pull wide finale), napas kamera tipis, FOV berubah halus. Kamera diparkir = gagal.
- Bukti: tes-lentur-8detik (scene-lentur.html + koreografi-lentur.js) di proactivity/hari-ini-kampung-threejs.
