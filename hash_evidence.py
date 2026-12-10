
import hashlib
import os

file_name = "security_events.csv"

def calculate_sha256(file_name):

    sha256_hash = hashlib.sha256()

    with open(file_name, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256_hash.update(block)

    return sha256_hash.hexdigest()


if os.path.exists(file_name):

    file_hash = calculate_sha256(file_name)

    print("DIGITAL FORENSIC EVIDENCE INTEGRITY")
    print("----------------------------------")
    print("Evidence File:", file_name)
    print("SHA-256 Hash:", file_hash)

    with open("evidence_hash.txt", "w") as hash_file:
        hash_file.write("Evidence File: " + file_name + "\n")
        hash_file.write("SHA-256 Hash: " + file_hash + "\n")

    print("\nHash saved in evidence_hash.txt")

else:
    print("Evidence file not found!")
    print("Run security_monitor.py first.")
