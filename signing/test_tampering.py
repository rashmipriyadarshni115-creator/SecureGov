import oqs
import hashlib

# Read original PDF
with open("signing/government_certificate.pdf", "rb") as f:
    original = f.read()

# Create modified PDF data
modified = original + b" UNAUTHORIZED CHANGE"

# Read signature and public key
with open("signing/certificate.sig", "rb") as f:
    signature = f.read()

with open("signing/public_key.bin", "rb") as f:
    public_key = f.read()

# Hash both versions
original_hash = hashlib.sha3_256(original).digest()
modified_hash = hashlib.sha3_256(modified).digest()

with oqs.Signature("ML-DSA-65") as verifier:
    print("Original PDF valid:", verifier.verify(
        original_hash, signature, public_key
    ))

    print("Modified PDF valid:", verifier.verify(
        modified_hash, signature, public_key
    ))
