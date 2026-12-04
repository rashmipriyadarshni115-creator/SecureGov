import matplotlib.pyplot as plt

# Actual ML-KEM-768 benchmark results (milliseconds)
kem_labels = ["Key Generation", "Encapsulation", "Decapsulation"]
kem_values = [
    0.04420576000939036,
    0.018596960012473573,
    0.0198948700017354
]

plt.figure(figsize=(9, 5))
plt.bar(kem_labels, kem_values)
plt.title("ML-KEM-768 Performance Benchmark")
plt.ylabel("Time (milliseconds)")
plt.savefig("benchmarks/mlkem_benchmark.png")
plt.show()

# Actual ML-DSA-65 benchmark results (milliseconds)
dsa_labels = ["Key Generation", "Signing", "Verification"]
dsa_values = [
    0.061483739987124864,
    0.19627983000646054,
    0.049895260000827027
]

plt.figure(figsize=(9, 5))
plt.bar(dsa_labels, dsa_values)
plt.title("ML-DSA-65 Performance Benchmark")
plt.ylabel("Time (milliseconds)")
plt.savefig("benchmarks/mldsa_benchmark.png")
plt.show()

print("Both benchmark graphs saved successfully!")
