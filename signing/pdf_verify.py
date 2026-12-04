import oqs
import hashlib

pdf_file = "signing/government_certificate.pdf"

with open(pdf_file, "rb") as f:
    pdf_data = f.read()

pdf_hash = hashlib.sha3_256(pdf_data).digest()

with open("signing/certificate.sig", "rb") as f:
    signature = f.read()

with open("signing/public_key.bin", "rb") as f:
    public_key = f.read()

with oqs.Signature("ML-DSA-65") as verifier:
    result = verifier.verify(pdf_hash, signature, public_key)

print("PDF Signature Valid:", result)
