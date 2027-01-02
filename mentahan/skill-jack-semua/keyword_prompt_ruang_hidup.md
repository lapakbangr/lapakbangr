# Keyword Prompt Ruang Hidup

- Pakai skill ini saat ruangan/set 3D terasa datar dan mati, baik prompt-nya untuk generator gambar/video, deskripsi adegan Three.js/Blender, atau brief ke editor. Idenya: jangan ganti model/ruangannya, ubah cara mendeskripsikan bahan, cahaya, dan warna — satu keyword sekali jalan, lalu bandingkan sebelum–sesudah.
- Struktur saja dari acuan publik, jangan tiru ruang, komposisi, naskah, atau karya kreator mana pun. Ruang, tokoh, dan cerita selalu orisinal milik channel sendiri.
- Kuota: default nol generation. Keyword ini pertama-tama diterapkan lokal (material, lampu, bayangan, grading di Three.js/Blender/Remotion). Generation gambar/video hanya kalau Naura gas eksplisit setelah tahu biaya; 1 video target ±1% kuota, jangan pernah 2+ klip per video tanpa izin.

## Delapan keyword inti (urutan kerja)

Terapkan berurutan, screenshot tiap tahap. Kalau satu tahap tidak terlihat bedanya di ukuran HP, tahap itu belum bekerja — perkuat, jangan lanjut menumpuk.

1. **Material dibedakan** — prompt: "kain sofa kasar bertekstur, kaca jendela bening memantulkan cahaya, kayu meja serat halus, dinding matte". Lokal: roughness beda per bahan (kain tinggi, kaca/meja rendah), warna tidak satu palet datar.
2. **Cahaya jendela alami** — prompt: "cahaya matahari hangat masuk miring dari jendela besar, arah cahaya jelas". Lokal: satu directional light dari arah jendela + ambient rendah; arah bayangan konsisten dengan posisi jendela.
3. **Bayangan lembut** — prompt: "bayangan lembut jatuh di lantai, tepi bayangan halus". Lokal: shadow radius/blur dinaikkan, bayangan meng-grounding benda tanpa menggelapkan detail.
4. **Pantulan lantai (glossy reflection)** — prompt: "lantai sedikit mengkilap, pantulan samar jendela dan kaki furnitur". Lokal: roughness lantai rendah / planar reflection samar; pantulan jangan lebih terang dari benda aslinya.
5. **Volumetric light** — prompt: "berkas cahaya tipis terlihat di udara dari jendela, debu halus". Lokal: cone/plane transparan gradien dari jendela, opacity sangat rendah; kalau terlihat seperti asap tebal, turunkan.
6. **Kedalaman lapisan** — prompt: "foreground, subjek tengah, latar belakang terpisah jelas". Lokal: tiga lapisan terisi (standar diorama_kampung_padat), latar kontras lebih rendah, bukan dinding datar.
7. **Detail hidup kecil** — prompt: "tanaman, bingkai, buku, gelas, jemuran/kain bergerak pelan". Lokal: props kecil spesifik + minimal 3 gerakan latar jelas di 2 detik pertama tanpa mencuri fokus dialog.
8. **Color grading akhir** — prompt: "grading hangat, kontras lembut, warna kulit tetap natural". Lokal: satu LUT/grade di Remotion/ffmpeg untuk semua adegan episode; jangan grade per klip sampai warna tokoh berubah-ubah.

## Cara pakai sebagai prompt

- Tulis prompt berlapis: [ruang + subjek orisinal] + [material] + [cahaya] + [bayangan/pantulan] + [suasana/grading]. Satu kalimat per lapisan, bahasa sehari-hari, tidak perlu istilah kamera rumit.
- Minta 3 konsep variasi hanya kalau memang memilih arah visual; setelah dipilih, kunci keyword-nya jadi preset channel supaya antarvideo konsisten tapi tidak kembar: yang berganti palet aksen/waktu adegan, bukan identitas ruang/tokoh.
- Simpan preset keyword yang lolos QC ke bank aset channel (bank_aset_template_channel) beserta contoh frame-nya.

## QC sebelum bilang hidup

- [ ] Before–after satu frame berdampingan, bedanya terlihat sekilas di ukuran HP.
- [ ] Matikan semua keyword lalu nyalakan satu per satu: tiap keyword harus memberi beda yang bisa ditunjuk.
- [ ] Arah cahaya, bayangan, dan pantulan konsisten; tidak ada benda melayang tanpa bayangan kontak.
- [ ] Tiga lapisan terisi, tidak ada bidang kosong besar, papan/teks terbaca, label tidak bertabrakan.
- [ ] Contoh gerak vertikal 9 detik + horizontal 9 detik; gerakan latar tidak menutupi tokoh/subtitle.

## Standar QC Wiwi (wajib)
- Wiwi = kepala manager/QC final. Ide lolos QC Wiwi dulu sebelum produksi; QC final sebelum upload di Wiwi. Eksekusi tidak memutuskan aman sendiri; risiko dilaporkan ke Naura untuk diteruskan ke Wiwi.
- Jangan bilang aman YPP hanya karena disclosure AI ada. Pola antarvideo empat channel tidak boleh kembar.
- Laporan: Selesai / Bukti-link / Masalah / Butuh keputusan Naura.
