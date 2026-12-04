import oqs
import time

algorithm = "ML-KEM-768"
iterations = 100

keygen_times = []
encap_times = []
decap_times = []

for i in range(iterations):

    with oqs.KeyEncapsulation(algorithm) as client:

        start = time.perf_counter()
        public_key = client.generate_keypair()
        end = time.perf_counter()
        keygen_times.append(end - start)

        with oqs.KeyEncapsulation(algorithm) as server:

            start = time.perf_counter()
            ciphertext, shared_secret = server.encap_secret(public_key)
            end = time.perf_counter()
            encap_times.append(end - start)

            start = time.perf_counter()
            recovered_secret = client.decap_secret(ciphertext)
            end = time.perf_counter()
            decap_times.append(end - start)

            assert shared_secret == recovered_secret

print("\n===== ML-KEM-768 BENCHMARK RESULTS =====")
print("Iterations:", iterations)
print("Average Key Generation:", sum(keygen_times)/iterations * 1000, "ms")
print("Average Encapsulation:", sum(encap_times)/iterations * 1000, "ms")
print("Average Decapsulation:", sum(decap_times)/iterations * 1000, "ms")
print("\nAll shared secrets matched successfully!")
