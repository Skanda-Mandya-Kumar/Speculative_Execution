from dataclasses import dataclass

@dataclass
class Entry:
    tag:int
    dst:int
    value:int
    branch:bool=False
    predicted:bool=False
    resolved:bool=False

class Core:
    def __init__(self,capacity=16):
        if capacity<1: raise ValueError("capacity")
        self.capacity=capacity; self.rob=[]; self.regs={}; self.next_tag=0
        self.squashed=0; self.retired=0
    def issue(self,dst=0,value=0,branch=False,predicted=False):
        if len(self.rob)>=self.capacity: raise BufferError("ROB full")
        e=Entry(self.next_tag,dst,value,branch,predicted,not branch)
        self.next_tag+=1; self.rob.append(e); return e.tag
    def resolve(self,tag,actual):
        i=next(i for i,e in enumerate(self.rob) if e.tag==tag)
        e=self.rob[i]
        if not e.branch or e.resolved: raise ValueError("not unresolved branch")
        e.resolved=True
        if actual!=e.predicted:
            self.squashed+=len(self.rob)-i-1
            del self.rob[i+1:]
    def retire(self,width=2):
        if width<1: raise ValueError("width")
        for _ in range(width):
            if not self.rob or not self.rob[0].resolved: break
            e=self.rob.pop(0)
            if not e.branch and e.dst: self.regs[e.dst]=e.value
            self.retired+=1

if __name__=="__main__":
    c=Core(); b=c.issue(branch=True,predicted=True)
    c.issue(1,99); c.retire(); c.resolve(b,False)
    c.issue(1,42); c.retire()
    print(c.regs,c.squashed,c.retired)
