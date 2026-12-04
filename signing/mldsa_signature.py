import oqs

algorithm = "ML-DSA-65"
message = b"Government Certificate Verification"
modified_message = b"Fake Government Certificate"

with oqs.Signature(algorithm) as signer:
    public_key = signer.generate_keypair()
    signature = signer.sign(message)

with oqs.Signature(algorithm) as verifier:
    valid = verifier.verify(message, signature, public_key)
    tampered = verifier.verify(modified_message, signature, public_key)

    print("Original document valid:", valid)
    print("Modified document valid:", tampered)
