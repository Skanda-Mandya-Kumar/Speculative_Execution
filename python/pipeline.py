from dataclasses import dataclass

@dataclass
class Op:
    tag:int
    dst:int
    value:int
    latency:int
    deps:tuple
    branch:object=None
    fault:bool=False
    finish:int=0
    done:bool=False

class Pipeline:
    def __init__(self,width=4,capacity=32):
        if min(width,capacity)<1: raise ValueError("configuration")
        self.width=width; self.capacity=capacity; self.cycle=0
        self.rob=[]; self.completed=set(); self.regs={}
        self.next=0; self.retired=0; self.squashed=0; self.fault=None
        self.branches=0; self.misses=0
    def dispatch(self,dst=0,value=0,latency=1,deps=(),branch=None,fault=False):
        if self.fault is not None: raise RuntimeError("faulted")
        if len(self.rob)>=self.capacity: raise BufferError("ROB full")
        if latency<1 or any(d<0 or d>=self.next for d in deps): raise ValueError("operation")
        tag=self.next; self.next+=1
        self.rob.append(Op(tag,dst,value,latency,tuple(deps),branch,fault))
        return tag
    def tick(self):
        if self.fault is not None: return
        self.cycle+=1
        for e in list(self.rob):
            if e not in self.rob: break
            if e.finish and e.finish<=self.cycle and not e.done:
                e.done=True; self.completed.add(e.tag)
                if e.branch is not None:
                    self.branches+=1
                    if e.branch[0]!=e.branch[1]:
                        self.misses+=1; i=self.rob.index(e)
                        self.squashed+=len(self.rob)-i-1
                        for x in self.rob[i+1:]: self.completed.discard(x.tag)
                        del self.rob[i+1:]
        for _ in range(self.width):
            if not self.rob or not self.rob[0].done: break
            e=self.rob.pop(0)
            if e.fault:
                self.fault=e.tag; self.squashed+=len(self.rob); self.rob.clear(); return
            if e.dst: self.regs[e.dst]=e.value
            self.retired+=1
        issued=0
        for e in self.rob:
            if issued==self.width: break
            if not e.finish and all(d in self.completed for d in e.deps):
                e.finish=self.cycle+e.latency; issued+=1
    @property
    def ipc(self): return self.retired/max(1,self.cycle)
