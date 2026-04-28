from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

DATA_FILE = 'data.json'

# ambil data dari file
def load_data():
    try:
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

# simpan data ke file
def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=2)

# GET semua user
@app.route('/users', methods=['GET'])
def get_users():
    try:
        data = load_data()
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# POST tambah user
@app.route('/users', methods=['POST'])
def add_user():
    try:
        data = load_data()
        new_user = request.json
        
        if not new_user or 'nama' not in new_user or 'umur' not in new_user:
            return jsonify({"error": "Nama dan umur harus ada"}), 400
        
        if not isinstance(new_user['nama'], str) or not new_user['nama'].strip():
            return jsonify({"error": "Nama tidak boleh kosong"}), 400
        
        try:
            umur = int(new_user['umur'])
            if umur < 1 or umur > 150:
                return jsonify({"error": "Umur harus antara 1-150"}), 400
        except (ValueError, TypeError):
            return jsonify({"error": "Umur harus berupa angka"}), 400

        new_user['id'] = max([u['id'] for u in data], default=0) + 1
        new_user['nama'] = new_user['nama'].strip()
        new_user['umur'] = umur
        data.append(new_user)

        save_data(data)
        return jsonify({"message": "User ditambahkan", "user": new_user}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        data = load_data()
        original_length = len(data)
        data = [u for u in data if u['id'] != user_id]
        
        if len(data) == original_length:
            return jsonify({"error": "User tidak ditemukan"}), 404

        save_data(data)
        return jsonify({"message": "User dihapus"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# PUT update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    try:
        data = load_data()
        updated = request.json
        
        if not updated or 'nama' not in updated or 'umur' not in updated:
            return jsonify({"error": "Nama dan umur harus ada"}), 400
        
        if not isinstance(updated['nama'], str) or not updated['nama'].strip():
            return jsonify({"error": "Nama tidak boleh kosong"}), 400
        
        try:
            umur = int(updated['umur'])
            if umur < 1 or umur > 150:
                return jsonify({"error": "Umur harus antara 1-150"}), 400
        except (ValueError, TypeError):
            return jsonify({"error": "Umur harus berupa angka"}), 400

        found = False
        for user in data:
            if user['id'] == user_id:
                user['nama'] = updated['nama'].strip()
                user['umur'] = umur
                found = True
                break

        if not found:
            return jsonify({"error": "User tidak ditemukan"}), 404

        save_data(data)
        return jsonify({"message": "User diupdate"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Status check endpoint
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "OK"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    
    if debug_mode:
        print("🚀 Server berjalan di http://127.0.0.1:5000")
        print("📋 Buka http://127.0.0.1:5000 di browser")
        app.run(debug=True, host='127.0.0.1', port=port)
    else:
        print(f"🚀 Production server berjalan di port {port}")
        app.run(debug=False, host='0.0.0.0', port=port)