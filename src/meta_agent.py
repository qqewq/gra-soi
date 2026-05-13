import numpy as np
import torch
import torch.nn as nn
from src.nn_models import TheoryMappingNet
from src.paradox import detect_trenches, wormhole_landscape
from src.zeroing import bulldozer_step
from src.state import State

class MetaAgentF:
    """"
    Meta-agent that:
    1) collects state history and meta-levels,
    2) detects tunnels (mu_i, mu_j),
    3) trains neural network F approximating transitions between theories,
    4) applies F to generate initial states in new theories.
    """"
    def __init__(self, state_dim, device='cpu', hidden_dim=128):
        self.state_dim = state_dim
        self.device = device
        self.model = TheoryMappingNet(state_dim, hidden_dim).to(device)
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=1e-3)
        self.loss_fn = nn.MSELoss()
        self.history = []
        self.trenches = []
        self.tunnel_pairs = []
        self.mapping_data = []

    def observe_transition(self, psi_before, psi_after, trench_i, trench_j):
        self.tunnel_pairs.append((trench_i, trench_j))
        self.mapping_data.append((psi_before.to_vector(), psi_after.to_vector()))

    def update_trenches(self, states):
        if len(states) == 0:
            return
        vectors = [s.to_vector() for s in states]
        self.trenches = detect_trenches(vectors)

    def train_mapping(self, epochs=50, batch_size=32):
        if len(self.mapping_data) < 2:
            return
        X = torch.tensor([x for x, _ in self.mapping_data], dtype=torch.float32).to(self.device)
        Y = torch.tensor([y for _, y in self.mapping_data], dtype=torch.float32).to(self.device)
        dataset = torch.utils.data.TensorDataset(X, Y)
        loader = torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)

        self.model.train()
        for epoch in range(epochs):
            total_loss = 0
            for batch_x, batch_y in loader:
                pred = self.model(batch_x)
                loss = self.loss_fn(pred, batch_y)
                self.optimizer.zero_grad()
                loss.backward()
                self.optimizer.step()
                total_loss += loss.item()
            if epoch % 10 == 0:
                print(f"Meta-Agent training epoch {epoch}, loss = {total_loss/len(loader):.6f}")

    def map_to_theory(self, psi, target_trench_idx):
        x = torch.tensor(psi.to_vector(), dtype=torch.float32).unsqueeze(0).to(self.device)
        with torch.no_grad():
            y = self.model(x).squeeze(0).cpu().numpy()
        return State.from_vector(y, psi.m.shape, psi.s.shape, psi.a.shape)

    def propose_new_theory(self, psi, landscape_fn, beta=0.2, dt=0.1, steps=10):
        if len(self.trenches) < 2:
            return None
        current_vec = psi.to_vector()
        distances = [np.linalg.norm(current_vec - mu) for mu in self.trenches]
        target_idx = np.argmax(distances)
        psi_mapped = self.map_to_theory(psi, target_idx)
        phi_worm = wormhole_landscape(landscape_fn,
                                      [self.trenches[target_idx], self.trenches[0]],
                                      lambda_=0.3, sigma=0.5)
        for _ in range(steps):
            psi_mapped = bulldozer_step(psi_mapped, phi_worm, beta=beta, dt=dt)
        return psi_mapped
