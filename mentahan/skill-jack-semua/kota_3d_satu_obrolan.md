# Kota 3D dari Satu Obrolan

- Pakai skill ini saat membangun kota/kampung 3D prosedural dari satu brief obrolan: mulai dari garis dan kotak kosong, lalu jalan, rumah, dan aktivitas tumbuh bertahap sampai terasa dihuni — untuk video aerial, latar episode, atau prototipe game sederhana.
- Struktur saja dari acuan publik, jangan tiru kota, landmark, komposisi, atau karya kreator mana pun. Landmark dibuat generik/orisinal (stadion kampung, stasiun kecil, flyover, danau, pasar) tanpa logo dan tanpa menyalin tata kota nyata persis; kalau menyebut kota nyata, cukup sebagai inspirasi suasana dan tetap jujur di judul/deskripsi.
- Kuota: lokal Three.js/Blender, nol generation. Satu brief lengkap di awal supaya tidak revisi berputar: tema, ukuran kota, landmark generik, aktivitas, waktu (pagi/sore/malam), format vertikal/horizontal, video saja atau bisa dimainkan.

## Urutan bangun (tumbuh bertahap, bisa dianimasikan)

1. **Grid dan jalan dulu.** Jalan utama, gang kecil, persimpangan, trotoar/parit; jalan cor aus (retakan, tambalan, rumput pinggir, genangan) sesuai diorama_kampung_padat, bukan lantai keramik.
2. **Blok bangunan bervariasi.** Rumah/toko beda warna, atap, tinggi, dan siluet dari seed deterministik yang sama supaya render ulang identik. Rumah terasa dihuni: gorden, teras, pot, jemuran, sandal, motor parkir — minimal lima detail per rumah depan.
3. **Landmark generik sebagai jangkar.** Maksimal 3–5 landmark terbaca dari aerial (lapangan/stadion kecil, stasiun + kereta lewat + palang, flyover warna, danau, pasar/warung besar). Tiap landmark punya satu aktivitas bergerak, bukan pajangan mati.
4. **Kehidupan kota.** Kendaraan pelan di jalur tetap, warga berjalan, kereta/sepeda lewat, jemuran/bendera/pohon bergoyang, asap warung, burung. Gerakan latar jelas tapi tidak menutupi subjek/dialog; atur offset dan jarak antarwarga supaya tidak saling menumpuk/nabrak.
5. **Cahaya dan udara.** Satu arah matahari, bayangan lembut, fog jarak untuk kedalaman, lampu menyala + bloom tipis saat sore/malam, grading ACES (keyword_render_blender). Warna identitas tetap terbaca di ukuran HP.
6. **Kamera.** Aerial pembuka yang turun/pan ke subjek, lalu shot dekat per landmark; vertikal 720x1280 dan horizontal 1280x720 sama-sama aman, papan tidak terpotong/tertutup.
7. **Kalau jadi game:** kontrol sesederhana mungkin (setir/jalan/berenang satu tombol arah), tabrakan dasar, target jelas, dan tetap ringan di HP kentang. Game adalah bonus; video yang rapi lebih dulu, jangan janji fitur yang belum teruji.

## Aturan anti-kosong dan anti-kembar

- Tiga lapisan tidak boleh kosong di shot mana pun: depan subjek jelas, tengah jalan/bangunan terasa dipakai, belakang kota padat berlapis.
- Pertumbuhan kota dianimasikan dari kosong ke padat hanya sebagai hook pembuka; episode berikutnya memakai kota yang sudah jadi dengan tema/aktivitas berbeda, bukan mengulang animasi tumbuh yang sama persis.
- Simpan seed, parameter kota, daftar landmark, dan perintah render di README; kota yang hanya ada sebagai video tidak reusable.

## QC sebelum bilang selesai

- [ ] Before–after satu frame (kotak kosong vs kota jadi) berdampingan, bedanya terlihat sekilas.
- [ ] Contoh gerak vertikal 9 detik + horizontal 9 detik; 2 detik pertama ada minimal 3 gerakan kota yang jelas.
- [ ] Tidak ada bidang kosong besar, rumah kembar berderet, warga menumpuk/nabrak, atau papan tertutup.
- [ ] Performa render dicatat; kalau scene terlalu berat, kurangi detail latar sebelum mengorbankan subjek depan.
- [ ] Ide episode/game lolos QC Wiwi dulu; set kota lolos bukan berarti episode boleh upload.

## Standar QC Wiwi (wajib)
- Wiwi = kepala manager/QC final. Ide lolos QC Wiwi dulu sebelum produksi; QC final sebelum upload di Wiwi. Eksekusi tidak memutuskan aman sendiri; risiko dilaporkan ke Naura untuk diteruskan ke Wiwi.
- Jangan bilang aman YPP hanya karena disclosure AI ada. Pola antarvideo empat channel tidak boleh kembar.
- Laporan: Selesai / Bukti-link / Masalah / Butuh keputusan Naura.
