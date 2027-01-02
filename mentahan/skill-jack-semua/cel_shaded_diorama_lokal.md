# Cel-Shaded Diorama Lokal — Aturan Wajib Referensi maz.annaz

Aturan wajib proyek referensi "maz.annaz" (Bercerita dalam 3D), dikunci Rebhi 2026-12-28. Ambil struktur dan standar visualnya saja — jangan tiru karya, karakter, komposisi, teks papan, naskah, atau topik persis kreator mana pun. Referensi hanya menetapkan standar detail dan kejelasan.

## 1. Gaya visual (LOCKED — jangan diubah)

- Render 3D Blender gaya cel-shaded / toon shading. Bukan realistis gelap, bukan flat 2D.
- Garis tepi hitam tipis di semua objek utama: Freestyle, Grease Pencil, atau Inverted Hull outline. Pilih satu cara per proyek dan konsisten.
- Warna cerah, bersih, hangat: biru langit, kuning, oranye bata, hijau segar sebagai palet dasar. Hindari palet kusam/gelap untuk lane ini.
- Sudut kamera dominan isometrik / agak tinggi, supaya bentuk objek langsung jelas dalam sekali lihat.
- Frame pembuka (cover) BERSIH tanpa tumpukan teks. Gambarnya harus langsung bikin penasaran dalam 0–2 detik tanpa suara (mute-test hook).
- Detail kecil padat di tiap frame: tidak ada area kosong besar. Tiap permukaan bercerita kecil (isi rak, papan harga, kabel, jemuran, kendaraan parkir), tapi subjek utama tetap paling jelas.
- Satu subjek utama dipertahankan sepanjang video; lingkungan yang berubah/uji ekstrem di sekitarnya, bukan subjeknya yang berganti-ganti.

## 2. Formula topik (100% lokal Indonesia)

- Pilih objek/tempat yang dilihat orang Indonesia tiap hari. Contoh gaya (bukan untuk ditiru persis): warung 24 jam, stadion, rel kereta, kubah masjid, mesin X-ray bandara.
- Beri 1 visual perbandingan/metafora yang bikin berhenti scroll, misalnya stadion diumpamakan mangkok mie raksasa. Satu metafora kuat, bukan banyak metafora lemah.
- Alur cepat, padat, tanpa intro basa-basi: hook visual di 0–2 detik, inti fakta/uji, penutup manusiawi atau pertanyaan komentar.
- Fakta harus terverifikasi dan sumber dicantumkan di deskripsi. Jangan mengarang "kisah nyata".
- Tiap episode beda tema/objek, tapi gaya visual dan identitas channel tetap: penonton mengenali channel dari gaya, bukan dari template yang kembar persis.

## 3. Produksi

- Pipeline: Blender untuk aset/set cel-shaded + outline, Three.js untuk gerak kamera/kehidupan latar bila perlu, Remotion untuk subtitle/template ekspor vertikal dan horizontal.
- Ide lolos QC Wiwi dulu sebelum produksi episode. Keputusan aman/revisi/jangan upload ada di Wiwi; Wowo eksekusi dan melaporkan risiko, tidak memutuskan aman YPP sendiri.
- Nol generation sebagai default: aset lokal, suara tokoh tetap tanpa pitch-shift, subtitle sinkron terukur.
- Bukti wajib sebelum bilang selesai: perbandingan sebelum–sesudah satu gambar, contoh gerak vertikal 9 detik, contoh gerak horizontal 9 detik, QC still dilihat mata sendiri.
- Jangan bilang selesai kalau bedanya tidak terlihat oleh Naura. Kalau ada bagian yang tidak bisa dikerjakan, laporkan bagian itu dan alasannya; jangan diam-diam mengganti arah.

## 4. Checklist QC

- [ ] Cel-shaded/toon, outline hitam tipis konsisten, bukan realistis gelap/flat 2D
- [ ] Warna cerah bersih hangat, kamera isometrik/agak tinggi
- [ ] Cover bersih tanpa tumpukan teks, penasaran dalam 0–2 detik tanpa suara
- [ ] Objek lokal Indonesia sehari-hari + tepat 1 metafora visual kuat
- [ ] Alur cepat padat tanpa intro basa-basi
- [ ] Detail kecil padat, tidak ada area kosong, subjek utama tetap jelas
- [ ] Struktur saja dari referensi — tidak meniru karya/karakter/komposisi/naskah orang
- [ ] Fakta terverifikasi, sumber siap di deskripsi, label AI/ILUSTRASI sesuai lane

## 5. Bedah struktur Warung Madura (struktur saja, jangan tiru karya)

Pola struktur dari referensi, dipakai untuk topik lokal kita sendiri dengan aset, papan, dan naskah orisinal:

- **Satu aset hero + maskot konsisten:** satu bangunan/objek hero dipertahankan utuh sepanjang video, plus maskot kecil yang selalu sama. Penonton mengenali hero dalam sekali lihat; yang berubah bukan heronya.
- **Lingkungan dan papan berubah:** latar, cuaca, dan papan/angka di hero menyesuaikan tiap adegan (misalnya jam buka berubah mengikuti tempat uji), jadi perubahan terbaca tanpa penjelasan panjang.
- **Tangga eskalasi:** uji naik bertahap dari biasa → ekstrem → paling ekstrem. Tiap anak tangga satu lompatan jelas, bukan acak; penonton menunggu anak tangga berikutnya.
- **Hero hangat, latar ekstrem:** hero tetap terang/hangat dan utuh sementara latar makin dingin/gelap/asing. Kontras ini yang membuat hero terasa "tidak mau kalah" tanpa dialog.
- **Gerak latar loop kecil, satu punchline per adegan:** tiap adegan cukup satu gerak latar berulang kecil (lampu, asap, kendaraan lewat) dan tepat satu punchline visual/fakta. Jangan menumpuk dua lelucon dalam satu adegan.
- **Resolusi personal:** penutup bukan uji terbesar, tapi alasan manusiawi/personal kenapa hero akhirnya berhenti/berubah. Emosi di akhir, bukan fakta terakhir.

Checklist tambahan:
- [ ] Hero + maskot sama persis di semua adegan, lingkungan/papan yang berubah
- [ ] Eskalasi bertangga jelas, hero hangat melawan latar ekstrem
- [ ] Satu gerak loop kecil + satu punchline per adegan
- [ ] Penutup resolusi personal/manusiawi, bukan sekadar uji paling besar

## 6. Standar eksekusi 3D hidup (dimatangkan 2026-12-28)

Detail operasional ada di skill `diorama_3d_hidup` — wajib dibaca sebelum
build diorama lane ini. Ringkasnya: simpel di komposisi, bukan simpel di
eksekusi. Diorama harus lolos uji orbit ±20–35°, uji bedah cutaway, uji
paralaks, dan uji bayangan kontak; lapisan gambar bertumpuk (2,5D) ditolak
walau rapi. Siluet membulat (RoundedBox/bevel, bukan box tajam), detail
padat berjenjang tanpa permukaan polos besar, kamera bergerak beralasan
dengan easing (tidak diam >1,5 detik, frame penuh), transisi sebab-akibat
(foreground wipe/match cut/skala/objek penghubung), warna 60-30-10 dengan
satu aksen mekanisme, air/tanah bertekstur bukan bidang datar. Preview
resolusi rendah lolos dulu baru render tes; satu kandidat layak QC saja yang
dikirim ke Naura, revisi sampah diiterasi internal.
