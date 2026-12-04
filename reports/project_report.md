# POST-QUANTUM E-GOVERNANCE SECURE FRAMEWORK

## 1. Abstract

The Post-Quantum E-Governance Secure Framework is an academic prototype designed to demonstrate secure digital document verification using post-quantum cryptography.

The system implements ML-KEM-768 for key encapsulation and ML-DSA-65 for digital signatures. It also demonstrates hybrid encryption using X25519 and ML-KEM.

A Flask-based web portal allows users to upload PDF documents and verify their authenticity. The system detects modified documents and invalid digital signatures.

## 2. Introduction

Digital governance systems require secure methods to exchange information and verify electronic documents.

Traditional cryptographic systems may face future risks from powerful quantum computers. Post-quantum cryptography provides algorithms designed to resist attacks from both classical and quantum computers.

This project demonstrates the application of post-quantum cryptographic techniques to digital government document verification.

## 3. Problem Statement

Digital documents can be modified or forged, creating security and trust issues.

The project addresses this problem by implementing a cryptographic document verification prototype that detects unauthorized modifications.

## 4. Objectives

- Implement ML-KEM-768.
- Implement ML-DSA-65.
- Demonstrate hybrid key exchange.
- Generate digitally signed PDF documents.
- Verify document authenticity.
- Detect document tampering.
- Evaluate cryptographic performance.

## 5. Technologies Used

- Ubuntu Linux
- Python 3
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

## 6. System Implementation

### 6.1 Key Encapsulation

ML-KEM-768 is implemented to generate cryptographic keys and perform encapsulation and decapsulation.

The implementation checks whether both parties derive the same shared secret.

### 6.2 Hybrid Encryption

The prototype combines X25519 and ML-KEM shared secrets using HKDF-SHA256. AES-256-GCM is used for authenticated encryption.

### 6.3 Digital Signature

ML-DSA-65 is used to generate public and private keys and digitally sign document hashes.

### 6.4 PDF Verification

The PDF document is hashed using SHA3-256. The resulting hash is verified against the digital signature using the corresponding public key.

### 6.5
