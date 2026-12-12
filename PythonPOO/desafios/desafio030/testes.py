from hashlib import sha256

texto = 'açaí'
cod = texto.encode('utf-8')
print(cod)

hash = sha256(cod)
hash1 = sha256(cod).digest()
hash2 = sha256(cod).hexdigest()
print(hash)
print(hash1)
print(hash2)