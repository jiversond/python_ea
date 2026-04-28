# User Management API

Aplikasi User Management berbasis Flask dengan frontend HTML interaktif.

## 🚀 Fitur

- ✅ Tambah user baru
- ✅ Lihat daftar user
- ✅ Edit data user
- ✅ Hapus user
- ✅ Validasi input
- ✅ Error handling

## 📋 Requirement

- Python 3.8+
- Flask 2.3.3
- Flask-CORS 4.0.0
- Gunicorn 21.2.0

## 🛠️ Instalasi (Local)

1. **Clone atau download project**
```bash
cd python_ea
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Jalankan app**
```bash
python app.py
```

4. **Buka browser**
```
http://127.0.0.1:5000
```

## 🌐 Deploy ke Render

### Step 1: Upload ke GitHub

```bash
# Inisialisasi git
git init

# Add semua file
git add .

# Commit
git commit -m "Initial commit"

# Push ke GitHub (pastikan sudah buat repo di github.com)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy di Render

1. Buka [render.com](https://render.com)
2. Login dengan GitHub
3. Klik "New +" → "Web Service"
4. Pilih repository `python_ea`
5. Atur settings:
   - **Name**: `user-management-api`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free
6. Klik "Create Web Service"

### Step 3: Update Frontend URL

Setelah deploy, copy URL dari Render (contoh: `https://user-management-api.onrender.com`)

Edit file `index.html`, ubah:
```javascript
// Dari:
const API = "http://127.0.0.1:5000/users"

// Menjadi:
const API = "https://user-management-api.onrender.com/users"
```

### Step 4: Deploy Frontend ke Netlify (Optional)

1. Buka [netlify.com](https://netlify.com)
2. Drag-and-drop folder `python_ea` ke Netlify
3. Deploy instant! 🎉

## 📁 Struktur File

```
python_ea/
├── app.py              # Main Flask app
├── index.html          # Frontend
├── data.json          # Database (file-based)
├── requirements.txt   # Dependencies
├── render.yaml        # Render config
├── .gitignore         # Git ignore
└── README.md          # This file
```

## 🔧 Environment Variables

Untuk production, bisa tambahkan `.env`:
```
FLASK_ENV=production
```

## 📞 API Endpoints

| Method | Endpoint | Deskripsi |
|--------|----------|-----------|
| GET | `/users` | Ambil semua user |
| POST | `/users` | Tambah user baru |
| PUT | `/users/<id>` | Update user |
| DELETE | `/users/<id>` | Hapus user |
| GET | `/health` | Status check |

## 🚨 Troubleshooting

### Error: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Port sudah dipakai
```bash
# Ubah port di app.py atau jalankan:
python app.py
```

### CORS Error
Sudah dikonfigurasi di `app.py` dengan `CORS(app)`

## 📝 License

Free to use & modify

## 👨‍💻 Author

Created by Abraham J.B

---

**Selamat coding!** 🚀