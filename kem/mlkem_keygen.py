import oqs

algorithm = "ML-KEM-768"

with oqs.KeyEncapsulation(algorithm) as kem:
    public_key = kem.generate_keypair()
    secret_key = kem.export_secret_key()

    print("Algorithm:", algorithm)
    print("Key generation successful!")
    print("Public key size:", len(public_key), "bytes")
    print("Private key size:", len(secret_key), "bytes")
