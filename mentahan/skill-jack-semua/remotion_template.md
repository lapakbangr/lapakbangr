# Remotion Template

- Use Remotion as the finishing template layer: subtitle box, coloured name labels, watermark, punchline pill, and BERSAMBUNG ending card over clean Three.js or Blender backgrounds. Never bake subtitles or watermarks into the background render.

- One template, two compositions: vertical 720x1280 and horizontal 1280x720, both 30fps, with consistent text sizes across formats. Episode duration is a prop, never hard-coded from the demo.

- Template props carry the episode: backgroundVideo or backgroundImage, audioSrc, cues (start, end, who, text), and endingStart. A new episode changes props only; template code changes only when the format itself changes.

- Name label colours are locked per character and match the scene identity (for example Ujang green, Pak RT maroon-red, Bu Tini orange). Labels never collide, never leave frame, and subtitle boxes hug sentence length inside the Shorts safe area.

- Backgrounds must be clean renders at the target aspect ratio. A cropped still from another format (zoomed faces, baked subtitles, double watermark) is a QC failure, not a shortcut.

- QC every template change with rendered stills in both formats: subtitle state and ending state, text readable at phone size, no double overlay, label borders matching character colours.

- Keep the component, compositions, example assets, and a README with usage and render commands together in the remotion-studio project so the template survives between episodes.

- The template passing QC is not episode approval. Never produce or upload an episode before the idea passes manager QC, and never claim safety from an AI disclosure alone.

## Checklist detail
- [ ] Komposisi vertikal 720x1280 + horizontal 1280x720 30fps; ukuran teks konsisten dua format, area aman Shorts dicek.
- [ ] Props: backgroundVideo/Image bersih, audioSrc, cues[{start,end,who,text}], endingStart; warna label terkunci per tokoh.
- [ ] Subtitle box mengikuti panjang kalimat, watermark pill kiri-atas, BERSAMBUNG bersih tanpa kapsul besar.
- [ ] QC still render kedua format sebelum dipakai; overlay tidak dobel dengan latar.
## Contoh
`KampungTemplateVertikal/Horizontal` di remotion-studio; latar contoh still harus diganti render bersih per aspek untuk episode nyata.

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
