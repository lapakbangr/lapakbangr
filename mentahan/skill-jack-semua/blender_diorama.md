# Blender Diorama

- Use Blender for the detailed, reusable set and hero props; use Three.js for fast episode motion and Remotion for subtitles/templates. Do not rebuild the same set in all three: Blender is the detail master, exported stills/clips feed the other two.

- Build one reusable kampung set, not per-episode scenes: pos ronda, warung, rumah Pak RT, concrete road, gate, layered background houses. Follow the density standard in the diorama_kampung_padat skill: three filled layers, no blank house, warung and pos ronda visibly in use.

- Model with simple, readable shapes and flat stylized materials. Detail comes from many small lived-in props (kerupuk jars, coffee sachets, gallon, gas canister, kentongan, roster board, laundry, sandals, parked motorbike), not from high-poly geometry or photoreal textures.

- Use only licence-checked assets. Prefer CC0 libraries (e.g. Kenney) and record the licence per asset in the set README. Never use ripped game assets, real brand logos, or another creator's models.

- Keep characters original with locked silhouettes: hair shape, outfit colours with one large motif, signature prop, footwear, body build. Thicken arms and legs; stick limbs fail QC.

- Set up named cameras for every view (wide, warung, pos ronda, house, close) in both 720x1280 vertical and 1280x720 horizontal. Pull the vertical camera back until signs and edge characters are never cropped.

- Light for readability at phone size: bright stylized daylight as default, with sore/malam variants as separate lighting rigs, never a dim murky grade. Shadows must ground objects without hiding detail.

- Render clean backgrounds without baked subtitles, labels, or watermarks. Subtitles, name labels, watermark, and ending card are added later in Remotion so text can change without re-rendering.

- Save the .blend, a Python build script that can regenerate the set, QC stills per view and format, and a README listing assets, licences, cameras, and render commands. A set that only exists as a rendered video is not reusable.

- Before reporting done, render QC stills and actually look at them: signs fully readable, no empty layer, no blank wall or floor plane, characters identifiable with labels hidden. Deliver a before-after comparison and motion samples when revising.

- Never produce an episode from the set before the idea passes manager QC. The set passing QC is not episode approval.

## Checklist detail
- [ ] Set master reusable: pos ronda, warung, rumah Pak RT, jalan cor, gapura — tiga lapisan terisi, rumah terasa dihuni (gorden, teras, pot, jemuran, sandal, motor parkir).
- [ ] Aset berlisensi jelas (CC0/CC-BY dicatat), siluet karakter terkunci, lengan/kaki tebal bukan tongkat.
- [ ] Kamera bernama vertikal 720x1280 + horizontal 1280x720, papan tidak terpotong/tertutup.
- [ ] Render latar bersih untuk Remotion + QC stills sebelum verdict; beda sebelum–sesudah harus terlihat.
## Contoh
Diorama kampung padat: warung berisi rak/toples/sachet/galon/bangku/pembeli; pos ronda kentongan/jadwal/gelas kopi/warga duduk.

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
