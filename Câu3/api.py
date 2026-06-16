from flask import Flask, request, jsonify
from cipher.rsa import RSACipher

app = Flask(__name__)
rsa_cipher = RSACipher()
@app.route('/api/rsa/generate_keys', methods=['GET'])
def generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})

@app.route('/api/rsa/encrypt', methods=['POST'])
def encrypt():
    data = request.get_json()
    message = data.get('message')
    type_key = data.get('type_key')
    private_key, public_key = rsa_cipher.loadkeys()
    if type_key == 'public':
        key = public_key
    elif type_key == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'})
    encrypted_message = rsa_cipher.encrypt(message, key)
    encrypted_message_hex = encrypted_message.hex()
    return jsonify({'encrypted_message': encrypted_message_hex})

@app.route('/api/rsa/decrypt', methods=['POST'])
def decrypt():
    data = request.get_json()
    ciphertext_hex = data.get('ciphertext')
    type_key = data.get('type_key')
    public_key, private_key = rsa_cipher.loadkeys()
    if type_key == 'public':
        key = public_key
    elif type_key == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'})
    ciphertext = bytes.fromhex(ciphertext_hex)
    decrypted_message = rsa_cipher.decrypt(ciphertext, key)
    return jsonify({'decrypted_message': decrypted_message})

@app.route('/api/rsa/sign', methods=['POST'])
def sign():
    data = request.get_json()
    message = data.get('message')
    if not message:
        return jsonify({'error': 'Missing "message"'}), 400
    public_key, private_key = rsa_cipher.loadkeys()
    signature_bytes = rsa_cipher.sign(message, private_key)
    signature_hex = signature_bytes.hex()
    return jsonify({'signature': signature_hex})

@app.route('/api/rsa/verify', methods=['POST'])
def verify():
    req_data = request.get_json()
    message = req_data.get('message')
    signature_hex = req_data.get('signature') 
    if not message or not signature_hex:
        return jsonify({'is_verified': False, 'error': 'Missing data'})      
    public_key, private_key = rsa_cipher.loadkeys()
    try:
        signature_bytes = bytes.fromhex(signature_hex)
        is_verified = rsa_cipher.verify(message, signature_bytes, public_key) 
        return jsonify({'is_verified': is_verified})
    except Exception as e:
        print("Lỗi xác thực:", e)
        return jsonify({'is_verified': False})


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
    