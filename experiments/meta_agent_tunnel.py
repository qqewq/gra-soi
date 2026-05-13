import sys
sys.path.append('..')
import numpy as np
from src.state import State
from src.foam import total_foam
from src.paradox import paradox_inject, wormhole_landscape, detect_trenches
from src.zeroing import bulldozer_step
from src.landscape import toy_self_boundary_landscape
from src.meta_agent import MetaAgentF

def main():
    state_dim = 3
    meta = MetaAgentF(state_dim, device='cpu', hidden_dim=64)
    psi = State(m=np.array([2.0]), s=np.array([0.8]), a=np.array([0.1]))
    landscape_fn = lambda vec: toy_self_boundary_landscape(vec)

    for episode in range(3):
        trajectory = [psi]
        for step in range(20):
            v = paradox_inject(psi, landscape_fn, epsilon=0.1)
            psi_vec = psi.to_vector() + v
            psi = State.from_vector(psi_vec, psi.m.shape, psi.s.shape, psi.a.shape)
            phi_worm = wormhole_landscape(landscape_fn,
                                          [np.array([1.0, -1.0, 0.0]), np.array([-1.0, 1.0, 0.0])],
                                          lambda_=0.3, sigma=0.5)
            psi_new = bulldozer_step(psi, phi_worm, beta=0.2, dt=0.1)
            trajectory.append(psi_new)
            psi = psi_new
        meta.history.append(trajectory)
        trenches = detect_trenches(trajectory, landscape_fn)
        if len(trenches) >= 2:
            meta.update_trenches(trajectory)
            meta.observe_transition(trajectory[0], trajectory[-1], 0, 1)
        print(f"Episode {episode}, final Phi = {total_foam(psi, landscape_fn, lambda_subj=0.5, self_loss_fn=lambda m,s: (m-s)**2):.4f}")

    meta.train_mapping(epochs=100)
    psi = State(m=np.array([0.5]), s=np.array([0.5]), a=np.array([0.0]))
    new_psi = meta.propose_new_theory(psi, landscape_fn)
    if new_psi:
        print(f"New theory state: {new_psi.to_vector()}, Phi = {total_foam(new_psi, landscape_fn, lambda_subj=0.5, self_loss_fn=lambda m,s: (m-s)**2):.4f}")

if __name__ == '__main__':
    main()
