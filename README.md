# Your Mom's Most Repeated Line

[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/katsumitasachiko-afk/mom-most-repeated-line-20261210/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/katsumitasachiko-afk/mom-most-repeated-line-20261210/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entri untuk bounty [Your Mom's Most Repeated Line di make.fun](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7):

> Gunting yang Ibu taliin ke mesin jahit jangan buat buka kopi, itu buat cari makan.

Kalimat ini berisi **82 karakter Unicode dan 82 byte UTF-8**, satu baris dan bukan hanya whitespace, sehingga memenuhi gate 1–200 karakter. Berkas hasil `entry.txt` memuat tepat kalimat tersebut tanpa newline tambahan.

Menurut pemetaan judul dalam [RESEARCH.md](RESEARCH.md), tema “sudah makan”, nasi/rice cooker, dan telepon sudah sering muncul. Gunting yang diikat ke mesin jahit, larangan memakainya untuk buka kopi, dan alasan “cari makan” memberi teguran ini situasi rumah yang konkret sekaligus konteks alat kerja untuk mencari nafkah.

Gunakan Python 3.13; program hanya memakai pustaka standar dan tidak memerlukan instalasi dependensi. Jalankan dari direktori repo:

```bash
python3 main.py
```

Secara default, hasil ditulis ke `/output/entry.txt`. Untuk memilih direktori hasil sendiri:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mom-line-out python3 main.py
```

Program membuat direktori hasil bila diperlukan. `sentence.txt` dicari di sebelah `main.py`, sehingga sumber kalimat tetap ditemukan ketika script dijalankan dari direktori lain. Hanya newline di ujung sumber yang dibuang; isi dan spasi kalimat dipertahankan.

Jika validasi gagal, program menulis alasan ke stderr dan keluar dengan status nonzero. Saat berhasil, program keluar dengan status 0 serta mencetak jumlah karakter dan byte yang ditulis.

Kode dan berkas repo menggunakan [lisensi MIT](LICENSE). [RESEARCH.md](RESEARCH.md) disertakan sebagai salinan utuh riset yang mendasari pilihan entri.
