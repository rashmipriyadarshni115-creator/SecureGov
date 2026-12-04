import oqs

algorithm = "ML-KEM-768"

with oqs.KeyEncapsulation(algorithm) as client:
    public_key = client.generate_keypair()

    with oqs.KeyEncapsulation(algorithm) as server:
        ciphertext, server_secret = server.encap_secret(public_key)

        client_secret = client.decap_secret(ciphertext)

        print("Algorithm:", algorithm)
        print("Encapsulation successful!")
        print("Decapsulation successful!")
        print("Secrets match:", client_secret == server_secret)

