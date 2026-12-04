import oqs
import hashlib

pdf_file = "signing/government_certificate.pdf"

# Read PDF
with open(pdf_file, "rb") as f:
    pdf_data = f.read()

# Generate SHA3-256 hash
pdf_hash = hashlib.sha3_256(pdf_data).digest()

# Generate ML-DSA keys and sign PDF hash
with oqs.Signature("ML-DSA-65") as signer:
    public_key = signer.generate_keypair()
    signature = signer.sign(pdf_hash)
    secret_key = signer.export_secret_key()

# Save signature and keys
with open("signing/certificate.sig", "wb") as f:
    f.write(signature)

with open("signing/public_key.bin", "wb") as f:
    f.write(public_key)

with open("signing/private_key.bin", "wb") as f:
    f.write(secret_key)

print("PDF digitally signed successfully!")
print("Signature size:", len(signature), "bytes")
