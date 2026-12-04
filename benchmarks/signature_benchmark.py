import oqs
import time

algorithm = "ML-DSA-65"
message = b"Post Quantum E-Governance Security Framework"
iterations = 100

keygen_times = []
sign_times = []
verify_times = []

for i in range(iterations):

    with oqs.Signature(algorithm) as signer:

        start = time.perf_counter()
        public_key = signer.generate_keypair()
        end = time.perf_counter()
        keygen_times.append(end - start)

        start = time.perf_counter()
        signature = signer.sign(message)
        end = time.perf_counter()
        sign_times.append(end - start)

        with oqs.Signature(algorithm) as verifier:

            start = time.perf_counter()
            result = verifier.verify(message, signature, public_key)
            end = time.perf_counter()
            verify_times.append(end - start)

            assert result is True

print("\n===== ML-DSA-65 BENCHMARK RESULTS =====")
print("Iterations:", iterations)
print("Average Key Generation:", sum(keygen_times)/iterations * 1000, "ms")
print("Average Signing:", sum(sign_times)/iterations * 1000, "ms")
print("Average Verification:", sum(verify_times)/iterations * 1000, "ms")
print("\nAll signatures verified successfully!")
