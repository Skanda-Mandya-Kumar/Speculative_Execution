from simulator import Core
c=Core(); b=c.issue(branch=True,predicted=True); c.issue(1,99); c.retire(); assert not c.regs; c.resolve(b,False); c.issue(1,42); c.retire(); assert c.regs[1]==42 and c.squashed==1
