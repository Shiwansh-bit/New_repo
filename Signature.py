#signatures
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature

def generatekeys():
    private = rsa.generate_private_key(
        public_exponent=65537, 
        key_size=2048
    )
    public = private.public_key()
    return private, public

def sign(message, private):
    sig = private.sign(
        message,
        padding.PSS(
            mgf = padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return sig

def verification(message, sig, public):
    try:
        public.verify(
            sig,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except InvalidSignature:
        return False
    except:
        print("Error executing")
        return False
if __name__ == '__main__':
    pr, pu = generatekeys()
    message = b"This is secret message"
    sig = sign(message, pr)
    correct = verification(message, sig, pu)
    print(correct)
    if correct:
        print("success")
    else:
        print("Error! Bad signature")   

    pr2, pu2 = generatekeys()
    sig2 = sign(message, pr2)
    
    badmess = message +b"Q"
    correct= verification(badmess, sig, pu)
    
    if correct:
        print("error! Tempered message checks out")
    else:
        print("success! Tampering detected")
    
    