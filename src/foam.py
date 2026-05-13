import numpy as np
from .state import State

def cognitive_foam(psi: State, world_loss_fn) -> float:
    """Phi_cog - measure of world model inconsistency."""
    return world_loss_fn(psi.m, psi.a)

def subjective_foam(psi: State, self_loss_fn, ego_loss_fn=None, soc_loss_fn=None) -> float:
    """Phi_subj = Phi_self + Phi_ego + Phi_soc."""
    val = self_loss_fn(psi.m, psi.s)
    if ego_loss_fn:
        val += ego_loss_fn(psi)
    if soc_loss_fn:
        val += soc_loss_fn(psi)
    return val

def total_foam(psi: State, world_loss_fn, self_loss_fn, lambda_subj=0.5,
               ego_loss_fn=None, soc_loss_fn=None) -> float:
    cog = cognitive_foam(psi, world_loss_fn)
    subj = subjective_foam(psi, self_loss_fn, ego_loss_fn, soc_loss_fn)
    return cog + lambda_subj * subj
