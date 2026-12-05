from simulator import Core
from predictor import Gshare

core=Core()
predictor=Gshare(4)
for actual in [True,True,False,True]:
    prediction,index=predictor.predict(0x100)
    branch=core.issue(branch=True,predicted=prediction)
    core.issue(1,99 if prediction!=actual else 42)
    core.resolve(branch,actual)
    predictor.update(index,actual)
    if prediction!=actual: core.issue(1,42)
    core.retire()
    assert core.regs[1]==42
print("retired",core.retired,"squashed",core.squashed)
