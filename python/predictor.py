class Gshare:
    def __init__(self,bits=8):
        if not 1<=bits<=20: raise ValueError("history bits")
        self.mask=(1<<bits)-1
        self.history=0
        self.table=[1]*(1<<bits)
    def predict(self,pc):
        index=((pc>>2)^self.history)&self.mask
        return self.table[index]>=2,index
    def update(self,index,taken):
        self.table[index]=max(0,min(3,self.table[index]+(1 if taken else -1)))
        self.history=((self.history<<1)|int(taken))&self.mask
