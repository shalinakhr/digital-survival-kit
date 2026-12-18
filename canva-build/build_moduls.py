#!/usr/bin/env python3
"""Generate 7 cover + 7 modul (12 hal) + 1 buku (gabungan) untuk Digital Survival Kit."""
import os, re, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "out")
os.makedirs(OUT, exist_ok=True)

# logo base64 dari build sebelumnya
src_html = open(os.path.join(BASE, "digital-survival-kit-7-modul.html")).read()
LOGO = re.search(r'<img class="logo" src="(data:image/png;base64,[^"]+)"', src_html).group(1)

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Helvetica Neue", Arial, sans-serif; color: #17213b; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; page-break-after: always; position: relative; overflow: hidden; background: #fff; padding: 24mm 20mm 22mm; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; }
.topbar { position:absolute; top:0; left:0; right:0; height:10mm; background:#2563eb; }
.topbar:after { content:""; position:absolute; right:0; top:0; width:38mm; height:10mm; background:#ff8a3d; }
.footer { position:absolute; bottom: 10mm; left: 20mm; right: 20mm; display:flex; justify-content:space-between; font-size: 8pt; color:#9aa3b6; letter-spacing:.08em; text-transform:uppercase; }
.brandline { display:flex; align-items:center; gap:8px; font-size:9pt; color:#707b91; letter-spacing:.12em; text-transform:uppercase; }
.brandline img { width:9mm; height:9mm; border-radius:2.5mm; }
.kicker { display:inline-block; background:#eff5ff; color:#2563eb; font-weight:800; font-size:10pt; letter-spacing:.14em; padding: 2.5mm 5mm; border-radius: 99px; margin-bottom: 5mm; align-self:flex-start; }
h2 { font-size: 27pt; line-height: 1.1; font-weight: 800; letter-spacing:-.015em; max-width: 165mm; }
.rule { width: 28mm; height: 2mm; background:#ff8a3d; border-radius: 99px; margin: 6mm 0 8mm; }
.lead { font-size: 13pt; line-height: 1.55; color:#3b4358; margin-bottom: 7mm; }
.block { margin-bottom: 7mm; }
.label { font-size: 8.5pt; font-weight: 800; letter-spacing:.16em; text-transform:uppercase; color:#707b91; margin-bottom: 3mm; }
.block p { font-size: 11.5pt; line-height: 1.55; color:#3b4358; }
.list { display: grid; gap: 3.5mm; }
.item { display:flex; gap: 4mm; align-items:flex-start; background:#f5f9ff; border: 1px solid #cfe0ff; border-radius: 5mm; padding: 4.5mm 5.5mm; }
.item b { flex:none; width: 8mm; height: 8mm; border-radius: 2.5mm; background:#2563eb; color:#fff; display:flex; align-items:center; justify-content:center; font-size:10pt; }
.item span { font-size: 11pt; line-height: 1.45; color:#17213b; padding-top: .6mm; }
.item .sub { display:block; font-size: 9.5pt; color:#707b91; margin-top:1mm; }
.note { background:#eff5ff; border-left: 3mm solid #2563eb; border-radius: 0 4mm 4mm 0; padding: 5mm 6mm; font-size: 11pt; line-height: 1.5; color:#1e3a8a; margin-bottom: 6mm; }
.warn { background:#fff7f1; border-left: 3mm solid #ff8a3d; border-radius: 0 4mm 4mm 0; padding: 5mm 6mm; font-size: 11pt; line-height: 1.5; color:#8a3b06; margin-bottom: 6mm; }
.tool { margin-top: auto; display:flex; align-items:center; gap: 5mm; border: 1.5px solid #ff8a3d; background:#fff7f1; border-radius: 6mm; padding: 5.5mm 6.5mm; }
.tool .ico { width: 12mm; height: 12mm; border-radius: 4mm; background:#ff8a3d; color:#fff; display:flex; align-items:center; justify-content:center; font-size: 16pt; font-weight: 800; flex:none; }
.tool .t1 { font-size: 8.5pt; letter-spacing:.16em; text-transform:uppercase; color:#c25a0a; font-weight:800; }
.tool .t2 { font-size: 13pt; font-weight: 700; color:#17213b; margin-top:1mm; }
.cover { justify-content: space-between; padding: 30mm 22mm; background: linear-gradient(160deg,#ffffff 55%, #eff5ff 100%); }
.cover .logo { width: 44mm; height:44mm; border-radius: 12mm; box-shadow: 0 6mm 14mm rgba(37,99,235,.22); }
.cover h1 { font-size: 42pt; line-height: 1.03; font-weight: 800; color:#17213b; letter-spacing:-.02em; }
.cover h1 span { color:#2563eb; }
.cover .eyebrow { font-size:10pt; font-weight:700; letter-spacing:.22em; text-transform:uppercase; color:#c25a0a; margin-bottom:6mm; }
.cover p.sub { font-size: 13pt; color:#3b4358; margin-top:7mm; max-width: 135mm; line-height:1.5; }
.cover .meta { display:flex; gap:8mm; align-items:flex-end; font-size:10pt; color:#707b91; }
.cover .badge { background:#2563eb; color:#fff; font-weight:700; padding:3mm 6mm; border-radius: 99px; font-size:10pt; }
.cover .stripe { height:4mm; width:60mm; background: linear-gradient(90deg,#2563eb,#ff8a3d); border-radius:99px; margin-bottom:8mm; }
.bignum { font-size: 92pt; font-weight: 800; line-height: .9; color:#2563eb; letter-spacing:-.03em; }
.fill { border-bottom: 1px dashed #9aa3b6; height: 9mm; }
.checkrow { display:flex; gap:4mm; align-items:flex-start; padding: 3mm 0; border-bottom: 1px solid #e4eaf5; }
.box { flex:none; width: 5mm; height: 5mm; border: 1.5px solid #2563eb; border-radius: 1.5mm; margin-top: 1mm; }
.checkrow span { font-size: 11pt; line-height: 1.45; color:#17213b; }
.grid2 { display:grid; grid-template-columns: 1fr 1fr; gap: 5mm; }
.card { background:#f5f9ff; border: 1px solid #cfe0ff; border-radius: 5mm; padding: 5mm; }
.card h4 { font-size: 11pt; color:#2563eb; margin-bottom: 2mm; }
.card p { font-size: 10pt; line-height: 1.45; color:#3b4358; }
.stepnum { display:inline-flex; align-items:center; justify-content:center; width: 16mm; height: 16mm; border-radius: 5mm; background:#2563eb; color:#fff; font-size: 20pt; font-weight: 800; margin-bottom: 5mm; }
.toc { display:flex; justify-content:space-between; padding: 3.5mm 0; border-bottom: 1px solid #e4eaf5; font-size: 11.5pt; }
.toc b { color:#2563eb; margin-right: 4mm; }
.pageno { position:absolute; bottom: 10mm; right: 20mm; font-size: 8pt; color:#9aa3b6; }
"""

M = [
 dict(num="01", title="AI &amp; Software Disruption", short="AI mengubah industri software dan cara manusia bekerja.",
  tentang="Modul ini memetakan pergeseran yang sedang terjadi di industri software: tool yang berubah, pekerjaan yang bergeser, dan keterampilan yang kini dicari. Tujuannya bukan menakuti, melainkan membekali kamu peta dan langkah praktis untuk beradaptasi.",
  tujuan=["Memahami bagaimana AI mengubah cara software dibuat dan dipakai","Mengenali keterampilan yang tetap bernilai di tengah otomasi","Memakai AI sebagai alat kerja yang mempercepat, bukan menggantikan berpikir","Menyusun kriteria memilih software saat tool lama berubah atau hilang"],
  gejala=["Tool yang dulu jadi andalan tiba-tiba berbayar, berubah fitur, atau ditutup.","Lowongan kerja mulai meminta kombinasi keterampilan baru: AI, data, dan penalaran.","Output AI cepat jadi, tetapi sering perlu diperiksa ulang sebelum dipakai."],
  dampak=["Keterampilan lama menyusut nilainya lebih cepat dari perkiraan.","Mahasiswa lulus dengan portofolio yang tidak cocok dengan kebutuhan industri.","Ketergantungan pada satu tool membuat kerja rentan saat layanan berubah."],
  prinsip=["AI mempercepat kerja, manusia tetap pemilik keputusan.","Keterampilan yang tahan perubahan: berpikir kritis, menulis, dan memahami masalah.","Selalu punya alternatif: jangan bergantung pada satu software."],
  steps=[
   dict(t="Memetakan keterampilan yang tahan perubahan",
        apa="Buat daftar keterampilanmu saat ini, lalu tandai mana yang paling mudah digantikan otomasi dan mana yang justru makin bernilai.",
        cara=["Tulis 10 keterampilan utama yang kamu pakai di kuliah dan kerja.","Beri skor 1–5: seberapa mudah digantikan AI?","Pilih 3 keterampilan bernilai tinggi untuk dilatih 30 hari ke depan."],
        contoh="Menulis rapi dan cepat bisa dibantu AI, tetapi kemampuan memutuskan apa yang layak ditulis tetap milikmu."),
   dict(t="Memakai AI sebagai alat kerja, bukan pengganti berpikir",
        apa="AI paling berguna untuk mempercepat langkah mekanis: draft, ringkas, cari pola. Keputusan, verifikasi, dan tanggung jawab tetap di tanganmu.",
        cara=["Tentukan dulu hasil yang kamu mau sebelum membuka AI.","Minta AI membuat beberapa opsi, lalu pilih dan perbaiki sendiri.","Catat bagian mana yang kamu ubah agar belajar dari prosesnya."],
        contoh="Untuk laporan: minta kerangka, isi dengan datamu sendiri, lalu minta AI mengkritik struktur argumenmu."),
   dict(t="AI tool selection checklist untuk memilih software",
        apa="Saat tool lama berubah, gunakan kriteria tetap agar tidak asal pindah. Nilai tool baru dari kebutuhan, bukan dari tren.",
        cara=["Tulis kebutuhan inti: apa yang wajib bisa dilakukan?","Bandingkan 2–3 alternatif: harga, ekspor data, dan kemudahan belajar.","Uji coba 7 hari sebelum memindahkan semua pekerjaan."],
        contoh="Sebelum pindah aplikasi catatan, pastikan data lama bisa diekspor dan tersedia versi gratis untuk cadangan."),
  ],
  alat="AI tool selection checklist",
  alat_intro="Gunakan daftar ini setiap kali mempertimbangkan tool baru atau pengganti.",
  alat_items=["Kebutuhan inti sudah ditulis dalam satu kalimat","Ada minimal dua alternatif yang dibandingkan","Data lama bisa diekspor dengan format umum","Harga dan batas paket gratis dipahami","Sudah dicoba 7 hari pada pekerjaan nyata","Ada rencana cadangan jika tool ditutup"],
  latihan=["Buat peta keterampilan pribadi: 10 keterampilan, skor kerentanan otomasi, dan 3 yang mau dilatih.","Ambil satu tugas nyata, kerjakan dengan bantuan AI, lalu tulis 5 hal yang kamu perbaiki manual.","Bandingkan dua tool sejenis dengan checklist di halaman sebelumnya."],
  refleksi=["Keterampilan apa yang paling saya takutkan tergeser, dan apa buktinya?","Di tugas terakhir, bagian mana yang saya serahkan ke AI tanpa memeriksa?"],
  cek="Saya punya cara memilih software dan memakai AI untuk kerja.",
  ceklist=["Saya bisa menyebut 3 keterampilan yang tahan otomasi","Saya memakai AI untuk mempercepat, lalu memeriksa hasilnya","Saya punya kriteria memilih software pengganti","Saya sudah mencoba satu tool baru minggu ini"],
  rangkuman=["AI menggeser isi pekerjaan, bukan hanya jumlahnya.","Alat bisa diganti; cara berpikir dan kriteria memilih yang bertahan.","Mulai dari satu tugas nyata, bukan dari daftar tool panjang."],
  next="Modul 02 — AI &amp; Learning Crisis: memakai AI tanpa melewatkan proses belajar."),

 dict(num="02", title="AI &amp; Learning Crisis", short="AI bisa mengurangi proses belajar mandiri kalau dipakai secara keliru.",
  tentang="AI membuat jawaban tersedia dalam hitungan detik. Kemudahan itu bisa mempercepat belajar, tetapi juga bisa membuat otot berpikir tidak pernah terlatih. Modul ini membahas cara memakai AI agar kemampuanmu benar-benar tumbuh.",
  tujuan=["Membedakan memakai AI untuk belajar dan memakai AI untuk menghindari belajar","Menerapkan belajar bertahap dengan AI sebagai tutor","Melatih kebiasaan memeriksa jawaban AI","Mengukur pemahaman sendiri sebelum lanjut materi"],
  gejala=["Tugas selesai cepat, tetapi saat ujian materi terasa asing.","Jawaban AI terasa meyakinkan sampai diminta menjelaskan ulang.","Belajar jadi aktivitas menyalin, bukan memahami."],
  dampak=["Pemahaman dangkal menumpuk dan menghambat materi lanjutan.","Kepercayaan diri berlebihan tanpa kemampuan nyata di belakangnya.","Ketergantungan pada jawaban instan saat AI tidak tersedia."],
  prinsip=["AI untuk menjelaskan, bukan untuk mengerjakan tugasmu.","Coba dulu sendiri, baru tanya AI setelah ada usaha.","Kalau tidak bisa menjelaskan dengan kata sendiri, berarti belum paham."],
  steps=[
   dict(t="Belajar bertahap dengan AI sebagai tutor, bukan penjawab",
        apa="Minta AI memandu lewat pertanyaan dan petunjuk, bukan langsung memberi jawaban akhir.",
        cara=["Tanya konsepnya, lalu minta contoh sederhana dan kasus sulit.","Minta AI memberi soal latihan sebelum memberi jawaban.","Tutup chat, lalu tulis ulang penjelasan dengan bahasamu sendiri."],
        contoh="Alih-alih “kerjakan soal ini”, minta “beri petunjuk langkah pertama tanpa jawaban”."),
   dict(t="Latihan berpikir kritis atas jawaban AI",
        apa="Setiap jawaban AI adalah draft. Tugasmu menguji: apakah logikanya nyambung, angkanya benar, ada sudut pandang yang hilang?",
        cara=["Minta AI menyebut asumsi yang dipakai.","Cari satu sumber luar untuk memeriksa klaim utama.","Tanyakan versi sebaliknya: apa argumen yang menentang?"],
        contoh="Untuk ringkasan jurnal, cek apakah kesimpulan di ringkasan AI benar-benar ada di teks asli."),
   dict(t="Evaluasi pemahaman sendiri sebelum lanjut materi",
        apa="Sebelum pindah topik, uji pemahaman dengan recall aktif dan soal tanpa bantuan.",
        cara=["Tutup catatan, tulis 5 poin penting dari ingatan.","Kerjakan 2 soal tanpa AI, baru bandingkan.","Tandai materi yang belum lulus untuk diulang besok."],
        contoh="Jika hanya bisa mengenali jawaban saat melihat pilihan, berarti belum cukup untuk lanjut."),
  ],
  alat="Critical thinking checklist",
  alat_intro="Tempel di depan meja atau simpan sebagai catatan sebelum mengumpulkan tugas.",
  alat_items=["Saya sudah mencoba soal ini sebelum bertanya ke AI","Saya bisa menjelaskan jawaban dengan kata sendiri","Klaim utama sudah dicek ke minimal satu sumber asli","Saya tahu asumsi yang dipakai jawaban ini","Saya menuliskan bagian mana yang saya ubah sendiri","Saya menyimpan catatan apa yang dipelajari hari ini"],
  latihan=["Ambil satu konsep sulit, minta AI menjelaskan 3 cara berbeda, lalu tulis ringkasan sendiri.","Kerjakan satu soal lama tanpa AI, lalu bandingkan dengan jawaban lama.","Buat 5 kartu tanya-jawab dari materi minggu ini untuk diuji besok."],
  refleksi=["Kapan terakhir kali saya merasa cepat selesai tapi sebenarnya belum paham?","Bagian belajar mana yang paling ingin saya ambil kembali dari AI?"],
  cek="Saya memakai AI tanpa melewatkan proses belajar mandiri.",
  ceklist=["Saya mencoba sendiri dulu sebelum bertanya ke AI","Saya bisa menjelaskan materi tanpa membuka chat","Saya memeriksa minimal satu klaim AI ke sumber asli","Saya menjadwalkan ulang materi yang belum lulus"],
  rangkuman=["AI mempercepat belajar hanya jika kamu tetap mengerjakan bagian berpikirnya.","Minta petunjuk, bukan jawaban; uji jawaban, jangan disalin.","Pemahaman diukur dengan menjelaskan ulang, bukan dengan merasa familiar."],
  next="Modul 03 — AI &amp; Research Integrity: memeriksa sumber, sitasi, dan etika riset."),

 dict(num="03", title="AI &amp; Research Integrity", short="Plagiarisme, referensi palsu, dan ketidakakuratan hasil AI.",
  tentang="AI bisa menulis referensi yang terlihat sempurna tetapi tidak pernah ada. Modul ini membahas cara memverifikasi klaim, memeriksa referensi, menulis sitasi, dan memakai AI secara etis dalam tugas serta penelitian.",
  tujuan=["Melacak sumber asli setiap klaim yang masuk ke tulisanmu","Memeriksa referensi hasil AI satu per satu","Menulis sitasi dan catatan penggunaan AI secara jujur","Membedakan bantuan yang etis dan yang melanggar integritas akademik"],
  gejala=["Daftar pustaka rapi, tetapi judul dan penulisnya tidak bisa ditemukan.","Kutipan terdengar meyakinkan tanpa nomor halaman atau tautan.","Tugas terasa selesai, tetapi kamu tidak tahu dari mana klaimnya."],
  dampak=["Tuduhan plagiarisme atau fabrikasi referensi yang merusak reputasi akademik.","Argumen skripsi berdiri di atas sumber yang tidak bisa dipertahankan.","Kepercayaan dosen pada seluruh pekerjaanmu ikut turun."],
  prinsip=["Setiap klaim harus bisa dilacak ke sumber yang benar-benar ada.","AI boleh membantu merangkum, tidak boleh menggantikan sumber.","Catat penggunaan AI seperti mencatat alat bantu penelitian lain."],
  steps=[
   dict(t="Melacak sumber asli setiap klaim",
        apa="Untuk setiap klaim penting, simpan tautan atau PDF sumbernya sejak awal. Jangan andalkan ingatan atau ringkasan AI.",
        cara=["Buka sumber asli, cari kalimat atau angka yang dikutip.","Simpan tautan, penulis, tahun, dan halaman di catatan.","Tandai klaim yang belum punya sumber sebelum lanjut menulis."],
        contoh="Jika AI menyebut sebuah statistik, cari laporan aslinya dan kutip halaman yang tepat."),
   dict(t="Memeriksa referensi yang dihasilkan AI satu per satu",
        apa="AI bisa mengarang judul, penulis, jurnal, dan DOI. Perlakukan setiap referensi sebagai dugaan yang belum terbukti.",
        cara=["Cari judul dan penulis di Google Scholar atau basis data kampus.","Buka DOI atau tautannya; jika gagal, anggap tidak ada.","Ganti referensi palsu dengan sumber asli yang benar-benar mendukung klaim."],
        contoh="Referensi dengan tahun dan jurnal masuk akal tetap dicurigai sampai tautannya terbuka."),
   dict(t="Menulis sitasi dan catatan penggunaan AI secara etis",
        apa="Ikuti aturan kampus atau jurnal tentang penggunaan AI, dan catat di bagian metode atau ucapan terima kasih.",
        cara=["Cek pedoman akademik tentang batas bantuan AI.","Tulis pernyataan singkat: alat apa, untuk apa, bagian mana.","Simpan riwayat prompt penting jika diperlukan untuk verifikasi."],
        contoh="“Draf awal disusun dengan bantuan AI, kemudian diverifikasi dan ditulis ulang oleh penulis.”"),
  ],
  alat="Research verification checklist",
  alat_intro="Jalankan sebelum mengumpulkan tugas atau bab skripsi.",
  alat_items=["Setiap klaim utama punya sumber yang bisa dibuka","Referensi AI sudah dicari satu per satu di basis data","DOI atau tautan sudah dicek aktif","Kutipan cocok dengan teks halaman aslinya","Penggunaan AI sudah dicatat sesuai pedoman kampus","Daftar pustaka memakai gaya sitasi yang diminta"],
  latihan=["Ambil 5 referensi dari draf terakhirmu, buka satu per satu, dan tandai yang tidak bisa diverifikasi.","Ubah 3 klaim tanpa sumber menjadi klaim yang punya tautan halaman.","Tulis pernyataan penggunaan AI untuk tugas terakhirmu dalam 2 kalimat."],
  refleksi=["Apakah saya pernah mengutip sesuatu tanpa membuka sumber aslinya?","Bagaimana saya akan membuktikan klaim utama saya jika ditanya dosen?"],
  cek="Saya memverifikasi referensi dan sitasi sebelum mengumpulkan tugas.",
  ceklist=["Saya membuka sumber asli untuk setiap klaim utama","Saya tidak memasukkan referensi yang tidak bisa ditemukan","Saya mencatat penggunaan AI di tugas saya","Saya memakai gaya sitasi yang diminta"],
  rangkuman=["Referensi AI harus dianggap dugaan sampai terbukti ada.","Lacak sumber sejak menulis draf, bukan di akhir.","Integritas dibangun dari catatan kecil yang jujur."],
  next="Modul 04 — Cybersecurity &amp; Data Leakage: menjaga akun dan data pribadi."),

 dict(num="04", title="Cybersecurity &amp; Data Leakage", short="Kebocoran kode dan risiko keamanan sistem digital.",
  tentang="Data pribadi, akun kampus, dan berkas tugas adalah target yang nyata. Modul ini membahas kebiasaan keamanan dasar: password kuat, autentikasi dua langkah, izin aplikasi, dan mengenali tanda kebocoran.",
  tujuan=["Mengelola password dan autentikasi dua langkah dengan benar","Mengenali pola kebocoran data dan kode yang sering terjadi","Memeriksa izin aplikasi sebelum memberikan data","Menyusun kebiasaan keamanan harian yang sederhana"],
  gejala=["Memakai satu password yang sama di banyak akun.","Mengklik tautan login dari pesan yang tidak diminta.","Memberi izin kontak, lokasi, atau berkas ke aplikasi yang tidak jelas."],
  dampak=["Satu kebocoran membuka akses ke email, kampus, dan dompet digital.","Data pribadi dipakai untuk penipuan atau pengambilalihan akun.","Berkas penelitian dan tugas hilang atau disalahgunakan."],
  prinsip=["Password unik per akun, disimpan di pengelola password.","Autentikasi dua langkah aktif di semua akun penting.","Jika ragu memberi izin atau data, jangan diberi."],
  steps=[
   dict(t="Mengelola password dan autentikasi dua langkah",
        apa="Gunakan password manager dan 2FA. Satu akun bocor tidak boleh berarti akun lain ikut terbuka.",
        cara=["Buat password panjang dan unik untuk tiap akun lewat password manager.","Aktifkan 2FA di email, kampus, dan layanan keuangan.","Simpan kode pemulihan di tempat luring yang aman."],
        contoh="Password manager mengisi otomatis, jadi kamu tidak perlu menghafal atau memakai ulang password."),
   dict(t="Mengenali risiko kebocoran data dan kode",
        apa="Kebocoran sering terjadi lewat tautan phishing, aplikasi palsu, atau kode yang tertulis di tempat umum.",
        cara=["Periksa alamat pengirim dan domain sebelum login.","Jangan pernah mengirim kode OTP atau kode pemulihan ke siapa pun.","Cek apakah emailmu muncul di daftar kebocoran dan ganti password."],
        contoh="Pesan “akun akan diblokir, login sekarang” adalah pola klasik yang perlu dicurigai."),
   dict(t="Memeriksa izin aplikasi dan situs sebelum memberi data",
        apa="Aplikasi sering meminta izin lebih banyak dari yang dibutuhkan. Berikan akses seminimal mungkin.",
        cara=["Tinjau izin aplikasi di pengaturan ponsel dan akun Google.","Cabut akses aplikasi yang tidak dipakai.","Hanya isi data pribadi di situs yang alamatnya jelas dan tepercaya."],
        contoh="Aplikasi catatan tidak perlu akses kontak atau lokasi untuk berfungsi."),
  ],
  alat="Digital security checklist",
  alat_intro="Jalankan sekali sekarang, lalu ulangi setiap tiga bulan.",
  alat_items=["Password unik untuk email dan akun kampus","Password manager terpasang dan dipakai","2FA aktif di semua akun penting","Kode pemulihan disimpan luring","Izin aplikasi di ponsel sudah ditinjau","Email sudah dicek di layanan kebocoran data"],
  latihan=["Pasang password manager, lalu ganti dua password terlemahmu hari ini.","Aktifkan 2FA di akun kampus atau email utama dan simpan kode pemulihan.","Buka pengaturan ponsel dan cabut izin aplikasi yang tidak dipakai."],
  refleksi=["Akun mana yang paling parah kalau bocor, dan apakah sudah dilindungi 2FA?","Izin aplikasi apa yang selama ini saya berikan tanpa berpikir?"],
  cek="Saya mengelola password dan melindungi data pribadi di aplikasi.",
  ceklist=["Password penting saya unik dan tersimpan di manager","2FA aktif di email dan akun kampus","Saya tidak pernah membagikan kode OTP","Izin aplikasi saya tinjau secara berkala"],
  rangkuman=["Keamanan digital adalah kebiasaan, bukan satu aplikasi.","Password unik + 2FA mencegah satu kebocoran menjadi bencana.","Data dan izin harus diberikan seminimal mungkin."],
  next="Modul 05 — AI &amp; Energy Crisis: memakai teknologi secukupnya dan berkelanjutan."),

 dict(num="05", title="AI &amp; Energy Crisis", short="Konsumsi energi pusat data AI dan dampak lingkungannya.",
  tentang="Setiap permintaan AI memakai listrik dan air di pusat data. Modul ini membahas jejak energi digital, cara memakai teknologi secara efisien, dan kebiasaan yang lebih berkelanjutan tanpa berhenti memanfaatkan teknologi.",
  tujuan=["Memahami jejak energi di balik layanan digital dan AI","Mengenali permintaan yang boros dan yang efisien","Mengukur dan mengurangi pemakaian yang tidak perlu","Membangun kebiasaan digital yang lebih berkelanjutan"],
  gejala=["Mengirim banyak prompt mirip hanya karena malas menyunting.","Menyimpan video dan berkas besar di cloud selamanya tanpa pernah dibuka.","Menganggap AI bebas biaya lingkungan karena gratis dipakai."],
  dampak=["Permintaan kecil yang dikalikan jutaan pengguna membebani listrik dan air.","Biaya layanan naik dan akses gratis makin dibatasi.","Kebiasaan boros ikut terbawa ke tempat kerja."],
  prinsip=["Pakai AI untuk pekerjaan yang benar-benar butuh bantuan AI.","Satu prompt yang baik lebih hemat daripada sepuluh prompt coba-coba.","Simpan yang perlu, hapus yang tidak; data pun punya jejak."],
  steps=[
   dict(t="Memahami jejak energi di balik setiap permintaan AI",
        apa="Latihan AI dan pemakaian layanan digital memerlukan listrik di pusat data. Jejaknya bertambah seiring jumlah permintaan, ukuran model, dan data yang diproses.",
        cara=["Catat berapa banyak prompt AI yang kamu kirim dalam sehari.","Bedakan tugas ringan (ringkas, ubah gaya) dan tugas berat (analisis panjang).","Pilih model atau tool paling ringan yang cukup untuk tugasmu."],
        contoh="Meringkas catatan 1 halaman tidak perlu model terbesar yang tersedia."),
   dict(t="Memakai teknologi secara efisien dan secukupnya",
        apa="Efisiensi berarti menyiapkan pertanyaan dengan baik, memakai ulang hasil, dan mematikan yang tidak dipakai.",
        cara=["Tulis konteks lengkap sekali, hindari mengirim ulang berulang.","Simpan jawaban berguna di catatan agar tidak bertanya lagi.","Matikan streaming dan unggahan otomatis saat tidak diperlukan."],
        contoh="Gabungkan lima pertanyaan terkait dalam satu prompt yang terstruktur."),
   dict(t="Kebiasaan digital yang lebih berkelanjutan",
        apa="Kebiasaan kecil yang konsisten lebih berdampak daripada tindakan besar sesekali.",
        cara=["Bersihkan berkas duplikat dan folder unduhan tiap bulan.","Hapus akun dan langganan yang tidak dipakai.","Pilih kualitas standar untuk video yang cukup ditonton sekali."],
        contoh="Menghapus 100 foto duplikat mengurangi penyimpanan yang harus dijaga pusat data."),
  ],
  alat="AI usage efficiency tracker",
  alat_intro="Isi selama satu minggu untuk melihat pola pemakaianmu.",
  alat_items=["Saya mencatat jumlah prompt AI harian","Saya menggabungkan pertanyaan terkait dalam satu prompt","Saya memakai ulang jawaban yang tersimpan","Saya memilih tool paling ringan yang cukup","Saya membersihkan berkas duplikat minggu ini","Saya mematikan unggahan otomatis yang tidak perlu"],
  latihan=["Catat semua prompt AI-mu selama tiga hari dan tandai mana yang bisa digabung.","Rapikan satu folder cloud: hapus duplikat dan berkas yang tidak pernah dibuka.","Ganti satu kebiasaan boros (misalnya streaming kualitas tertinggi) selama seminggu."],
  refleksi=["Berapa banyak permintaan digital saya yang sebenarnya bisa dihindari?","Apa satu kebiasaan kecil yang bisa saya ubah tanpa mengganggu produktivitas?"],
  cek="Saya sadar jejak energi AI dan memakai teknologi secukupnya.",
  ceklist=["Saya menggabungkan pertanyaan AI agar tidak berulang","Saya memilih tool yang sesuai kebutuhan","Saya membersihkan berkas yang tidak terpakai","Saya mematikan fitur yang boros daya"],
  rangkuman=["Jejak energi AI nyata dan bertambah seiring pemakaian.","Efisiensi dimulai dari prompt yang jelas dan pemakaian ulang.","Kebiasaan kecil yang konsisten lebih berarti daripada aksi sesekali."],
  next="Modul 06 — AI Market &amp; Investment Uncertainty: membaca tren tanpa ikut spekulasi."),

 dict(num="06", title="AI Market &amp; Investment Uncertainty", short="Ketidakpastian ekonomi dan investasi di industri AI.",
  tentang="Berita AI bergerak cepat dan sering bercampur antara fakta, prediksi, dan spekulasi. Modul ini membahas cara membaca tren industri, menilai risiko, dan mengambil keputusan keuangan secara lebih tenang.",
  tujuan=["Membedakan berita pasar, opini, dan spekulasi","Membaca tren industri AI tanpa ikut arus","Mengevaluasi risiko sebelum mengambil keputusan","Menyusun kerangka keputusan yang tidak bergantung pada hype"],
  gejala=["Ikut membeli atau mencoba sesuatu hanya karena ramai dibicarakan.","Menganggap semua berita teknologi sebagai peluang investasi.","Tidak bisa menjelaskan alasan di balik keputusan keuangan sendiri."],
  dampak=["Kerugian finansial karena keputusan yang terburu-buru.","Waktu dan fokus teralih oleh tren yang tidak relevan dengan tujuanmu.","Kepercayaan pada informasi menurun karena terus mengejar hype."],
  prinsip=["Pisahkan fakta, prediksi, dan opini sebelum mengambil keputusan.","Risiko yang tidak bisa dijelaskan adalah risiko yang harus dihindari.","Tujuan jangka panjang mengalahkan berita jangka pendek."],
  steps=[
   dict(t="Membaca tren industri tanpa ikut arus",
        apa="Tren yang berguna adalah yang bisa dijelaskan dampaknya pada pekerjaan atau keahlianmu, bukan sekadar yang ramai.",
        cara=["Ikuti 3 sumber tepercaya, bukan puluhan akun media sosial.","Untuk setiap tren, tulis: apa yang berubah, untuk siapa, kapan.","Hubungkan tren dengan keterampilan yang bisa kamu pelajari."],
        contoh="Tren “AI agent” relevan jika kamu bisa menyebut tugas konkret yang jadi lebih cepat."),
   dict(t="Mengevaluasi risiko sebelum mengambil keputusan",
        apa="Sebelum keputusan keuangan atau karier, tulis skenario terbaik, terburuk, dan paling mungkin.",
        cara=["Tentukan berapa yang siap kamu kehilangan tanpa mengganggu hidup.","Cek apakah keputusan bisa dibatalkan tanpa biaya besar.","Tunda keputusan besar 48 jam setelah membaca berita ramai."],
        contoh="Jangan menaruh uang kuliah atau dana darurat pada instrumen yang belum kamu pahami."),
   dict(t="Membedakan berita pasar dan spekulasi",
        apa="Berita yang baik menyebut sumber data dan konteks. Spekulasi biasanya memakai kata “bisa”, “akan”, dan target tanpa dasar.",
        cara=["Cari angka dan sumber aslinya sebelum percaya klaim.","Periksa siapa yang diuntungkan jika kamu percaya berita itu.","Catat prediksi yang meleset untuk mengukur kredibilitas sumber."],
        contoh="“Saham AI naik karena laporan pendapatan” berbeda dari “saham AI pasti naik minggu depan”."),
  ],
  alat="Technology trend analysis worksheet",
  alat_intro="Gunakan untuk satu tren yang sedang kamu pertimbangkan.",
  alat_items=["Sumber tren sudah dicek ke laporan aslinya","Saya bisa menjelaskan dampaknya pada keahlian saya","Skenario terburuk sudah ditulis","Keputusan bisa ditunda tanpa kerugian","Saya tahu siapa yang diuntungkan dari narasi ini","Keputusan sesuai tujuan jangka panjang saya"],
  latihan=["Pilih satu berita AI minggu ini dan pisahkan fakta, prediksi, serta opininya.","Tulis skenario terbaik dan terburuk untuk satu keputusan keuangan kecil.","Kurangi sumber berita teknologi yang kamu ikuti menjadi tiga yang paling tepercaya."],
  refleksi=["Keputusan apa yang saya ambil karena ramai, bukan karena alasan jelas?","Berapa lama saya bisa menunda keputusan besar tanpa kehilangan apa pun?"],
  cek="Saya bisa membaca tren AI tanpa ikut spekulasi investasi.",
  ceklist=["Saya memeriksa sumber asli sebelum percaya tren","Saya menulis skenario risiko sebelum memutuskan","Saya tidak memakai dana penting untuk spekulasi","Saya membatasi sumber informasi yang saya ikuti"],
  rangkuman=["Tren berguna jika bisa dihubungkan dengan keahlian dan tujuanmu.","Tulis risiko sebelum memutuskan; tunda keputusan besar.","Kredibilitas sumber diukur dari prediksi yang terbukti."],
  next="Modul 07 — Cloud Infrastructure Disruption: siap saat layanan cloud gangguan."),

 dict(num="07", title="Cloud Infrastructure Disruption", short="Gangguan layanan cloud dapat menghambat akses aplikasi dan website.",
  tentang="Tugas, catatan, dan jadwal kini bergantung pada layanan cloud. Saat layanan gangguan, yang menentukan adalah seberapa siap kamu. Modul ini membahas backup berlapis dan rencana kontinuitas sederhana.",
  tujuan=["Memahami titik rawan saat layanan cloud gangguan","Menerapkan backup berlapis: cloud, lokal, fisik","Menyiapkan salinan offline untuk berkas penting","Menyusun rencana kontinuitas saat layanan gangguan"],
  gejala=["Semua berkas kuliah hanya ada di satu layanan cloud.","Tidak tahu harus mengerjakan apa saat internet atau aplikasi mati.","Baru sadar pentingnya backup setelah data hilang."],
  dampak=["Tugas mendekati tenggat tidak bisa diakses tepat saat dibutuhkan.","Berkas penelitian hilang tanpa salinan yang bisa dipulihkan.","Aktivitas harian berhenti total karena satu layanan gangguan."],
  prinsip=["Satu salinan bukan backup: minimal dua lokasi berbeda.","Berkas penting harus bisa dibuka tanpa internet.","Rencana kontinuitas ditulis sebelum gangguan terjadi."],
  steps=[
   dict(t="Backup berlapis: cloud, lokal, dan fisik",
        apa="Simpan berkas penting di lebih dari satu tempat dan lebih dari satu jenis media.",
        cara=["Sinkronkan dokumen utama ke cloud dan ke komputer lokal.","Buat salinan di drive eksternal atau flashdisk tiap bulan.","Uji pulihkan satu berkas untuk memastikan backup berfungsi."],
        contoh="Skripsi ada di cloud, di laptop, dan di flashdisk yang disimpan terpisah."),
   dict(t="Menyiapkan salinan offline untuk berkas penting",
        apa="Berkas yang harus bisa diakses kapan pun disimpan dalam format umum yang terbuka tanpa aplikasi khusus.",
        cara=["Simpan dokumen penting sebagai PDF dan format asli.","Unduh materi kuliah minggu ini ke folder offline.","Pastikan ada charger dan cadangan daya untuk perangkatmu."],
        contoh="Daftar kontak penting, jadwal ujian, dan berkas skripsi tersedia offline di ponsel."),
   dict(t="Rencana kontinuitas saat layanan gangguan",
        apa="Tulis apa yang akan kamu lakukan jika layanan utama mati: ke mana pindah, apa yang dikerjakan lebih dulu.",
        cara=["Tentukan alternatif untuk layanan utama: email, penyimpanan, kelas online.","Tulis urutan pekerjaan prioritas saat gangguan.","Simpan kontak penting dosen dan admin di luar layanan utama."],
        contoh="Jika kelas online down, pengumuman dicari di grup kelas dan materi diunduh sebelumnya."),
  ],
  alat="Digital backup checklist",
  alat_intro="Gunakan sebagai audit cadangan pribadi setiap bulan.",
  alat_items=["Berkas penting ada di cloud dan lokal","Ada salinan fisik terpisah (drive/flashdisk)","Pulihkan satu berkas sudah pernah diuji","Materi kuliah minggu ini tersedia offline","Kontak penting tersimpan di luar layanan utama","Rencana kontinuitas tertulis dan diketahui"],
  latihan=["Buat salinan flashdisk untuk 10 berkas terpentingmu hari ini.","Uji pulihkan satu berkas dari backup cloud ke laptop.","Tulis rencana kontinuitas satu halaman untuk minggu ujian."],
  refleksi=["Kalau cloud utama mati besok, pekerjaan apa yang langsung terhenti?","Kapan terakhir kali saya benar-benar mencoba memulihkan backup?"],
  cek="Saya punya backup berkas penting dan rencana saat cloud gangguan.",
  ceklist=["Berkas penting saya ada di minimal dua lokasi","Saya pernah menguji proses pemulihan","Materi penting tersedia offline","Saya punya rencana jika layanan utama gangguan"],
  rangkuman=["Backup berarti lebih dari satu salinan di lokasi berbeda.","Berkas penting harus bisa dibuka tanpa internet.","Rencana kontinuitas ditulis sebelum dibutuhkan."],
  next="Penutup — Personal Digital Resilience Action Plan: merangkai semua modul menjadi rencana 30 hari."),
]

NAV = ["Tentang Modul", "Masalah", "Dampak", "Panduan Inti", "Langkah 1", "Langkah 2", "Langkah 3", "Alat Kerja", "Latihan", "Checklist", "Rangkuman"]

def footer(num, label="DIGITAL SURVIVAL KIT · DIGITALMINDS"):
    return f'<div class="footer"><span>{label}</span><span>{num}</span></div>'

def cover_page(m, eyebrow=None, big=False):
    eyebrow = eyebrow or f'MODUL {m["num"]} · 7 MODUL'
    num_block = f'<div class="bignum">{m["num"]}</div>' if big else ''
    return f'''<section class="page cover"><div class="topbar"></div>
  <div><img class="logo" src="{LOGO}"></div>
  <div>
    <div class="eyebrow">{eyebrow}</div>
    <h1>{m["title"]}</h1>
    <div class="stripe" style="margin-top:8mm"></div>
    <p class="sub">{m["short"]}</p>
  </div>
  <div class="meta"><span class="badge">DigitalMinds</span><span>Since 2026</span><span>Edisi Mahasiswa</span></div>
</section>'''

def mod_pages(m, with_cover=True):
    pages = []
    if with_cover:
        pages.append(cover_page(m))
    # tentang
    tujuan = ''.join(f'<div class="item"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(m["tujuan"]))
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[0].upper()}</div>
  <h2>Tentang Modul Ini</h2><div class="rule"></div>
  <p class="lead">{m["tentang"]}</p>
  <div class="block"><div class="label">Yang akan kamu pelajari</div><div class="list">{tujuan}</div></div>
  <div class="note">Estimasi waktu: 25–35 menit baca, ditambah 30 menit untuk latihan di halaman akhir.</div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # masalah
    gejala = ''.join(f'<div class="item"><b>!</b><span>{g}</span></div>' for g in m["gejala"])
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[1].upper()}</div>
  <h2>Masalah</h2><div class="rule"></div>
  <p class="lead">{m["short"]}</p>
  <div class="block"><div class="label">Tanda yang perlu dikenali</div><div class="list">{gejala}</div></div>
  <div class="warn">Masalah ini jarang terasa mendesak sampai muncul saat kamu benar-benar membutuhkannya.</div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # dampak
    dampak = ''.join(f'<div class="item"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(m["dampak"]))
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[2].upper()}</div>
  <h2>Dampak Kalau Dibiarkan</h2><div class="rule"></div>
  <p class="lead">Apa yang terjadi jika masalah di modul ini tidak ditangani?</p>
  <div class="list">{dampak}</div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # panduan inti
    prinsip = ''.join(f'<div class="item"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(m["prinsip"]))
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[3].upper()}</div>
  <h2>Panduan Inti</h2><div class="rule"></div>
  <p class="lead">{m["tentang"]}</p>
  <div class="block"><div class="label">Tiga prinsip</div><div class="list">{prinsip}</div></div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # langkah 1-3
    for i, s in enumerate(m["steps"]):
        cara = ''.join(f'<div class="item"><b>{j+1}</b><span>{c}</span></div>' for j, c in enumerate(s["cara"]))
        pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="stepnum">{i+1}</div>
  <div class="kicker">MODUL {m["num"]} · {NAV[4+i].upper()}</div>
  <h2>{s["t"]}</h2><div class="rule"></div>
  <p class="lead">{s["apa"]}</p>
  <div class="block"><div class="label">Cara melakukannya</div><div class="list">{cara}</div></div>
  <div class="note"><b>Contoh:</b> {s["contoh"]}</div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # alat kerja
    rows = ''.join(f'<div class="checkrow"><div class="box"></div><span>{x}</span></div>' for x in m["alat_items"])
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[7].upper()}</div>
  <h2>Alat Kerja</h2><div class="rule"></div>
  <p class="lead">{m["alat"]} — {m["alat_intro"]}</p>
  <div>{rows}</div>
  <div class="tool"><div class="ico">✓</div><div><div class="t1">Alat kerja</div><div class="t2">{m["alat"]}</div></div></div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # latihan & refleksi
    lat = ''.join(f'<div class="item"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(m["latihan"]))
    ref = ''.join(f'<div class="block"><div class="label">Pertanyaan refleksi</div><p>{q}</p><div class="fill"></div></div>' for q in m["refleksi"])
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[8].upper()}</div>
  <h2>Latihan &amp; Refleksi</h2><div class="rule"></div>
  <div class="block"><div class="label">Latihan</div><div class="list">{lat}</div></div>
  {ref}
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # checklist
    cek = ''.join(f'<div class="checkrow"><div class="box"></div><span>{x}</span></div>' for x in m["ceklist"])
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[9].upper()}</div>
  <h2>Checklist Evaluasi</h2><div class="rule"></div>
  <div class="note"><b>Target modul:</b> {m["cek"]}</div>
  <div class="block"><div class="label">Centang yang sudah kamu lakukan</div>{cek}</div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    # rangkuman
    rang = ''.join(f'<div class="item"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(m["rangkuman"]))
    pages.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">MODUL {m["num"]} · {NAV[10].upper()}</div>
  <h2>Rangkuman &amp; Langkah Berikutnya</h2><div class="rule"></div>
  <div class="list">{rang}</div>
  <div class="tool" style="margin-top:8mm"><div class="ico">→</div><div><div class="t1">Selanjutnya</div><div class="t2">{m["next"]}</div></div></div>
  {footer("MODUL " + m["num"] + " / 07")}
</section>''')
    return pages

def doc(pages, title):
    return f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>' + "\n".join(pages) + '</body></html>'

# 1) 7 cover
for m in M:
    html = doc([cover_page(m)], f'Cover Modul {m["num"]}')
    open(os.path.join(OUT, f'cover-{m["num"]}.html'), 'w').write(html)

# 2) 7 modul (12 halaman: cover + 11)
for m in M:
    html = doc(mod_pages(m), f'Modul {m["num"]} - {m["title"]}')
    open(os.path.join(OUT, f'modul-{m["num"]}.html'), 'w').write(html)

# 3) buku lengkap
book = []
book.append(cover_page(dict(num="00", title="Digital <span>Survival Kit</span>", short="A Student's Guide to Navigating the AI-Driven Digital World — panduan bertahan dan beradaptasi di dunia digital yang berubah cepat."), eyebrow="GUIDEBOOK · 7 MODUL"))
# cara pakai
book.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">PEMBUKA</div>
  <h2>Cara Memakai Buku Ini</h2><div class="rule"></div>
  <p class="lead">Buku ini terdiri dari 7 modul. Setiap modul berisi masalah, dampak, panduan inti, tiga langkah praktis, alat kerja, latihan, checklist evaluasi, dan rangkuman.</p>
  <div class="block"><div class="label">Saran urutan</div><div class="list">
    <div class="item"><b>1</b><span>Baca satu modul per hari, jangan dilompati.<span class="sub">Setiap modul berdiri sendiri, tetapi saling menguatkan.</span></span></div>
    <div class="item"><b>2</b><span>Kerjakan latihan di halaman akhir sebelum lanjut.<span class="sub">Latihan yang dikerjakan lebih bernilai daripada dibaca.</span></span></div>
    <div class="item"><b>3</b><span>Centang checklist evaluasi untuk mengukur kesiapanmu.<span class="sub">Ulangi modul yang belum lulus sebulan kemudian.</span></span></div>
  </div></div>
  <div class="note">Semua alat kerja bisa disalin ke buku catatan atau dokumen digitalmu sendiri.</div>
  {footer("DIGITAL SURVIVAL KIT · DIGITALMINDS")}
</section>''')
# daftar isi
toc = ''.join(f'<div class="toc"><span><b>MODUL {m["num"]}</b>{m["title"]}</span><span>{m["short"]}</span></div>' for m in M)
book.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">DAFTAR ISI</div>
  <h2>Isi Buku</h2><div class="rule"></div>
  {toc}
  <div class="toc" style="border-bottom:none"><span><b>PENUTUP</b>Personal Digital Resilience Action Plan</span><span>Rencana 30 hari</span></div>
  {footer("DIGITAL SURVIVAL KIT · DIGITALMINDS")}
</section>''')
for m in M:
    book.extend(mod_pages(m, with_cover=True))
# penutup
book.append(f'''<section class="page"><div class="topbar"></div>
  <div class="kicker">PENUTUP</div>
  <h2>Personal Digital Resilience Action Plan</h2><div class="rule"></div>
  <p class="lead">Rangkai tujuh modul menjadi rencana 30 hari yang bisa kamu jalankan sendiri. Pilih satu tindakan kecil untuk setiap modul, lalu centang saat selesai.</p>
  <div>
    <div class="checkrow"><div class="box"></div><span>Minggu 1 — Modul 01 &amp; 02: petakan keterampilan, atur cara belajar dengan AI.</span></div>
    <div class="checkrow"><div class="box"></div><span>Minggu 2 — Modul 03 &amp; 04: audit referensi, pasang password manager dan 2FA.</span></div>
    <div class="checkrow"><div class="box"></div><span>Minggu 3 — Modul 05 &amp; 06: catat pemakaian AI, tulis satu analisis tren.</span></div>
    <div class="checkrow"><div class="box"></div><span>Minggu 4 — Modul 07: buat backup berlapis dan rencana kontinuitas.</span></div>
  </div>
  <div class="tool" style="margin-top:8mm"><div class="ico">✓</div><div><div class="t1">Alat kerja</div><div class="t2">Personal 30-day digital adaptation plan</div></div></div>
  {footer("DIGITAL SURVIVAL KIT · DIGITALMINDS")}
</section>''')
open(os.path.join(OUT, 'buku-digital-survival-kit.html'), 'w').write(doc(book, 'Digital Survival Kit — Buku Lengkap'))

print("ok", len(os.listdir(OUT)), "html files")
print("modul pages:", 1 + 11, "book pages:", len(book))
