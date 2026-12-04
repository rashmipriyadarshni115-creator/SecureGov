# Post-Quantum E-Governance Secure Framework

## 1. Project Overview

The Post-Quantum E-Governance Secure Framework is a prototype designed to demonstrate how post-quantum cryptography can improve the security of government digital documents.

It uses quantum-resistant cryptographic algorithms to demonstrate secure key exchange, digital signatures and document verification.

## 2. Objectives

- Implement post-quantum key encapsulation.
- Demonstrate secure hybrid key exchange.
- Digitally sign government documents.
- Verify document authenticity.
- Detect modified or tampered documents.
- Evaluate cryptographic performance through benchmarking.

## 3. Technologies Used

- Python 3
- Ubuntu Linux
- Flask
- liboqs
- ML-KEM-768
- ML-DSA-65
- X25519
- HKDF-SHA256
- AES-256-GCM
- SHA3-256
- Matplotlib
- ReportLab

## 4. Main Features

### A. Post-Quantum Key Exchange
Uses ML-KEM-768 for key encapsulation and decapsulation.

### B. Hybrid Encryption
Demonstrates a combination of X25519 and ML-KEM with HKDF-SHA256 and AES-256-GCM.

### C. Digital Document Signing
Uses ML-DSA-65 to digitally sign PDF documents.

### D. Document Verification
Uses SHA3-256 hashing and ML-DSA signature verification to check document authenticity.

### E. Tampering Detection
Detects modified documents and invalid digital signatures.

### F. Web Portal
A Flask-based interface allows users to upload PDF documents and verify their signatures.

### G. Performance Benchmarking
Measures:
- Key generation time
- Encapsulation time
- Decapsulation time
- Signing time
- Verification time

## 5. Project Structure

```text
pqc-egovernance/
│
├── kem/
│   ├── mlkem_keygen.py
│   ├── mlkem_exchange.py
│   └── hybrid_encryption.py
│
├── signing/
│   ├── create_certificate.py
│   ├── mldsa_signature.py
│   ├── pdf_sign.py
│   ├── pdf_verify.py
│   └── government_certificate.pdf
│
├── portal/
│   └── app.py
│
├── benchmarks/
│   ├── kem_benchmark.py
│   ├── signature_benchmark.py
│   ├── plot_benchmarks.py
│   ├── mlkem_benchmark.png
│   └── mldsa_benchmark.png
│
└── README.md
```

## 6. Security Testing

The following tests were performed:

1. Original certificate verification.
2. Modified PDF detection.
3. Invalid digital signature detection.
4. Original signature restoration.
5. Shared-secret matching test.

## 7. Performance Evaluation

The project evaluates ML-KEM-768 and ML-DSA-65 using 100 iterations.

The benchmark results are visualized using Matplotlib.

## 8. Limitations

This is an academic prototype and not a production-ready government verification system.

It does not connect to official government databases or establish official Aadhaar authenticity.

Production deployment would require secure private-key management, authentication, authorization, secure hosting and proper certificate infrastructure.

## 9. Future Scope

- Integration with authorized government verification services.
- Secure private-key storage.
- User authentication and role-based access.
- Database integration.
- Improved web portal.
- Performance optimization.
- Secure deployment.

## 10. Conclusion

The project demonstrates the practical application of post-quantum cryptography in e-governance document security.

It shows how ML-KEM and ML-DSA can be used to demonstrate quantum-resistant key exchange and digital document verification.
## 11. Actual Benchmark Results

The following results were obtained after 100 iterations.

### ML-KEM-768

| Operation | Average Time (ms) |
|---|---:|
| Key Generation | 0.04421 |
| Encapsulation | 0.01860 |
| Decapsulation | 0.01989 |

### ML-DSA-65

| Operation | Average Time (ms) |
|---|---:|
| Key Generation | 0.06148 |
| Signing | 0.19628 |
| Verification | 0.04990 |

### Performance Graphs

- ML-KEM-768: `benchmarks/mlkem_benchmark.png`
- ML-DSA-65: `benchmarks/mldsa_benchmark.png`
