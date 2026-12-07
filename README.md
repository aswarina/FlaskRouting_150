## Penjelasan Detail Kode (`app.py`)

- **Import Library**
  - `datetime` dipakai buat ngambil waktu saat ini pas user berhasil ngisi form login.
  - Dari `flask`, dipanggil `Flask` buat bikin aplikasinya, `render_template` buat nampilin file HTML dari folder `templates/`, `request` buat baca data yang masuk dari browser (form atau query URL), serta `redirect` dan `url_for` buat pindah halaman.

- **Inisialisasi Aplikasi (`app = Flask(__name__)`)**
  - Bikin objek utama Flask. Argumen `__name__` bantu Flask ngenalin lokasi root project dan folder `templates` secara otomatis.

- **Route Login (`/` dan `/login`)**
  - Satu fungsi `login()` dipasangkan ke dua URL (`/` dan `/login`), jadi mau buka halaman utama atau `/login` langsung, keduanya bakal masuk ke fungsi ini.
  - `methods=["GET", "POST"]` artinya route ini nerima akses biasa lewat browser (`GET`) sekaligus pengiriman data dari form (`POST`).
  - **Kalau method-nya `GET`**: artinya user baru buka halaman login, jadi langsung balikin `login.html` dengan `error=None` (belum ada pesan error).
  - **Kalau method-nya `POST`**: artinya user habis klik tombol submit di form.
    - `request.form.get("username", "").strip()` ngambil input `username` dari form (kalau nggak ada, default-nya `""`), lalu `.strip()` motong spasi kosong di depan dan belakang biar input `"   "` atau spasi nggak sengaja nggak lolos. Hal yang sama dilakukan ke `password`.
    - `if not username or not password:` ngecek apakah salah satu atau keduanya kosong setelah di-strip. Kalau kosong, render ulang `login.html` sambil ngirim pesan `"Username dan password wajib diisi ya!"`.
    - Kalau dua-duanya udah ada isinya, `datetime.now().strftime("%d/%m/%Y %H:%M:%S")` ngambil waktu sekarang lalu diformat jadi tanggal/bulan/tahun dan jam:menit:detik (contoh: `07/12/2026 12:30:00`).
    - `return redirect(url_for("user_profile", username=username, time=login_time))` ngelempar user ke route `user_profile` (`/user/<username>`) sambil nyisipin `time` sebagai query parameter di URL (misalnya `/user/awa?time=07%2F12%2F2026+12%3A30%3A00`). Pakai `url_for` lebih aman daripada nulis URL manual karena otomatis nyambung ke nama fungsinya.

- **Route Profil (`/user/<username>`)**
  - `<username>` di URL bakal ketangkap otomatis jadi argumen `username` pada fungsi `user_profile(username)`.
  - `request.args.get("time", "-")` ngambil nilai `time` dari bagian `?time=...` di URL. Kalau user buka `/user/awa` langsung tanpa parameter `time`, nilainya bakal fallback ke `"-"`.
  - `render_template("profile.html", username=username, login_time=login_time)` nampilin halaman profil sambil ngirim data `username` dan `login_time` ke HTML.

- **Menjalankan Server (`if __name__ == "__main__": app.run(debug=True)`)**
  - Memastikan server cuma jalan kalau file `app.py` dijalankan langsung (bukan pas di-import sebagai modul).
  - `debug=True` enak dipakai pas lagi ngoding karena server otomatis _reload_ pas file disimpan dan nampilin _traceback_ kalau ada error, tapi wajib dimatiin kalau udah _production_.

## Alur Singkat Saat Dipakai

1. Buka `http://127.0.0.1:5000/` -> muncul form di `login.html`.
2. Klik submit tapi masih kosong -> balik ke `login.html` dengan teks error.
3. Isi `username` dan `password` lalu submit -> waktu login tercatat -> di-_redirect_ ke `/user/<username>?time=...` -> tampil `profile.html`.

## Variabel yang Dikirim ke Template HTML

| File Template  | Variabel     | Keterangan                                                        |
| :------------- | :----------- | :---------------------------------------------------------------- |
| `login.html`   | `error`      | `None` saat awal buka, atau string pesan error kalau input kosong |
| `profile.html` | `username`   | Nama pengguna dari segmen URL `/user/<username>`                  |
| `profile.html` | `login_time` | String waktu login atau `"-"` kalau parameter `time` nggak ada    |
