# User Management App

Aplikasi manajemen user ini sekarang memakai:
- Frontend statis di Netlify
- Database Cloud Firestore
- Firebase JavaScript SDK langsung dari browser

Project ini tidak lagi membutuhkan Flask atau Render untuk alur utama.

## File Penting

```text
python_ea/
|-- index.html
|-- firebase-config.js
|-- firestore.rules
|-- netlify.toml
`-- README.md
```

## Setup Firebase

1. Buka Firebase Console
2. Buat project baru atau pakai project yang sudah ada
3. Masuk ke `Build` -> `Firestore Database`
4. Klik `Create database`
5. Pilih region database
6. Masuk ke `Project settings` -> `General`
7. Di bagian `Your apps`, buat `Web app`
8. Copy konfigurasi Firebase Web

Lalu isi file `firebase-config.js`:

```js
window.FIREBASE_CONFIG = {
  apiKey: "ISI_API_KEY",
  authDomain: "YOUR_PROJECT_ID.firebaseapp.com",
  projectId: "YOUR_PROJECT_ID",
  storageBucket: "YOUR_PROJECT_ID.firebasestorage.app",
  messagingSenderId: "ISI_MESSAGING_SENDER_ID",
  appId: "ISI_APP_ID"
}

window.FIREBASE_COLLECTION = "users"
```

## Firestore Rules

File `firestore.rules` sekarang dibuat lebih aman untuk collection `users`.

Isi sekarang:

```txt
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{userId} {
      allow read: if true;
      allow create: if isValidUser(request.resource.data);
      allow update: if isValidUser(request.resource.data);
      allow delete: if true;
    }
  }

  function isValidUser(data) {
    return data.keys().hasOnly(['nama', 'umur', 'createdAt', 'updatedAt']) &&
      data.nama is string &&
      data.nama.size() >= 1 &&
      data.nama.size() <= 100 &&
      data.umur is int &&
      data.umur >= 1 &&
      data.umur <= 150 &&
      (!('createdAt' in data) || data.createdAt is timestamp) &&
      (!('updatedAt' in data) || data.updatedAt is timestamp);
  }
}
```

Cara pasang rules:
1. Buka `Firestore Database`
2. Masuk ke tab `Rules`
3. Paste isi dari `firestore.rules`
4. Publish

Catatan:
- Rule ini sudah membatasi bentuk data dan validasi field
- User tidak bisa mengirim field sembarang di luar `nama`, `umur`, `createdAt`, dan `updatedAt`
- Untuk production yang lebih kuat tetap disarankan menambah Firebase Auth

## Jalankan Local

Karena sekarang frontend memakai module browser, jalankan dengan static server, jangan langsung double click file HTML.

Contoh:

```bash
python -m http.server 5500
```

Lalu buka:

```text
http://127.0.0.1:5500
```

## Deploy ke Netlify

1. Push project ke GitHub
2. Login ke Netlify
3. Klik `Add new site` -> `Import an existing project`
4. Pilih repository GitHub kamu
5. Build command kosongkan
6. Publish directory isi `.`
7. Deploy

File `netlify.toml` sudah disiapkan untuk static hosting.

## Cara Kerja Data

- Tambah user: simpan dokumen baru ke Firestore
- Edit user: update dokumen Firestore
- Hapus user: delete dokumen Firestore
- List user: baca collection `users`

Setiap dokumen user disimpan seperti ini:

```json
{
  "nama": "Abraham",
  "umur": 22
}
```

## Catatan

- `firebase-config.js` berisi config web app, ini bukan service account admin
- Service account JSON yang kamu punya untuk backend Flask tidak dipakai pada versi frontend-only ini
- File Python lama masih ada di project, tapi tidak dipakai untuk deployment Netlify + Firestore
