import oqs
import time
import statistics
import csv

ITERATIONS = 100
results = []

def measure(name, operation):
    times = []

    for _ in range(ITERATIONS):
        start = time.perf_counter()
        operation()
        end = time.perf_counter()
        times.append((end - start) * 1000)

    average = statistics.mean(times)
    results.append([name, average])

    print(name, ":", round(average, 4), "ms")

# ML-KEM-768 Key Generation
def kem_keygen():
    with oqs.KeyEncapsulation("ML-KEM-768") as kem:
        kem.generate_keypair()

measure("ML-KEM-768 Key Generation", kem_keygen)

# ML-DSA-65 Key Generation
def dsa_keygen():
    with oqs.Signature("ML-DSA-65") as signer:
        signer.generate_keypair()

measure("ML-DSA-65 Key Generation", dsa_keygen)

# ML-DSA-65 Signing
def dsa_sign():
    with oqs.Signature("ML-DSA-65") as signer:
        signer.generate_keypair()
        signer.sign(b"Government Certificate")

measure("ML-DSA-65 Signing", dsa_sign)

# ML-KEM-768 Encapsulation
def kem_encap():
    with oqs.KeyEncapsulation("ML-KEM-768") as server:
        public_key = server.generate_keypair()

        with oqs.KeyEncapsulation("ML-KEM-768") as client:
            client.encap_secret(public_key)

measure("ML-KEM-768 Encapsulation", kem_encap)

# Save results
with open("benchmarks/results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Operation", "Average Time (ms)"])
    writer.writerows(results)

print("\nBenchmark completed!")
print("Results saved in benchmarks/results.csv")
