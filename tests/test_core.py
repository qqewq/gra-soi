import numpy as np
from src.state import State
from src.foam import total_foam

def test_total_foam():
    psi = State(m=np.array([1.0]), s=np.array([0.5]), a=np.array([0.2]))
    loss_w = lambda m, a: m**2 + a**2
    loss_self = lambda m, s: (m-s)**2
    val = total_foam(psi, loss_w, loss_self, lambda_subj=0.5)
    assert val >= 0
