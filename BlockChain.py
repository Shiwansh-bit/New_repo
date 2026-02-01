from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

#digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
#digest.update(b"abc")
#digest.update(b"123")
#hash = digest.finalize()
#print(hash)

class CBlock:
    data = None
    previousHash = None
    previousBlock = None
    def __init__(self, data, previousBlock):
        self.data = data
        self.previousBlock = previousBlock
        if previousBlock != None:
            self.previousHash = previousBlock.computeHash()
    def computeHash(self):
        digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
        digest.update(bytes(str(self.data), 'utf8'))
        digest.update(bytes(str(self.previousHash), 'utf8'))
        return digest.finalize()
        
    
if __name__=='__main__':
    root = CBlock('I am root', None)
    B1 = CBlock('I am a child', root)
    B2 = CBlock('I am B1s bro', root)
    B3 = CBlock(123456, B1)
    B5 = CBlock("Top Block", B3)

    for b in [root, B1, B2, B3]:
        if B1.previousBlock.computeHash() == B1.previousHash: 
            print('success! hash is good')
        else:
            print("Hash is no good")