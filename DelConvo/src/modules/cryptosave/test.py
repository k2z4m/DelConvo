# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: test.py
# =========================================================

import secret

data = "Test"

try:
    key = secret.generate_key()

except Exception as e:
    print(e, 1)

secret.save_key(key)

try:
    data_bytes = secret.data_encrypt(key, data)

except Exception as e:
    print(e, 2)

secret.data_bytes_save(data_bytes)

print(key)
print(data_bytes)

data = secret.data_decrypt(key, data_bytes)

print(data)