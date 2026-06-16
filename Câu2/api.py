from flask import Flask, request, jsonify
from cipher.Vigenere.Vigenere_cipher import encrypt, decrypt

app = Flask(__name__)

@app.route('/api/vigenere/encrypt', methods=['POST'])
def encrypt_route():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Missing request body'}), 400
    
    message = data.get('message')
    key = data.get('key')
    
    if message is None or key is None:
        return jsonify({'error': 'Missing "message" or "key"'}), 400
        
    try:
        encrypted_message = encrypt(message, key)
        return jsonify({'encrypted_message': encrypted_message})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/vigenere/decrypt', methods=['POST'])
def decrypt_route():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Missing request body'}), 400
        
    ciphertext = data.get('ciphertext')
    key = data.get('key')
    
    if ciphertext is None or key is None:
        return jsonify({'error': 'Missing "ciphertext" or "key"'}), 400
        
    try:
        decrypted_message = decrypt(ciphertext, key)
        return jsonify({'decrypted_message': decrypted_message})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
    