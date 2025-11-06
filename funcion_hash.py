from cryptography.hazmat.primitives import hashes
digest = hashes.Hash(hashes.SHA256())
message = b"Mensaje para hashing"
digest.update(message)
hash_value = digest.finalize()
print("Hash (SHA-256):", hash_value.hex())
