import numpy as np
from dataclasses import dataclass

@dataclass
class State:
    m: np.ndarray   # world model parameters
    s: np.ndarray   # subjectivity parameters
    a: np.ndarray   # active cognition

    def to_vector(self):
        return np.concatenate([self.m.ravel(), self.s.ravel(), self.a.ravel()])

    @classmethod
    def from_vector(cls, vec, m_shape, s_shape, a_shape):
        m_size = np.prod(m_shape)
        s_size = np.prod(s_shape)
        m = vec[:m_size].reshape(m_shape)
        s = vec[m_size:m_size+s_size].reshape(s_shape)
        a = vec[m_size+s_size:].reshape(a_shape)
        return cls(m, s, a)
