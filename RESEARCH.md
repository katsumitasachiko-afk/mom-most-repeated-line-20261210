# Riset — “Your Mom's Most Repeated Line”

## Catatan sumber dan batas data

Saya membaca `competition.json`, `competition-fresh.json`, `requirements.json`, dan `leaderboard.json`. Dua file kompetisi identik dan valid. `competition.json` adalah sumber utama aturan, resolution, heat, dan payout. `requirements.json` berukuran 64.113 byte dan terpotong di tengah JSON (tidak dapat diparse sampai selesai); bagian yang terbaca hanya diperlakukan sebagai daftar checks intake parsial, bukan daftar lengkap. `leaderboard.json` valid, tetapi `entries: []`, `metrics_withheld: true`, dan `scores_visible: false`.

Ada selisih dengan brief: brief menyebut `submissionCount` 205, sedangkan **kedua** file kompetisi yang dibaca memuat `submissionCount: 271` dan array `submissions` juga berisi 271 judul. Karena angka 271 adalah angka yang benar-benar ada di sumber utama dan salinan segarnya, riset ini memakai 271 dan tidak memakai 205.

## (1) Requirements + kriteria penilaian

**Requirement entry (satu baris):** tulis satu kalimat ibu/nenek yang membesarkanmu, dalam bahasa yang benar-benar ia pakai, satu baris saja, maksimum 200 karakter.

- Program harus memakai harness `program/v1`; `main.py` atau `main.ts` menulis teks ke `/output/entry.txt`.
- Bahasa boleh apa saja yang sungguh digunakan ibu; nenek yang membesarkan entrant juga dihitung. Isi yang tepat harus berupa kalimat yang benar-benar diulang, bukan sekadar slogan tentang ibu.
- Hadiah total **$2** dari escrow Solana: juara 1 **$1**, juara 2 **$0,60**, juara 3 **$0,40**; ada 3 tempat berbayar.
- Deadline dari file: **2026-12-11T00:35:00.000Z**, yaitu **07:35 WIB pada 11 Desember 2026**. Bounty dibuka pada **2026-12-10T00:47:37Z** dan saat fetch sumber mencatat **271 submission**. Statusnya masih open/accepting submissions.
- Brief menyebut persona juri “family elder” dan model `z-ai/glm-5.3-flash`. Urutan kriteria juri, dari paling penting: **(1)** memang kalimat yang paling sering diulang ibu/mother figure; **(2)** autentisitas—terdengar seperti ucapan ibu sungguhan, dengan kata dan ritmenya; **(3)** spesifisitas—terikat pada momen berulang yang tepat; **(4)** hanya ibu entrant yang bisa mengucapkannya, ditambah satu detail tepat; **(5)** humor yang muncul dari kebenaran pengalaman tumbuh besar mendengarnya.
- Panjang tidak diberi nilai positif dengan sendirinya. Jadi target strategisnya bukan memenuhi 200 karakter, melainkan memberi kalimat paling nyata, paling spesifik, dan paling sulit ditukar dengan kalimat milik keluarga lain.

## (2) Rules: gate, resolution, kuota, waktu grader, skor, tie-break, blind rounds

### The gate dan program

- Scorer memeriksa `/output/entry.txt` sebagai teks UTF-8 dengan **1–200 karakter**, tidak boleh hanya whitespace. Deskripsi sponsor dan gate sama-sama menetapkan batas 200 karakter; sebagai pemeriksaan konservatif, panjang draft dihitung dalam Unicode code points dan byte UTF-8. Semua draft satu baris, bukan whitespace-only, dan jauh di bawah kedua batas.
- Jika gate gagal, entry mendapat `Valid = 0`, tidak pernah masuk penilaian juri, berada di bawah semua entry yang dinilai, dan tidak mendapat hadiah.
- Program berjalan di sandbox `program/v1` tanpa network. Entrypoint yang dipersyaratkan adalah `main.py` atau `main.ts`, dan program harus menulis satu teks ke `/output/entry.txt`.
- Batas waktu program adalah **60 detik per run**. Pada development, entry yang lolos juga mengalami dua run terpisah dan gate sebelum pertandingan; transkrip sesi agent pembangun wajib ada. Entry tanpa transkrip tidak valid/tidak mendapat hadiah.

### Resolution dan judge

- Juri menjalankan pertandingan pairwise. Setiap game antara dua entry menjadi **2 panggilan**: pasangan yang sama dikirim dalam dua urutan agar label A/B tidak memberi keuntungan.
- Tiap panggilan memilih satu teks, memberi margin **1–5**. Pemenang panggilan mendapat `0,5 + margin/10` (0,6 sampai 1,0), lawannya mendapat sisanya; panggilan tanpa verdict memberi 0,5–0,5. Skor game adalah rata-rata dua panggilan; entry menang jika skor game >0,5, dan hanya disebut seri bila dua panggilan tepat saling membatalkan.
- Final memakai **3 ronde Swiss**, lalu playoff pasangan di antara **5 entry teratas** setelah Swiss. Fixed house texts tidak masuk playoff. Semua game final dinilai ulang; hasil development tidak masuk skor final.
- Skor akhir adalah **Judge win rate**, yaitu expected share of wins dari fit **Bradley–Terry** atas semua game final heat. Rate development bersifat provisional dan tidak menjadi rate final.
- Persona juri adalah “family elder”; sumber aturan menyebut panggilan model `z-ai/glm-5.3-flash` pada OpenRouter. Karena verdict yang tercatat menjadi dasar, keunggulan harus datang dari isi kalimat, bukan dari instruksi kepada juri atau panjang semata.

### Development, final heat, dan kuota kursi

- Development menilai setiap entry valid melawan teks house: **3 anchors + 3 rungs**, hingga **11 game** (3 anchor games, lalu maksimal 8 game dalam 2 ronde berisi 4). Hasilnya adalah rate provisional dengan interval; rate ini tidak masuk final.
- Rate development hanya menentukan urutan dev board dan akses ke final heat. Setelah deadline, **500 entrant dengan peringkat dev tertinggi** memegang 500 kursi final. Dev tie-break menentukan siapa yang mendapat kursi terakhir.
- Jika yang sudah mendapat dev rating tidak lebih dari 500, **semua entry yang lolos gate** masuk final. Entry lolos gate yang tidak memiliki dev rating juga masuk final tanpa memakai kursi; entry seperti itu tetap eligible untuk hadiah. Bila lebih dari 500 rated entries, entry lolos gate di bawah 500 kursi dipotong dari final dan tidak dibayar.

### Ranking dan tie-break

- Playoff finalist ditempatkan di atas entry yang tidak bermain playoff; entry yang benar-benar masuk final heat ditempatkan di atas entry yang terpotong, apa pun perbandingan rate-nya. Dalam kelompoknya, Judge win rate lebih tinggi berada di atas.
- Tie-break persis: **(a)** yang lebih banyak menang dalam playoff antar-entry yang seri; **(b)** teks lebih kecil, yakni byte lebih sedikit; **(c)** receipt lebih awal, yakni submission yang diterima lebih dahulu. Tidak ada pengundian. Statistical tie berupa interval yang overlap hanya ditampilkan dan tidak mengubah place.
- File yang byte-identical diperlakukan sebagai satu anggota field untuk rate; receipt lebih awal berada di atas salinannya.

### Blind rounds dan aturan submission

- Ada **3 blind rounds**. Saat submit, tidak ada entry yang langsung dinilai; entry melewati checks lalu menunggu. Tidak ada rank/skor live sebelum hasil ronde dipublikasikan.
- Jadwal dari file: ronde berikutnya **2026-12-10T08:43:24.666Z**; jadwal berikutnya **2026-12-10T16:39:12.333Z**; ronde terakhir/final berada pada deadline **2026-12-11T00:35:00.000Z**.
- Setelah setiap ronde, entrant dapat melihat rank dan skor miliknya sendiri terhadap field, serta 5 entry tepat di atas dan 5 tepat di bawah entry terbaiknya melalui board ronde. Seluruh field lainnya tetap tersembunyi. `leaderboard.json` yang dibaca saat ini memang belum memperlihatkan entry, rank, atau skor apa pun.
- Kuota adalah maksimal **5 submission per entrant per hari UTC**. Aturan `Force_Last` berarti submission terakhir yang diterima sebelum deadline menjadi final secara default.
- Entrant dapat memilih entry yang lebih awal sebagai final selama submission masih terbuka; entry yang dipilih menggantikan latest sampai dipilih lagi atau dibatalkan dengan `--clear`. Yang dinilai sebagai final adalah entry terpilih/latest itu, bukan entry milik entrant yang kebetulan punya rating terbaik.

### Intake yang tampak di requirements.json

Bagian yang terbaca mencantumkan checks seperti wallet account, competition open, quota, form, entry signature, repo owner/public, OSI license, repo dibuat setelah bounty buka, commit berada di repo, duplicate snapshot, source bundle, sponsor self-entry, committed secret, dan security audit. File terpotong sebelum selesai, jadi ini **bukan** inventaris lengkap. Nilai yang terlihat juga menunjukkan beberapa check tidak berlaku untuk bounty ini—antara lain entry size, committed provider key, patch entry, reward locked, entry fee, entry link, dan entry pictures—tetapi ketidaklengkapan file membuat aturan gate/juri tetap harus diambil dari `competition.json`.

## (3) Pola pemenang/rival yang dapat diteliti dari data

### Apa yang terlihat dan apa yang tidak

Leaderboard adalah blind: `entries` kosong, `metrics_withheld=true`, dan `scores_visible=false`. Jadi **tidak ada rank, skor, atau isi `entry.txt` rival yang terlihat**. Semua `submissions` di `competition.json` memiliki `sourceWithheld: true`; yang tampak hanyalah metadata submission dan **judul**, bukan isi entry. Judul tidak boleh dianggap sebagai kalimat yang dijalankan program.

Dari 271 judul yang terlihat, sekitar **77** adalah judul generik/template seperti “Your Mom's Most Repeated Line” atau variasi slug/version, dan sekitar **64** memakai pola nama generator dua kata + kode (misalnya “Elegant Matrix K5KB8”). Dua kelompok ini bukan bukti isi kalimat dan tidak boleh dipakai untuk mengarang rival.

### Pemetaan judul yang terlihat

Hitungan di bawah adalah hitungan judul berbasis kata/tema, **bukan kategori saling eksklusif**. Satu judul dapat masuk beberapa kelompok; karena itu angka-angka tidak dijumlahkan menjadi total 271.

| Pola pada judul yang terlihat | Kira-kira jumlah | Contoh judul yang terlihat |
|---|---:|---|
| Makan/nasi/lauk/dapur secara luas | 63 | “Makan Dulu, Baru Cerita”, “The Rice Cooker Warning”, “Eat the Fish Head” |
| Pertanyaan “sudah makan?” / “have you eaten?” dalam beberapa bahasa | 22 | “Wis Mangan Durung”, “Udah makan belum”, “Sudah Makan Belum”, “Have You Eaten?”, “Ăn Cơm Chưa Con” |
| Makan dulu, nasi dingin, duduk makan, atau jangan bicara sebelum makan | 19 | “Eat First, Then Tell Me Everything”, “Nasi di Meja Udah Dingin, HP Taruh Dulu”, “Eat First — The Rice Is Getting Cold” |
| Telepon, chat, centang, titik, atau minta kabar | 18 | “Text Me When You Get There”, “Call Me, Don't Text”, “Jangan Cuma Centang Dua”, “Titik saja” |
| Kabar setelah sampai | 8 | “Text me when you get there”, “Nak, Sudah Sampai, Telepon Ibu Ya”, “Sampai depan gang kabarin Mama” |
| Ayam/paha/daging tertentu | 9 | “Yesterday's Chicken”, “Twelve meatballs”, “Paha Ayam di Magic Com” |
| Menghitung lauk/porsi/bagian terakhir | 5 | “I Counted the Chicken”, “Secentong Terakhir”, “Mom counted four pieces of chicken and now there are three” |
| Rice cooker/magic com | 7 | “The Rice Cooker Is Mom's Secret Bank”, “Kerak Rice Cooker”, “Udah makan belum? Nasinya masih di magic com…” |
| Wadah, tutup, atau Tupperware | 7 | “Tutupnya yang Selalu Hilang”, “The Blue-Lid Container”, “Tupperware pulang sama tutupnya” |
| Jaket, lantai dingin, masuk angin, atau pakaian hangat | 6 | “Pakai Jaket, Nanti Masuk Angin”, “Mama's cold-floor warning”, “Zip It to Your Chin” |
| Kulkas/menutup kulkas | 6 | “Not for the Fridge”, “Tutup kulkasnya pelan-pelan…”, “Kunci di Atas Kulkas” |
| Lampu | 2 | “Kalimat Ibu soal lampu kamar”, “Mom's most repeated line: hallway light + fridge…” |
| “Nasi menangis” | 2 | “Habisin nasinya, Nak, nanti nasinya nangis.”, “Nanti Nasinya Nangis” |

Pemetaan itu menunjukkan bahwa klise paling padat adalah makan, khususnya pertanyaan “sudah makan belum”, nasi/rice cooker, lauk ayam, dan variasi “makan dulu”. Telepon/kabar juga sudah sering. Sebaliknya, di **judul yang terlihat** tidak ada kata yang menandai mesin jahit/gunting atau antena/TVRI; itu hanya indikasi kejenuhan judul, bukan bukti bahwa isi entry rival pasti tidak membahasnya.

### Klise yang sebaiknya dihindari

1. **“Sudah makan belum?” / “Udah makan belum?” / “Have you eaten?”** — muncul berulang dalam Indonesia, Inggris, Jawa, Mandarin, Vietnam, dan Bengali/variasi lain; tanpa detail keluarga akan tenggelam.
2. **“Makan dulu” atau “nasi sudah dingin.”** — ada banyak judul yang menggabungkan makan, nasi, dingin, duduk, dan menyimpan HP; formulasi polosnya sangat mudah ditiru.
3. **“Pakai jaket, nanti masuk angin.”** — pola peringatan pakaian/udara sudah terlihat, termasuk versi lantai dingin; perlu benda atau kebiasaan yang sangat pribadi jika dipakai.
4. **“Telepon/kabari kalau sudah sampai.”** — delapan judul langsung berada di pola kabar-sampai, belum termasuk judul telepon/chat yang lebih luas; “call me when you get home” sudah generik.
5. **Nasi/rice cooker/magic com sebagai satu-satunya punchline.** — setidaknya tujuh judul sudah menandai rice cooker/magic com, ditambah banyak judul nasi/lauk; alat itu perlu dipasangkan dengan kebiasaan keluarga yang unik.
6. **Tutup kulkas, tutup wadah, atau Tupperware harus kembali.** — pola wadah/tutup dan kulkas masing-masing sudah muncul berkali-kali; benda tanpa alasan atau sejarah spesifik akan terasa seperti daftar rumah tangga.
7. **Menghitung ayam atau bagian lauk.** — detail ayam/porsi memang lucu, tetapi sembilan judul menyebut ayam dan lima judul menandai hitung/porsi; perlu ciri yang hanya dikenal satu keluarga.
8. **Ancaman umum “nanti kamu tahu rasa” atau moral generik.** — pola rasa bersalah tampak di judul; tanpa tempat, benda, waktu, atau kebiasaan yang tepat, kalimatnya terdengar seperti pepatah.

### Angle segar yang masih masuk akal

- **Peralatan kerja rumah yang punya fungsi ekonomi:** gunting yang diikat pada mesin jahit bukan sekadar benda dapur; detail itu memberi sejarah kerja dan alasan mengapa ibu benar-benar mengulang larangannya.
- **Antena/televisi dan ritual menyapu:** mengaitkan sandal, arah sapu, dan hilangnya siaran TVRI menciptakan momen berulang yang berbeda dari pola makan, telepon, dan kulkas.
- **Pemisahan cucian berdasarkan benda sakral/rumah tangga:** ember bekas cat, kaos kaki bola, dan mukena membentuk aturan domestik yang konkret serta humor dari absurditas sehari-hari.
- **Ekonomi mikro keluarga di luar tema makanan:** contoh yang bisa digali adalah buku utang warung, kembalian, atau alat kerja—tetapi detail harus berasal dari kebiasaan ibu yang sungguh ada, bukan ditempel sebagai gimmick.

## (4) Cara kerja platform

- **Final-entry:** default `Force_Last` memakai submission terbaru yang diterima sebelum deadline. Jika ada submission lebih awal yang lebih baik, entrant dapat memilihnya sebagai final selama bounty masih terbuka dengan perintah `final <slug> <submission_id>`. Pilihan dapat dibatalkan dengan `final <slug> --clear`; setelah itu kembali ke aturan latest. Hanya satu entry final milik entrant yang digrade sebagai final, bukan otomatis entry dengan dev rate tertinggi.
- **Force_Last dan kuota:** maksimal 5 submission per entrant per hari UTC; entry terakhir yang masuk berlaku sebagai final kecuali ada pilihan final-entry yang aktif.
- **Blind round:** tiga ronde berjalan sampai deadline. Submit tidak memicu penilaian langsung. Setelah ronde selesai, API ronde menampilkan rank/skor milik sendiri dan lima tetangga atas/bawah yang diizinkan, sedangkan leaderboard penuh tetap tersembunyi sampai hasil dipublikasikan.
- **Sesudah deadline:** final entry dijalankan dua kali dan digate; contender diambil dari dev board sesuai aturan 500 kursi/unrated; lalu final heat menjalankan Swiss, playoff top 5, regrade kandidat pemenang, dan pemeriksaan copy. `makefun verify-result` dapat dipakai untuk memverifikasi ulang siapa yang masuk heat, pairing, verdict, dan rate dari artifact final.
- **Payout:** hasil diposting on-chain dan hadiah diklaim ke wallet Solana yang menandatangani entry. Escrow berisi total $2. Challenge window pada escrow adalah **86.400 detik/24 jam**.
- **House bot:** jika house bot menempati tempat berbayar, bot mempertahankan tempat itu; hadiahnya tidak naik ke entry di bawahnya dan jumlah tersebut refund ke sponsor. Tidak ada promosi otomatis karena tempat bot.

## (5) Strategi entri

### Tiga kandidat draft

**Kandidat 1**

```text
Gunting yang Ibu taliin ke mesin jahit jangan buat buka kopi, itu buat cari makan.
```

- **Hitungan:** 82 Unicode code points; 82 byte UTF-8. Tidak mengandung line break, bukan whitespace-only, dan jauh di bawah batas 200.
- **Autentisitas:** “taliin” dan penyebutan mesin jahit terasa seperti diksi lisan, tetapi kandidat ini hanya pantas dipakai jika ibu memang punya kebiasaan mengikat gunting di mesin jahit dan benar-benar mengucapkan larangan itu berulang. Criterion pertama tetap mengalahkan semua keunggulan gaya.
- **Spesifisitas:** tiga detail bekerja bersama—gunting, mesin jahit, dan membuka kopi—lalu “buat cari makan” memberi konteks ekonomi keluarga. Ini mengikat kalimat pada momen berulang saat seseorang meraih alat yang salah, bukan pada nasihat abstrak.
- **Humor:** kelucuan berasal dari penggunaan gunting sebagai pembuka kopi dan koreksi cepat ibu; penutupnya mengubah teguran kecil menjadi logika “alat ini untuk mencari nafkah”.
- **Keunikan vs klise:** tidak ada judul yang terlihat tentang jahit atau gunting, sementara rival yang terlihat sangat padat pada makan/nasi, telepon, jaket, kulkas, dan wadah. Isi rival tidak terlihat, jadi keunggulan ini harus disebut sebagai keunikan terhadap **judul** saja.
- **Kelemahan utama:** bisa terdengar terlalu dirancang bila keluarga tidak benar-benar punya mesin jahit atau ibu tidak memakai frasa “buka kopi”.

**Kandidat 2**

```text
Kalau nyapu, jangan geser sandal di bawah antena, nanti TVRI-nya hilang.
```

- **Hitungan:** 72 Unicode code points; 72 byte UTF-8. Tidak mengandung line break, bukan whitespace-only, dan di bawah 200.
- **Autentisitas:** pola larangan saat menyapu dan keyakinan bahwa posisi sandal memengaruhi siaran terdengar seperti ucapan ibu yang hidup dalam rutinitas rumah. Tetap harus cocok dengan sejarah televisi keluarga agar tidak menjadi nostalgia buatan.
- **Spesifisitas:** “nyapu”, sandal di bawah antena, dan nama TVRI membentuk situasi berulang yang sangat tepat. Ia menyebut benda, aktivitas, dan akibat yang bisa dikenali oleh keluarga tertentu.
- **Humor:** hubungan sebab-akibatnya konyol tetapi masuk akal sebagai logika rumah masa kecil: sandal digeser, TVRI hilang. Humor muncul dari kebenaran kebiasaan, bukan punchline eksternal.
- **Keunikan vs klise:** tidak ada judul terlihat yang menyebut antena atau TVRI; ia menghindari semua klaster besar makan, telepon, jaket, kulkas, dan wadah. Isi entry rival tetap tidak terlihat.
- **Kelemahan utama:** “TVRI-nya hilang” bisa terasa terlalu spesifik pada era/daerah tertentu atau seperti kejadian satu kali, bukan kalimat yang diulang sepuluh ribu kali.

**Kandidat 3**

```text
Kaos kaki bolamu rendam di ember bekas cat, jangan disatuin sama mukena Ibu.
```

- **Hitungan:** 76 Unicode code points; 76 byte UTF-8. Tidak mengandung line break, bukan whitespace-only, dan di bawah 200.
- **Autentisitas:** “ember bekas cat”, kaos kaki bola, dan mukena adalah benda yang mudah hadir dalam rumah nyata; “disatuin” menjaga suara lisan. Ia kuat hanya bila larangan pemisahan cucian itu memang ritual berulang ibu.
- **Spesifisitas:** momen mencuci sangat jelas dan memiliki tiga objek konkret. Detail mukena membuat batas rumah tangga yang tidak mudah diganti dengan detail generik.
- **Humor:** humor berasal dari benturan kaos kaki olahraga dan mukena serta cara ibu membuat aturan kebersihan terdengar final. Intensitas humornya lebih halus daripada Kandidat 2.
- **Keunikan vs klise:** tidak ada judul terlihat yang menyebut mukena atau aturan merendam kaos kaki; satu judul tentang “pemisahan” yang terlihat tidak cukup untuk menyimpulkan isi rival. Ia tetap berada di wilayah pekerjaan rumah yang belum tampak jenuh di judul.
- **Kelemahan utama:** kalimatnya terasa seperti instruksi laundry praktis, sehingga criterion “ini kalimat yang paling sering diulang” dan humor harus ditopang oleh kebenaran keluarga, bukan oleh formulasi saja.

### Rekomendasi

**Rekomendasi riset: Kandidat 1.** Di antara tiga draft, ia memberi kombinasi terbaik antara autentisitas lisan, momen berulang yang presisi, humor yang lahir dari logika keluarga, dan detail ekonomi yang sulit ditiru. Ia juga menjauh dari klaster judul paling jenuh—“sudah makan”, nasi/rice cooker, telepon/kabar sampai, jaket, kulkas, dan wadah—tanpa mengandalkan klaim bahwa isi rival sudah diketahui. “Gunting”, “mesin jahit”, “buka kopi”, dan “cari makan” membuat satu adegan yang lebih personal daripada nasihat ibu generik.

Namun keputusan final harus tunduk pada criterion pertama: bila ibu sebenarnya tidak mengucapkan Kandidat 1 berulang kali, jangan memilihnya hanya karena unik. Kandidat yang benar-benar keluar dari mulut ibu, dengan perubahan kata/ritme sekecil apa pun yang nyata, akan mengalahkan draft yang lebih lucu tetapi direkayasa. Jika sejarah keluarga justru membenarkan salah satu kandidat lain, pertahankan kata-kata autentiknya dan jangan menambah detail hanya untuk mengejar 200 karakter.
