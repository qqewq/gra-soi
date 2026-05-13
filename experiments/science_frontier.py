import sys
sys.path.append('..')
from src.state import State
from src.foam import total_foam
from src.paradox import wormhole_landscape
from src.zeroing import bulldozer_step
import numpy as np

def main():
    psi = State(m=np.random.randn(10), s=np.random.randn(5), a=np.random.randn(3))
    landscape_fn = lambda v: np.sum(v**2)
    trenches = [np.zeros(18), np.ones(18)]
    for cycle in range(3):
        phi_worm = wormhole_landscape(landscape_fn, trenches)
        psi = bulldozer_step(psi, phi_worm, beta=0.1, dt=0.05)
        print(f"Phi = {landscape_fn(psi.to_vector()):.4f}")

if __name__ == '__main__':
    main()
