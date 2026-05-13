import numpy as np
from .state import State

def compute_sigma_projection(psi: State, world_grad_fn, subj_grad_fn):
    """"
    Checks if state belongs to manifold Sigma,
    and returns projection (zeroing gradients).
    """"
    m_grad = world_grad_fn(psi.m)
    s_grad, a_grad = subj_grad_fn(psi.s, psi.a)
    m_norm = np.linalg.norm(m_grad)
    sa_norm = np.linalg.norm(np.concatenate([s_grad.ravel(), a_grad.ravel()]))
    on_sigma = (m_norm < 1e-3) and (sa_norm < 1e-3)
    return on_sigma, (m_norm, sa_norm)
