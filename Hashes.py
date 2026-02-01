from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

#Testing how malleablity of hashes

digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
digest.update(b"abc")
digest.update(b"123")
hash = digest.finalize()
print(hash)

digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
digest.update(b"abc")
digest.update(b"124")
hash = digest.finalize()
print(hash)