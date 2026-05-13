import sys
sys.path.append('..')
from src.state import State
from src.foam import total_foam
from src.paradox import paradox_inject, wormhole_landscape
from src.zeroing import bulldozer_step
import numpy as np

def ethics_loss(vec):
    return np.dot(vec, vec)

def main():
    psi = State(m=np.zeros(1), s=np.array([0.5]), a=np.array([0.2]))
    landscape_fn = ethics_loss
    trenches = [np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0])]
    for cycle in range(4):
        v = paradox_inject(psi, landscape_fn, epsilon=0.2)
        psi_vec = psi.to_vector() + v
        psi = State.from_vector(psi_vec, psi.m.shape, psi.s.shape, psi.a.shape)
        phi_worm = wormhole_landscape(landscape_fn, trenches, lambda_=0.2, sigma=0.3)
        psi = bulldozer_step(psi, phi_worm, beta=0.15, dt=0.1)
        print(f"Ethical Phi = {landscape_fn(psi.to_vector()):.4f}")

if __name__ == '__main__':
    main()
