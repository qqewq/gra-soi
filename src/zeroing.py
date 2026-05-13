import numpy as np
from .state import State

def gradient_descent(psi: State, grad_fn, dt=0.01):
    """Simple gradient descent."""
    vec = psi.to_vector()
    grad = grad_fn(vec)
    new_vec = vec - dt * grad
    return State.from_vector(new_vec, psi.m.shape, psi.s.shape, psi.a.shape)

def bulldozer_step(psi: State, landscape_fn, beta=0.2, dt=0.01, trench_pairs=None):
    """Bulldozer step: -grad Phi + beta div T."""
    vec = psi.to_vector()
    grad = numerical_gradient(landscape_fn, vec)
    div_t = divergence_t(vec, psi, trench_pairs)
    new_vec = vec - dt * grad + beta * dt * div_t
    return State.from_vector(new_vec, psi.m.shape, psi.s.shape, psi.a.shape)

def numerical_gradient(f, x, eps=1e-5):
    grad = np.zeros_like(x)
    for i in range(len(x)):
        x_plus = x.copy()
        x_plus[i] += eps
        grad[i] = (f(x_plus) - f(x)) / eps
    return grad

def divergence_t(vec, psi, trench_pairs):
    """Simplified stub for demonstration."""
    return np.zeros_like(vec)  # TODO: implement tensor T
