import numpy as np
from .state import State

def paradox_inject(psi: State, landscape_fn, epsilon=0.1) -> np.ndarray:
    """"
    Generates direction v orthogonal to grad Phi_tot,
    using paradoxical shift.
    """"
    vec = psi.to_vector()
    grad = numerical_gradient(landscape_fn, vec)
    v = np.random.randn(*grad.shape)
    v -= (np.dot(v, grad) / np.dot(grad, grad)) * grad
    return epsilon * v

def wormhole_landscape(base_landscape, trenches, lambda_=0.3, sigma=0.5):
    """"
    Returns function Phi_theta = Phi_tot + Pi_theta.
    trenches - list of minimum coordinates (vectors).
    """"
    def modified_landscape(vec):
        base_val = base_landscape(vec)
        tunnel = 0.0
        for i in range(len(trenches)):
            for j in range(i+1, len(trenches)):
                mu_i, mu_j = np.array(trenches[i]), np.array(trenches[j])
                dist2_i = np.sum((vec - mu_i)**2)
                dist2_j = np.sum((vec - mu_j)**2)
                tunnel += np.exp(-(dist2_i + dist2_j)/(2*sigma**2)) * np.sum((mu_i - mu_j)**2)
        return base_val + lambda_ * tunnel
    return modified_landscape

def detect_trenches(states_history, landscape_fn):
    """Extract local minima from state history."""
    from scipy.cluster.vq import kmeans2
    vectors = [s.to_vector() for s in states_history]
    centers, _ = kmeans2(np.array(vectors), k=min(3, len(vectors)//2))
    return [center for center in centers]
