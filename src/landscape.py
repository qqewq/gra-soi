import numpy as np

def toy_self_boundary_landscape(psi_vec):
    """"
    Phi_tot = (m^2 - 1)^2 + 0.5*s^2 + 0.1*a^2 + 0.3*(m-s)^2
    m - world, s - subjectivity, a - activity.
    """"
    m, s, a = psi_vec[0], psi_vec[1], psi_vec[2]
    return (m**2 - 1)**2 + 0.5*s**2 + 0.1*a**2 + 0.3*(m - s)**2

def science_landscape(psi_vec, theory_params):
    """Example landscape for scientific theories."""
    return np.sum(psi_vec**2)

def ethics_landscape(psi_vec):
    """Phi for ethical systems."""
    return np.dot(psi_vec, psi_vec)
