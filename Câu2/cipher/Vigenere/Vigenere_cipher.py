def encrypt(text, key):
    cipher_text = []
    key_index = 0
    # Chuẩn hóa key về in hoa để dễ tính toán bước nhảy
    key = key.upper() 
    
    for char in text:
        if char.isalpha():
            # Tính khoảng cách dịch chuyển (A=0, B=1, ..., Z=25)
            shift = ord(key[key_index % len(key)]) - 65 
            
            if char.isupper():
                cipher_text.append(chr((ord(char) - 65 + shift) % 26 + 65))
            else:
                cipher_text.append(chr((ord(char) - 97 + shift) % 26 + 97))
            
            key_index += 1 # Chỉ tăng index của key khi gặp chữ cái
        else:
            # Giữ nguyên khoảng trắng, số và các ký tự đặc biệt
            cipher_text.append(char) 
            
    return "".join(cipher_text)


def decrypt(cipher_text, key):
    orig_text = []
    key_index = 0
    key = key.upper()
    
    for char in cipher_text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            
            if char.isupper():
                orig_text.append(chr((ord(char) - 65 - shift + 26) % 26 + 65))
            else:
                orig_text.append(chr((ord(char) - 97 - shift + 26) % 26 + 97))
                
            key_index += 1
        else:
            orig_text.append(char)
            
    return "".join(orig_text)