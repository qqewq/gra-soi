import numpy as np
from .state import State
from .meta_agent import MetaAgentF

class MetaAgent(MetaAgentF):
    """Compatibility with previous name."""
    pass

class TheoryMapper:
    """"
    Mapping F between different theoretical 'universes'.
    """"
    def map(self, psi_source: State, target_meta: str) -> State:
        return psi_source
