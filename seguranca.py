import hashlib

def gerar_hash(senha, salt):
    senha_bytes = senha.encode()
    salt_bytes = bytes.fromhex(salt)
    senha_hash = hashlib.pbkdf2_hmac("sha256", senha_bytes, salt_bytes, 600_000)
    hash_hex = senha_hash.hex()
    return hash_hex