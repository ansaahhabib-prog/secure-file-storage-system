# Secure File Storage System with Encryption and Access Control

This project implements a secure file storage system that encrypts files before storage and enforces access control using user authentication. The system is designed to demonstrate fundamental principles of information security and secure system design.

## Objectives
- Protect stored files from unauthorized access
- Ensure confidentiality through strong encryption
- Demonstrate secure password handling and authentication
- Apply cryptographic best practices in a practical system

## Features
- AES-256 file encryption (CBC mode)
- Password-based key derivation using PBKDF2 with SHA-256
- Secure password hashing with salt
- User authentication and access control
- Encrypted file storage with metadata management
- SQLite database for user and file records

## System Design
The system separates responsibilities into distinct modules:
- Cryptographic operations (encryption, decryption, key derivation)
- Authentication and user management
- Secure file storage and retrieval
- Command-line interface for interaction

## Threat Model
The system protects against:
- Unauthorized access to stored files
- Exposure of plaintext data if storage is compromised
- Password disclosure through secure hashing and salting

## Technologies Used
- Python 3
- AES (PyCryptodome)
- PBKDF2 (SHA-256)
- SQLite

## How to Run
```bash
pip install -r requirements.txt
python src/main.py
