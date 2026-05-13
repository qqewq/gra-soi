https://orcid.org/my-orcid?orcid=0009-0004-1872-1153
------------
https://doi.org/10.5281/zenodo.20158946
----------------
GRA-SubjectObject-Interface (gra-soi)
=====================================

Пересечение субъекта и объекта как интерфейсное многообразие Σ в ландшафте GRA-обнулёнки. Фреймворк для согласования самости, мира и парадоксального поиска глобальных минимумов — от когнитивных архитектур до задач тысячелетия.

Intersection of subject and object as an interface manifold Σ in the GRA zeroing landscape. A framework for aligning self, world, and paradox-driven search for global minima — from cognitive architectures to Millennium-level problems.

---

## Интуиция / Intuition

Находясь внутри собственного «Я», мы не видим поверхность своего тела как математический объект — она лежит на границе субъективного и объективного. Это пересечение порождает **интерфейсное многообразие Σ** — место, где мир и самость локально согласованы, но глобально конфликтуют.

GRA-бульдозер использует парадоксы, чтобы выйти на эту поверхность, построить кротовые норы между «окопами» теорий и обнулить пену, приближаясь к абсолютному когнитивному вакууму.

Being inside our own “Self”, we cannot see the surface of our body as a mathematical object — it lives exactly at the boundary between subjective and objective. This intersection gives rise to the **interface manifold Σ**: a locus where world and self are locally consistent but globally in conflict.

The GRA bulldozer uses paradoxes to reach this surface, carve wormholes between “trenches” of theories, and zero the foam, moving towards an absolute cognitive vacuum.

---

## Математика за 10 секунд / Math in 10 seconds

Состояние:

\[
\Psi = (M, S, A),
\]

где \(M\) — модель мира, \(S\) — слой субъектности, \(A\) — активное состояние.

Полная пена:

\[
\Phi_{\text{tot}} = \Phi_{\text{cog}} + \lambda_{\text{subj}}\cdot(\Phi_{\text{self}} + \Phi_{\text{ego}} + \Phi_{\text{soc}}).
\]

Интерфейсное многообразие:

\[
\Sigma = \{ \Psi \mid \nabla_M \Phi_{\text{cog}} = 0,\ \nabla_{S,A} \Phi_{\text{subj}} = 0 \}.
\]

Парадокс-инъекция:

\[
\Gamma_\theta(\Psi) = \Psi + \varepsilon\, v_\theta,\quad \langle v_\theta, \nabla \Phi_{\text{tot}} \rangle = 0.
\]

Туннель:

\[
\Phi_\theta = \Phi_{\text{tot}} + \Pi_\theta,
\]

где \(\Pi_\theta\) создаёт отрицательную кривизну между минимумами \(\mu_i,\mu_j\).

Поток бульдозера:

\[
\frac{d\Psi}{dt} = -\nabla \Phi_\theta + \beta\,\operatorname{div} T.
\]

---

State:

\[
\Psi = (M, S, A),
\]

where \(M\) is the world model, \(S\) is the subjectivity layer, \(A\) is active cognition.

Total foam:

\[
\Phi_{\text{tot}} = \Phi_{\text{cog}} + \lambda_{\text{subj}}\cdot(\Phi_{\text{self}} + \Phi_{\text{ego}} + \Phi_{\text{soc}}).
\]

Interface manifold:

\[
\Sigma = \{ \Psi \mid \nabla_M \Phi_{\text{cog}} = 0,\ \nabla_{S,A} \Phi_{\text{subj}} = 0 \}.
\]

Paradox injection:

\[
\Gamma_\theta(\Psi) = \Psi + \varepsilon\, v_\theta,\quad \langle v_\theta, \nabla \Phi_{\text{tot}} \rangle = 0.
\]

Wormhole:

\[
\Phi_\theta = \Phi_{\text{tot}} + \Pi_\theta,
\]

where \(\Pi_\theta\) induces negative curvature between minima \(\mu_i,\mu_j\).

Bulldozer flow:

\[
\frac{d\Psi}{dt} = -\nabla \Phi_\theta + \beta\,\operatorname{div} T.
\]

---

## Установка / Installation

```bash
git clone https://github.com/qqewq/gra-soi.git
cd gra-soi
pip install -e .
```

---

## Быстрый старт / Quick start

Мини-игрушка: ландшафт самости + парадокс + туннель + шаг бульдозера.

Mini toy example: self-landscape + paradox + wormhole + bulldozer step.

```python
from src.state import State
from src.foam import total_foam
from src.paradox import paradox_inject, wormhole_landscape
from src.zeroing import bulldozer_step
import numpy as np

# Игрушечный ландшафт самости / Toy self-landscape
def landscape(psi: State) -> float:
    m, s, a = psi.m, psi.s, psi.a
    return (m**2 - 1)**2 + 0.5 * s**2 + 0.1 * a**2 + 0.3 * (m - s)**2

psi = State(m=2.0, s=0.8, a=0.1)

for cycle in range(10):
    # Парадокс-инъекция / Paradox injection
    v = paradox_inject(psi, landscape, epsilon=0.1)
    psi_paradox = State(*(np.array(psi) + v))

    # Туннель между минимумами / Wormhole between minima
    phi_worm = wormhole_landscape(
        landscape,
        minima=[(0.0, -1.0), (1.0, 1.0)]  # пример ям / example wells
    )

    # Шаг бульдозера / Bulldozer step
    psi = bulldozer_step(psi_paradox, phi_worm, beta=0.2, dt=0.01)
    print(psi, total_foam(psi, landscape))
```

---

## Структура / Project structure

- `theory/` — LaTeX-статья и заметки по формализму Σ, кротовым норам и теоремам об улучшении.
- `src/` — ядро фреймворка: состояние, пена, обнуление, парадокс, интерфейс, агенты.
- `experiments/` — сценарии: граница Я/тело, научный ландшафт, аланская этика, meta-агент.
- `notebooks/` — Jupyter-эксперименты и визуальные прототипы.
- `dashboard/` — Streamlit-дэшборд для визуализации ландшафта, туннелей и траекторий.
- `tests/` — юнит-тесты.

- `theory/` — LaTeX paper and notes for Σ, wormholes, and improvement theorems.
- `src/` — core framework: state, foam, zeroing, paradox, interface, agents.
- `experiments/` — scenarios: self/body boundary, scientific landscape, Alan ethics, meta-agent.
- `notebooks/` — Jupyter experiments and visual prototypes.
- `dashboard/` — Streamlit dashboard for landscape, tunnels, and trajectories.
- `tests/` — unit tests.

---

## Лицензия / License

MIT
