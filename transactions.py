import Signature
class Tx:
    inputs = None
    outputs = None
    sigs = None
    reqd = None

    def __init__(self):
        inputs = []
        outputs = []
        sigs = []
        reqd = []
    
    def add_input(self, from_addr, amount):
        pass
    def add_output(self, to_addr, amount):
        pass
    def add_reqd(self, addr):
        pass
    def sign(self, private):
        pass
    def is_valid(self):
        return False
    
if __name__ == "__main__":
    pr1, pu1 = Signature.generatekeys()
    pr2, pu2 = Signature.generatekeys()
    pr3, pu3 = Signature.generatekeys()
    pr4, pu4 = Signature.generatekeys()

    Tx1 = Tx()
    Tx1.add_input(pu1, 1)
    Tx1.add_output(pu2, 1)
    Tx1.sign(pr1)
    if Tx1.is_valid():
        print("Success! Tx is valid")
    else:
        print("ERROR! Tx is invalid")

    Tx2  = Tx()
    Tx2.add_input(pu1, 2)
    Tx2.add_output(pu2, 1)
    Tx2.add_output(pu3, 1)
    Tx2.sign(pr1)

    Tx3 = Tx()
    Tx3.add_input(pu3, 1.2)
    Tx3.add_output(pu1, 1.1)
    Tx3.add_reqd(pu4)
    Tx3.sign(pr3)
    Tx3.sign(pr4)

    for t in [Tx1, Tx2, Tx3]:
        if t.is_valid():
            print("Success! Tx is valid")
        else:
            print("ERROR! Tx is invalid")


#Wrong signature test
    Tx4 = Tx()
    Tx4.add_input(pu1, 1)
    Tx4.add_output(pu2, 1)
    Tx4.sign(pr2)

#Escrow Tx not signed by the arbiter
    Tx5 = Tx()
    Tx5.add_input(pu3, 1.2)
    Tx5.add_output(pu1, 1.1)
    Tx5.add_reqd(pu4)
    Tx5.sign(pr3)


#Two input address, signed by only one
    Tx5 = Tx()
    Tx5.add_input(pu3, 1.2)
    Tx5.add_input(pu4, 0.2)
    Tx5.add_output(pu1, 1.1)
    Tx5.sign(pr3)    

#Outputs exceed inputs
    Tx6 = Tx()
    Tx6.add_input(pu4, 1.2)
    Tx6.add_output(pu1, 1)
    Tx6.add_output(pu1, 2)    
    Tx5.sign(pr4) 

#Using negative values
    Tx7 = Tx()
    Tx7.add_input(pu2, -1)
    Tx7.add_input(pu1, -1)
    Tx7.sign(pr2)

    for t in [Tx4, Tx5, Tx6, Tx7]:
        if t.is_valid():
            print("ERROR!  Tx is valid")
        else:
            print("Success! Tx is invalid")        