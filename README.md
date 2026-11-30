# ⚛️ PolyChem Canvas — Interactive Macromolecular Synthesis & Reaction Lab

[![Live App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://polychem-canvas.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

**Live Interactive Lab:** [https://polychem-canvas.streamlit.app/](https://polychem-canvas.streamlit.app/)

**PolyChem Canvas** is a tactile, browser-based molecular physics and polymer chemistry sandbox built with **Python, Streamlit, HTML5 Canvas, and the Web Audio API**. Styled like an interactive archival laboratory monograph, it allows students, chemists, and materials engineers to inject real monomers, manipulate chains directly on screen, and observe both **Chain-Growth Radical Addition** and **Step-Growth Condensation Polymerization** in real time.

---

## ✨ Key Features

### 1. Dual Polymerization Mechanisms
* **Chain-Growth Free-Radical Addition (`C=C` → `–C–C–`):**
  * Inject vinyl monomers including **Vinyl Chloride** (`CH₂=CHCl`), **Ethylene** (`CH₂=CH₂`), and **Styrene** (`CH₂=CH(Ph)`).
  * Trigger **Free-Radical Initiation (`R•`)** to open `π`-bonds and watch active radical tips propagate across the vessel.
  * Control **Stereoregularity (Tacticity)** across **Isotactic**, **Syndiotactic**, and **Atactic** configurations, as well as **Random**, **Alternating**, and **Block** copolymer sequence rules.
* **Step-Growth Polycondensation (`–COOH` + `–NH₂` → `–CO–NH–` + `H₂O`):**
  * Synthesize **Nylon-6,6** (*Poly(hexamethylene adipamide)*) from bifunctional **Adipic Acid** (`HOOC–(CH₂)₄–COOH`) and **Hexamethylenediamine** (`H₂N–(CH₂)₆–NH₂`).
  * Models true oligomer-to-oligomer coupling, amide linkage formation, Le Chatelier condensate suppression, and real-time **H₂O vapor elimination & vacuum purging** (automatically subtracting `18.015 g/mol` per condensation bond).

### 2. Vulcanization & Interactive Molecular Physics
* **Sulfur Cross-Linking (`S–S` Bridges):** Convert linear thermoplastic chains into cross-linked elastomeric networks that resist chain slippage.
* **Direct Canvas Manipulation:** Click and drag any monomer or polymer chain to stir the reaction mixture, induce collisions, or stretch covalent spring bonds.
* **Live IUPAC Repeating-Unit Blueprint:** Dynamically renders bracketed structural notation (e.g., `—[CH₂–CHCl]ₙ—` and `—[NH–(CH₂)₆–NH–CO–(CH₂)₄–CO]ₙ—`), Degree of Polymerization (`DPₙ`), and Molar Mass (`M_w`).

### 3. Zero-Dependency Acoustic Bond Synthesis (Web Audio API)
* Synthesizes real-time tactile audio cues with zero external audio files:
  * **Radical Addition:** Pitch-scaled covalent snap proportional to growing chain length (`DPₙ`).
  * **Condensation & H₂O Release:** Harmonic amide chime paired with filtered white-noise vapor hiss.
  * **Sulfur Vulcanization:** Low-frequency elastic disulfide pluck.

---

## 🛠️ Tech Stack
* **Frontend & Physics Engine:** HTML5 Canvas, Vanilla ES6+, SVG Structural Renderer, Web Audio API
* **Host Application:** Python 3, Streamlit (`streamlit.components.v1`)

---

## 🚀 Local Installation & Running

```bash
# 1. Clone the repository
git clone [https://github.com/DulsaraPrasad/polychem-canvas.git](https://github.com/DulsaraPrasad/polychem-canvas.git)
cd polychem-canvas

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies and launch
pip install -r requirements.txt
streamlit run app.py
