# Keyword Render Blender

- Pakai skill ini saat render Blender (atau setara di Three.js) terlihat plastik/datar. Prinsipnya: model tidak diubah, yang diubah cara permukaan, cahaya, dan udara dirender — satu istilah sekali jalan, uji nyala-mati, simpan yang terbukti terlihat.
- Struktur saja dari acuan publik, jangan tiru model, kendaraan, komposisi, atau karya kreator mana pun. Istilah render di bawah adalah istilah teknis umum.
- Kuota: semua lokal, nol generation. Render QC still dulu sebelum render video penuh; render lambat bukan alasan melewatkan QC mata.

## Sebelas keyword render (istilah → setting → kapan dipakai)

1. **Procedural noise** — Noise Texture di shader untuk variasi warna/kotoran halus di dinding, jalan cor, atap. Skala besar = noda, skala kecil = butiran. Jangan sampai terlihat seperti pola camo.
2. **Bump mapping** — Bump node dari noise/tekstur supaya permukaan terasa kasar kena cahaya tanpa menambah geometri. Kuat bump kecil saja; berlebihan = kulit jeruk.
3. **Roughness map** — variasi roughness per area: bagian aus lebih mengkilap, bagian kotor lebih matte. Kunci beda kain vs kaca vs logam vs cat kendaraan.
4. **Ambient occlusion (AO)** — gelap lembut di sudut/sela (bawah atap, kaki furnitur, sela rak) supaya benda menempel ke ruang, tidak melayang. Di Eevee aktifkan AO/GTAO; jangan sampai sudut jadi hitam pekat.
5. **Directional shadow** — satu matahari dengan arah jelas + bayangan kontak. Arah konsisten antaradegan satu episode; bayangan lembut untuk siang, panjang untuk sore.
6. **Subsurface scattering (daun/kulit tipis)** — cahaya tembus samar di daun, telinga, plastik tipis. Pakai sangat tipis di gaya stylized; kalau tokoh terlihat seperti lilin, matikan.
7. **Planar reflection** — pantulan di lantai basah/genangan/permukaan mengkilap. Samar saja, lebih gelap dari aslinya; genangan jalan cor cukup pantulan langit terang.
8. **Fresnel rim** — tepi benda lebih terang saat dilihat miring (bodi kendaraan, botol, helm). Membantu siluet lepas dari latar; jangan sampai semua benda berpinggir putih.
9. **Distance fog** — kabut jarak untuk kedalaman latar: rumah belakang lebih pucat, bukan hilang. Warna fog ikut warna langit waktu adegan (pagi/sore/malam).
10. **Emissive bloom** — lampu warung, lampu jalan, layar HP menyala berpendar tipis. Bloom kecil; papan teks harus tetap terbaca, tidak silau.
11. **ACES color management** — view transform ACES/Filmic supaya terang-gelap menyatu dan highlight tidak pecah putih. Kunci satu pilihan per channel; cek warna identitas tokoh tidak bergeser.

## Urutan kerja

- Render still yang sama persis sebelum mengubah apa pun (baseline), lalu nyalakan keyword satu per satu dari nomor 1, screenshot tiap tahap, dan tulis bedanya dalam satu kalimat. Keyword yang bedanya tidak terlihat di ukuran HP dibuang dari preset.
- Terapkan ke set master (blender_diorama), bukan per episode. Preset render yang lolos disimpan di README set + bank aset: daftar keyword aktif, nilai penting, contoh still.
- Padanan Three.js bila adegan jalan di sana: roughness/metalness per material, shadow radius, fog, emissive + bloom pass, ACESFilmicToneMapping. Nama beda, prinsip sama; jangan render dua versi yang tampilannya beda jauh.

## QC sebelum bilang selesai

- [ ] Before–after satu frame berdampingan; beda terlihat sekilas.
- [ ] Uji matikan semua efek lalu nyalakan satu per satu; tiap keyword aktif bisa ditunjuk bedanya.
- [ ] Tidak ada highlight pecah, sudut AO hitam pekat, bloom menutup teks, atau fog menghapus latar.
- [ ] Warna identitas tokoh/papan tetap sama di vertikal 720x1280 dan horizontal 1280x720.
- [ ] Contoh gerak 9 detik dua format bila render dipakai untuk episode; ide episode tetap harus lolos QC Wiwi dulu.

## Standar QC Wiwi (wajib)
- Wiwi = kepala manager/QC final. Ide lolos QC Wiwi dulu sebelum produksi; QC final sebelum upload di Wiwi. Eksekusi tidak memutuskan aman sendiri; risiko dilaporkan ke Naura untuk diteruskan ke Wiwi.
- Jangan bilang aman YPP hanya karena disclosure AI ada. Pola antarvideo empat channel tidak boleh kembar.
- Laporan: Selesai / Bukti-link / Masalah / Butuh keputusan Naura.
