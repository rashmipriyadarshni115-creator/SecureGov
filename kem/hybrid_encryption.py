import oqs
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

# Client creates X25519 keys
client_private = x25519.X25519PrivateKey.generate()
client_public = client_private.public_key()

# Server creates X25519 keys
server_private = x25519.X25519PrivateKey.generate()
server_public = server_private.public_key()

# Both sides calculate the same X25519 secret
client_x_secret = client_private.exchange(server_public)
server_x_secret = server_private.exchange(client_public)

# ML-KEM-768 key exchange
with oqs.KeyEncapsulation("ML-KEM-768") as server:
    server_public_key = server.generate_keypair()

    with oqs.KeyEncapsulation("ML-KEM-768") as client:
        ciphertext, client_kem_secret = client.encap_secret(server_public_key)
        server_kem_secret = server.decap_secret(ciphertext)

# Combine both secrets
client_combined = client_x_secret + client_kem_secret
server_combined = server_x_secret + server_kem_secret

# Derive AES-256 key
def derive_key(secret):
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b"e-governance-hybrid"
    ).derive(secret)

client_key = derive_key(client_combined)
server_key = derive_key(server_combined)

# Encrypt and decrypt a message
message = b"Secure Government Document"

nonce = os.urandom(12)
encrypted = AESGCM(client_key).encrypt(nonce, message, None)
decrypted = AESGCM(server_key).decrypt(nonce, encrypted, None)

print("X25519 secrets match:", client_x_secret == server_x_secret)
print("ML-KEM secrets match:", client_kem_secret == server_kem_secret)
print("Hybrid keys match:", client_key == server_key)
print("Decrypted message:", decrypted.decode())
