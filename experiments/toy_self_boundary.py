import sys
sys.path.append('..')
from src.state import State
from src.foam import total_foam
from src.paradox import paradox_inject, wormhole_landscape
from src.zeroing import bulldozer_step
from src.landscape import toy_self_boundary_landscape
import numpy as np

def main():
    psi = State(m=np.array([2.0]), s=np.array([0.8]), a=np.array([0.1]))
    landscape_fn = lambda vec: toy_self_boundary_landscape(vec)
    trenches = [np.array([1.0, -1.0, 0.0]), np.array([-1.0, 1.0, 0.0])]

    for cycle in range(5):
        v = paradox_inject(psi, landscape_fn, epsilon=0.1)
        psi_vec = psi.to_vector() + v
        psi = State.from_vector(psi_vec, psi.m.shape, psi.s.shape, psi.a.shape)
        phi_worm = wormhole_landscape(landscape_fn, trenches, lambda_=0.3, sigma=0.5)
        psi = bulldozer_step(psi, phi_worm, beta=0.2, dt=0.1)
        print(f"Cycle {cycle}: Phi = {total_foam(psi, landscape_fn, lambda_subj=0.5, self_loss_fn=lambda m,s: (m-s)**2):.4f}")

if __name__ == '__main__':
    main()
