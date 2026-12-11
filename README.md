NonceGuard-AES-GCM

Mini Research FORESTY 2026

Title: Analysis and Implementation of Nonce Reuse Prevention in AES-GCM Using NonceGuard

Research Overview

This project focuses on analyzing the security risks of nonce reuse in AES-GCM encryption and developing a simple prevention mechanism called NonceGuard.

AES-GCM requires a unique nonce for every encryption operation under the same key. Reusing a nonce can compromise the confidentiality and integrity of encrypted data.

Research Objectives
1. Understand the risks of nonce reuse in AES-GCM.
2. Develop a simple mechanism to detect previously used nonces.
3. Test the prevention mechanism under different conditions.
4. Evaluate the system’s response to repeated nonces, corrupted databases, missing databases, and different encryption keys.

Tools and Technologies
- Python
- AES-GCM
- Cryptography Library
- JSON Database
- Visual Studio Code

Project Structure

File	Description
nonce_guard.py	Main NonceGuard implementation
nonce_new_test.py	Tests initial encryption
nonce_database_test.py	Tests database availability
nonce_corrupt_test.py	Tests corrupted database handling
nonce_key_test.py	Tests encryption using different keys
nonce_experiment.py	Main experiment
nonce_impact.py	Additional impact experiment

Experimental Results

The experiments demonstrate the following:
- Initial encryption can be performed successfully.
- Reusing an existing nonce is rejected by NonceGuard.
- A missing database causes encryption to be rejected.
- A corrupted database is detected and rejected.
- Different encryption keys are handled using separate key identifiers.

Conclusion
NonceGuard demonstrates a basic preventive mechanism against nonce reuse in AES-GCM by recording previously used nonces and checking them before encryption.

This project is developed for educational and research purposes as part of Mini Research FORESTY 2026.

Author
Name: Regi Dewi Kusuma
Student ID: 103012600399
Study Program: S-1 Informatics Engineering
Batch: 2026

Repository: NonceGuard-AES-GCM
