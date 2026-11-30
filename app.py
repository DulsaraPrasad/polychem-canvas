import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="PolyChem Canvas | Chain-Growth & Step-Growth Polymer Lab",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stSidebar"] {
        display: none !important;
    }
    .stApp {
        background-color: #F4F1EA !important;
    }
    .block-container {
        padding: 0.6rem 1.2rem 0.6rem 1.2rem !important;
        max-width: 100% !important;
    }
    iframe {
        border: none !important;
        border-radius: 14px !important;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

POLYCHEM_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>PolyChem Canvas</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap');

  :root {
    --paper: #FAF8F3;
    --paper-alt: #EFECE4;
    --ink: #18181B;
    --ink-muted: #52525B;
    --border: #D6D1C4;
    --accent-orange: #EA580C;
    --accent-blue: #0284C7;
    --accent-green: #059669;
    --accent-purple: #7C3AED;
    --accent-crimson: #DC2626;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Space Grotesk', sans-serif;
    background: var(--paper);
    color: var(--ink);
    height: 100vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    user-select: none;
  }

  /* Top Monomer Reagent Dock */
  .top-dock {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 9px 16px;
    background: #FFFFFF;
    border-bottom: 1.5px solid var(--border);
    gap: 10px;
    flex-wrap: wrap;
  }

  .brand {
    display: flex;
    align-items: center;
    gap: 9px;
  }
  .brand-badge {
    background: var(--ink);
    color: #FAF8F3;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 8px;
    border-radius: 4px;
    letter-spacing: 0.06em;
  }
  .brand h1 {
    font-size: 16px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }

  .reagent-shelf {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }

  .shelf-divider {
    width: 1.5px;
    height: 24px;
    background: var(--border);
    margin: 0 3px;
  }

  .reagent-btn {
    display: flex;
    align-items: center;
    gap: 6px;
    background: var(--paper);
    border: 1.5px solid var(--border);
    border-radius: 8px;
    padding: 5px 9px;
    cursor: pointer;
    transition: all 0.14s ease;
    font-family: 'Space Grotesk', sans-serif;
  }
  .reagent-btn:hover {
    border-color: var(--ink);
    transform: translateY(-1px);
    background: #FFFFFF;
    box-shadow: 0 3px 8px rgba(0,0,0,0.06);
  }
  .reagent-btn:active { transform: translateY(0); }
  .dot {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    border: 1.5px solid rgba(0,0,0,0.25);
  }
  .reagent-name { font-size: 12px; font-weight: 600; color: var(--ink); }
  .reagent-formula {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 10.5px;
    color: var(--ink-muted);
  }

  /* Main Workspace Split */
  .workspace {
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 355px;
    min-height: 0;
  }

  .canvas-wrap {
    position: relative;
    background-color: var(--paper);
    background-image: radial-gradient(#CFC9BA 1px, transparent 1px);
    background-size: 22px 22px;
    overflow: hidden;
  }
  canvas {
    display: block;
    width: 100%;
    height: 100%;
    cursor: grab;
  }
  canvas:active { cursor: grabbing; }

  .canvas-hint {
    position: absolute;
    top: 12px;
    left: 14px;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(6px);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 5px 10px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    color: var(--ink-muted);
    pointer-events: none;
  }

  .mode-pill {
    position: absolute;
    top: 12px;
    right: 14px;
    background: #18181B;
    color: #FAF8F3;
    border-radius: 6px;
    padding: 5px 10px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    pointer-events: none;
  }

  /* Right Structural Monograph Inspector */
  .inspector {
    background: #FFFFFF;
    border-left: 1.5px solid var(--border);
    padding: 13px 15px;
    display: flex;
    flex-direction: column;
    gap: 11px;
    overflow-y: auto;
  }

  .panel-title {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 10.5px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--ink-muted);
    margin-bottom: 4px;
  }

  .blueprint-box {
    background: var(--paper);
    border: 1.5px solid var(--border);
    border-radius: 10px;
    padding: 8px;
    text-align: center;
  }

  .stat-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 7px;
  }
  .stat-card {
    background: var(--paper);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 7px 9px;
  }
  .stat-k { font-size: 10.5px; color: var(--ink-muted); }
  .stat-v {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 13.5px;
    font-weight: 600;
    color: var(--ink);
    margin-top: 2px;
  }

  .control-group {
    display: flex;
    flex-direction: column;
    gap: 5px;
    padding-top: 6px;
    border-top: 1px dashed var(--border);
  }
  .seg-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 4px;
    background: var(--paper-alt);
    padding: 3px;
    border-radius: 7px;
  }
  .seg-btn {
    border: none;
    background: transparent;
    padding: 5px 4px;
    font-size: 11px;
    font-weight: 600;
    font-family: 'Space Grotesk', sans-serif;
    border-radius: 5px;
    cursor: pointer;
    color: var(--ink-muted);
  }
  .seg-btn.active {
    background: #FFFFFF;
    color: var(--ink);
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  }

  .material-card {
    background: #FFF7ED;
    border: 1.5px solid #FDBA74;
    border-radius: 9px;
    padding: 9px 11px;
  }
  .material-card.polyamide {
    background: #EFF6FF;
    border-color: #93C5FD;
  }
  .material-name {
    font-size: 13px;
    font-weight: 700;
    color: #9A3412;
  }
  .material-card.polyamide .material-name {
    color: #1E40AF;
  }
  .material-desc {
    font-size: 11.5px;
    color: #7C2D12;
    line-height: 1.4;
    margin-top: 3px;
  }
  .material-card.polyamide .material-desc {
    color: #1E3A8A;
  }

  /* Bottom Reaction Bench Bar */
  .bottom-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 16px;
    background: #FFFFFF;
    border-top: 1.5px solid var(--border);
    gap: 10px;
    flex-wrap: wrap;
  }

  .slider-item {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 11.5px;
    font-weight: 600;
  }
  input[type="range"] {
    accent-color: var(--ink);
    width: 90px;
    cursor: pointer;
  }

  .action-group {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }
  .action-btn {
    border: 1.5px solid var(--ink);
    background: #FFFFFF;
    color: var(--ink);
    font-family: 'Space Grotesk', sans-serif;
    font-size: 11.5px;
    font-weight: 600;
    padding: 5px 9px;
    border-radius: 7px;
    cursor: pointer;
    transition: all 0.12s;
  }
  .action-btn:hover { background: var(--paper-alt); }
  .action-btn.primary {
    background: var(--accent-orange);
    border-color: var(--accent-orange);
    color: #FFFFFF;
  }
  .action-btn.primary:hover { background: #C2410C; }
  .action-btn.condense {
    background: var(--accent-blue);
    border-color: var(--accent-blue);
    color: #FFFFFF;
  }
  .action-btn.condense:hover { background: #0369A1; }
  .action-btn.sulfur.active {
    background: #EAB308;
    border-color: #CA8A04;
    color: #18181B;
  }
  .action-btn.sound.active {
    background: #18181B;
    color: #FAF8F3;
  }
</style>
</head>
<body>

  <!-- Top Reagent Dock -->
  <div class="top-dock">
    <div class="brand">
      <span class="brand-badge">POLYCHEM LAB</span>
      <h1>Chain-Growth & Step-Growth Reactor</h1>
    </div>

    <div class="reagent-shelf">
      <button class="reagent-btn" onclick="injectMonomers('VC', 5)" title="Chain-Growth Addition">
        <span class="dot" style="background:#16A34A;"></span>
        <span class="reagent-name">+ Vinyl Chloride</span>
        <span class="reagent-formula">CH₂=CHCl</span>
      </button>
      <button class="reagent-btn" onclick="injectMonomers('ET', 5)" title="Chain-Growth Addition">
        <span class="dot" style="background:#64748B;"></span>
        <span class="reagent-name">+ Ethylene</span>
        <span class="reagent-formula">CH₂=CH₂</span>
      </button>
      <button class="reagent-btn" onclick="injectMonomers('ST', 4)" title="Chain-Growth Addition">
        <span class="dot" style="background:#2563EB;"></span>
        <span class="reagent-name">+ Styrene</span>
        <span class="reagent-formula">CH₂=CH(Ph)</span>
      </button>

      <div class="shelf-divider"></div>

      <button class="reagent-btn" onclick="injectMonomers('AA', 4)" title="Step-Growth Diacid">
        <span class="dot" style="background:#DC2626;"></span>
        <span class="reagent-name">+ Adipic Acid</span>
        <span class="reagent-formula">HOOC–(CH₂)₄–COOH</span>
      </button>
      <button class="reagent-btn" onclick="injectMonomers('HMDA', 4)" title="Step-Growth Diamine">
        <span class="dot" style="background:#0284C7;"></span>
        <span class="reagent-name">+ Hexamethylenediamine</span>
        <span class="reagent-formula">H₂N–(CH₂)₆–NH₂</span>
      </button>
    </div>
  </div>

  <!-- Center Canvas + Structural Monograph -->
  <div class="workspace">
    <div class="canvas-wrap">
      <div class="canvas-hint" id="hint-banner">
        DRAG molecules to stir • Acoustic synthesis plays distinct bond &amp; H₂O release tones
      </div>
      <div class="mode-pill" id="mechanism-pill">MECHANISM: STEP-GROWTH CONDENSATION</div>
      <canvas id="reactor"></canvas>
    </div>

    <div class="inspector">
      <div>
        <div class="panel-title">Live Repeating Unit Blueprint</div>
        <div class="blueprint-box" id="svg-blueprint"></div>
      </div>

      <div class="stat-grid">
        <div class="stat-card">
          <div class="stat-k">Longest Chain (DP n)</div>
          <div class="stat-v" id="stat-dp">0 units</div>
        </div>
        <div class="stat-card">
          <div class="stat-k">Molar Mass (M_w)</div>
          <div class="stat-v" id="stat-mw">0 g/mol</div>
        </div>
        <div class="stat-card">
          <div class="stat-k">Unreacted Monomers</div>
          <div class="stat-v" id="stat-free">0</div>
        </div>
        <div class="stat-card">
          <div class="stat-k" id="stat-fourth-label">H₂O Condensed Out</div>
          <div class="stat-v" id="stat-fourth">0 mol</div>
        </div>
      </div>

      <div class="control-group">
        <div class="panel-title">Chain-Growth Tacticity</div>
        <div class="seg-row" id="tacticity-group">
          <button class="seg-btn active" onclick="setTacticity('isotactic', this)">Isotactic</button>
          <button class="seg-btn" onclick="setTacticity('syndiotactic', this)">Syndiotactic</button>
          <button class="seg-btn" onclick="setTacticity('atactic', this)">Atactic</button>
        </div>
      </div>

      <div class="control-group">
        <div class="panel-title">Addition Copolymer Rule</div>
        <div class="seg-row" id="seq-group">
          <button class="seg-btn active" onclick="setSequence('random', this)">Random</button>
          <button class="seg-btn" onclick="setSequence('alternating', this)">Alternating</button>
          <button class="seg-btn" onclick="setSequence('block', this)">Block</button>
        </div>
      </div>

      <div class="material-card polyamide" id="material-card">
        <div class="material-name" id="mat-title">Nylon-6,6 [Poly(hexamethylene adipamide)]</div>
        <div class="material-desc" id="mat-desc">
          Step-growth condensation of Adipic Acid + Hexamethylenediamine eliminates H₂O to form strong hydrogen-bonded –CO–NH– amide linkages.
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Reaction Bench Controls -->
  <div class="bottom-bar">
    <div style="display:flex; align-items:center; gap:12px; flex-wrap:wrap;">
      <div class="slider-item">
        <span>Temp (T):</span>
        <input type="range" id="temp-slider" min="25" max="280" value="215" oninput="updateTemp(this.value)" />
        <span id="temp-val" style="font-family:'IBM Plex Mono',monospace;">215 °C</span>
      </div>
      <div class="slider-item">
        <span>Kinetics:</span>
        <input type="range" id="rate-slider" min="1" max="10" value="7" />
      </div>
    </div>

    <div class="action-group">
      <button class="action-btn sound active" id="sound-btn" onclick="toggleSound()">🔊 Sound: ON</button>
      <button class="action-btn condense" onclick="triggerCondensationPulse()">💧 Condense (–H₂O)</button>
      <button class="action-btn" onclick="purgeWater()">💨 Purge H₂O</button>
      <button class="action-btn primary" onclick="igniteRadicals()">⚡ Ignite Radicals</button>
      <button class="action-btn sulfur" id="sulfur-btn" onclick="toggleSulfur()">🧪 S–S Link</button>
      <button class="action-btn" onclick="loadPresetNylon()">Nylon-6,6</button>
      <button class="action-btn" onclick="loadPresetPVC()">PVC</button>
      <button class="action-btn" onclick="clearReactor()">Clear</button>
    </div>
  </div>

<script>
// -----------------------------------------------------------------------------
// Web Audio API Acoustic Synthesis Engine (Zero External Audio Assets)
// -----------------------------------------------------------------------------
let audioCtx = null;
let soundEnabled = true;
let lastSoundTime = 0;

function ensureAudio() {
  if (!soundEnabled) return null;
  if (!audioCtx) {
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    audioCtx = new AudioContext();
  }
  if (audioCtx.state === 'suspended') {
    audioCtx.resume();
  }
  return audioCtx;
}

window.addEventListener('pointerdown', () => ensureAudio(), { once: false });

function toggleSound() {
  soundEnabled = !soundEnabled;
  const btn = document.getElementById('sound-btn');
  btn.textContent = soundEnabled ? '🔊 Sound: ON' : '🔇 Sound: OFF';
  btn.classList.toggle('active', soundEnabled);
  if (soundEnabled) {
    ensureAudio();
    playBondSound('inject', 1);
  }
}

function playBondSound(kind, chainLen = 2) {
  const ctxAudio = ensureAudio();
  if (!ctxAudio) return;

  const now = ctxAudio.currentTime;
  // Throttle overlapping simultaneous collisions so audio stays clean
  if (now - lastSoundTime < 0.045 && kind !== 'ignite') return;
  lastSoundTime = now;

  if (kind === 'addition') {
    // Crisp rising covalent C-C snap; pitch rises slightly with DP n
    const baseFreq = Math.min(920, 460 + chainLen * 28);
    const osc = ctxAudio.createOscillator();
    const gain = ctxAudio.createGain();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(baseFreq, now);
    osc.frequency.exponentialRampToValueAtTime(baseFreq * 1.48, now + 0.085);

    gain.gain.setValueAtTime(0.001, now);
    gain.gain.linearRampToValueAtTime(0.14, now + 0.01);
    gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.11);

    osc.connect(gain);
    gain.connect(ctxAudio.destination);
    osc.start(now);
    osc.stop(now + 0.12);

  } else if (kind === 'condensation') {
    // Warm amide -CO-NH- chime + soft steam hiss for -H2O elimination
    const freqs = [392.0, 587.33]; // G4 + D5 fifth
    freqs.forEach((f, i) => {
      const osc = ctxAudio.createOscillator();
      const gain = ctxAudio.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(f, now + i * 0.025);
      osc.frequency.exponentialRampToValueAtTime(f * 1.06, now + 0.22);

      gain.gain.setValueAtTime(0.001, now + i * 0.025);
      gain.gain.linearRampToValueAtTime(0.09, now + i * 0.025 + 0.015);
      gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.26);

      osc.connect(gain);
      gain.connect(ctxAudio.destination);
      osc.start(now + i * 0.025);
      osc.stop(now + 0.28);
    });

    // Filtered noise burst for H2O vapor release
    const bufferSize = Math.floor(ctxAudio.sampleRate * 0.14);
    const noiseBuffer = ctxAudio.createBuffer(1, bufferSize, ctxAudio.sampleRate);
    const data = noiseBuffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) data[i] = Math.random() * 2 - 1;

    const noise = ctxAudio.createBufferSource();
    noise.buffer = noiseBuffer;
    const filter = ctxAudio.createBiquadFilter();
    filter.type = 'bandpass';
    filter.frequency.setValueAtTime(2200, now);
    filter.Q.setValueAtTime(2.5, now);

    const nGain = ctxAudio.createGain();
    nGain.gain.setValueAtTime(0.045, now);
    nGain.gain.exponentialRampToValueAtTime(0.0008, now + 0.14);

    noise.connect(filter);
    filter.connect(nGain);
    nGain.connect(ctxAudio.destination);
    noise.start(now);

  } else if (kind === 'crosslink') {
    // Elastic rubbery S-S disulfide pluck
    const osc = ctxAudio.createOscillator();
    const gain = ctxAudio.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(155, now);
    osc.frequency.exponentialRampToValueAtTime(260, now + 0.07);
    osc.frequency.exponentialRampToValueAtTime(195, now + 0.16);

    gain.gain.setValueAtTime(0.001, now);
    gain.gain.linearRampToValueAtTime(0.14, now + 0.012);
    gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.18);

    osc.connect(gain);
    gain.connect(ctxAudio.destination);
    osc.start(now);
    osc.stop(now + 0.19);

  } else if (kind === 'ignite') {
    // High-energy radical initiation spark
    const osc = ctxAudio.createOscillator();
    const gain = ctxAudio.createGain();
    osc.type = 'sawtooth';
    osc.frequency.setValueAtTime(750, now);
    osc.frequency.exponentialRampToValueAtTime(1650, now + 0.09);

    gain.gain.setValueAtTime(0.001, now);
    gain.gain.linearRampToValueAtTime(0.08, now + 0.01);
    gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.11);

    osc.connect(gain);
    gain.connect(ctxAudio.destination);
    osc.start(now);
    osc.stop(now + 0.12);

  } else if (kind === 'inject') {
    // Subtle droplet pip when adding reagents
    const osc = ctxAudio.createOscillator();
    const gain = ctxAudio.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(640, now);
    osc.frequency.exponentialRampToValueAtTime(780, now + 0.045);

    gain.gain.setValueAtTime(0.06, now);
    gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.055);

    osc.connect(gain);
    gain.connect(ctxAudio.destination);
    osc.start(now);
    osc.stop(now + 0.06);
  }
}

// -----------------------------------------------------------------------------
// Reactor Simulation & Rendering
// -----------------------------------------------------------------------------
const canvas = document.getElementById('reactor');
const ctx = canvas.getContext('2d');

let W = 800, H = 600;
function resize() {
  const rect = canvas.parentElement.getBoundingClientRect();
  W = canvas.width = rect.width;
  H = canvas.height = rect.height;
}
window.addEventListener('resize', resize);
resize();

const MONOMERS = {
  VC: {
    code: 'VC',
    mechanism: 'addition',
    name: 'Vinyl Chloride',
    polymer: 'Poly(vinyl chloride) [PVC]',
    mw: 62.5,
    topA: 'H', botA: 'H',
    topB: 'Cl', botB: 'H',
    colorB: '#16A34A',
    desc: 'Polar C–Cl dipoles create strong inter-chain attraction. Rigid, flame-retardant thermoplastic used in structural pipes and cable insulation.'
  },
  ET: {
    code: 'ET',
    mechanism: 'addition',
    name: 'Ethylene',
    polymer: 'Polyethylene [PE]',
    mw: 28.05,
    topA: 'H', botA: 'H',
    topB: 'H', botB: 'H',
    colorB: '#64748B',
    desc: 'Flexible –CH₂–CH₂– hydrocarbon backbone. High chain packing yields tough, chemically inert semi-crystalline HDPE/LDPE.'
  },
  ST: {
    code: 'ST',
    mechanism: 'addition',
    name: 'Styrene',
    polymer: 'Polystyrene [PS]',
    mw: 104.15,
    topA: 'H', botA: 'H',
    topB: 'Ph', botB: 'H',
    colorB: '#2563EB',
    desc: 'Bulky phenyl (–C₆H₅) aromatic rings restrict bond rotation, creating a rigid, glassy transparent polymer.'
  },
  AA: {
    code: 'AA',
    mechanism: 'condensation',
    functionalGroup: 'COOH',
    name: 'Adipic Acid',
    polymer: 'Nylon-6,6 [Poly(hexamethylene adipamide)]',
    mw: 146.14,
    coreLabel: '(CH₂)₄',
    endLabel: 'COOH',
    reactedLabel: 'C=O',
    coreColor: '#FEE2E2',
    coreStroke: '#DC2626',
    endColor: '#DC2626',
    desc: 'Step-growth polycondensation of Adipic Acid + Hexamethylenediamine eliminates H₂O to form strong hydrogen-bonded –CO–NH– amide linkages.'
  },
  HMDA: {
    code: 'HMDA',
    mechanism: 'condensation',
    functionalGroup: 'NH2',
    name: 'Hexamethylenediamine',
    polymer: 'Nylon-6,6 [Poly(hexamethylene adipamide)]',
    mw: 116.21,
    coreLabel: '(CH₂)₆',
    endLabel: 'NH₂',
    reactedLabel: 'NH',
    coreColor: '#DBEAFE',
    coreStroke: '#0284C7',
    endColor: '#0284C7',
    desc: 'Step-growth polycondensation of Adipic Acid + Hexamethylenediamine eliminates H₂O to form strong hydrogen-bonded –CO–NH– amide linkages.'
  }
};

let units = [];
let bonds = [];
let waterMolecules = [];
let bondPulses = []; // Visual acoustic ring ripples when bonds form
let crosslinks = [];
let totalWaterReleased = 0;

let tacticity = 'isotactic';
let sequenceRule = 'random';
let temperature = 215;
let sulfurActive = false;
let condensationBoost = 0;
let draggedUnit = null;

function updateTemp(val) {
  temperature = Number(val);
  document.getElementById('temp-val').textContent = `${temperature} °C`;
}

function setTacticity(mode, btn) {
  tacticity = mode;
  document.querySelectorAll('#tacticity-group .seg-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  updateBlueprintSVG();
}

function setSequence(rule, btn) {
  sequenceRule = rule;
  document.querySelectorAll('#seq-group .seg-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
}

function toggleSulfur() {
  sulfurActive = !sulfurActive;
  const btn = document.getElementById('sulfur-btn');
  btn.classList.toggle('active', sulfurActive);
  if (sulfurActive) formSulfurCrosslinks();
  else crosslinks = [];
}

function injectMonomers(typeKey, count) {
  playBondSound('inject');
  const spec = MONOMERS[typeKey];
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    units.push({
      id: Math.random(),
      type: typeKey,
      spec,
      x: W * (0.18 + Math.random() * 0.64),
      y: H * (0.18 + Math.random() * 0.64),
      vx: Math.cos(angle) * 1.4,
      vy: Math.sin(angle) * 1.4,
      angle: angle,
      radical: false
    });
  }
  updateBlueprintSVG();
}

function igniteRadicals() {
  playBondSound('ignite');
  let activated = 0;
  for (const u of units) {
    if (u.spec.mechanism === 'addition' && getDegree(u) < 2 && Math.random() < 0.6) {
      u.radical = true;
      activated++;
    }
  }
  if (activated === 0) {
    const cand = units.find(u => u.spec.mechanism === 'addition' && getDegree(u) < 2);
    if (cand) cand.radical = true;
  }
}

function triggerCondensationPulse() {
  condensationBoost = 90;
  if (temperature < 180) {
    temperature = 220;
    document.getElementById('temp-slider').value = 220;
    updateTemp(220);
  }
  playBondSound('condensation');
}

function purgeWater() {
  waterMolecules.forEach(w => { w.purging = true; });
  condensationBoost = 110;
  playBondSound('inject');
}

function spawnBondPulse(x, y, color) {
  bondPulses.push({ x, y, r: 6, alpha: 0.85, color });
}

function spawnWater(x, y) {
  totalWaterReleased++;
  const angle = Math.random() * Math.PI * 2;
  waterMolecules.push({
    x,
    y,
    vx: Math.cos(angle) * 1.1,
    vy: -0.9 - Math.random() * 0.8,
    alpha: 1.0,
    age: 0,
    purging: false
  });
}

function getDegree(u) {
  let deg = 0;
  for (const b of bonds) {
    if (b.a === u || b.b === u) deg++;
  }
  return deg;
}

function getChainMembers(startUnit) {
  const visited = new Set([startUnit]);
  const queue = [startUnit];
  while (queue.length) {
    const curr = queue.shift();
    for (const b of bonds) {
      const next = b.a === curr ? b.b : (b.b === curr ? b.a : null);
      if (next && !visited.has(next)) {
        visited.add(next);
        queue.push(next);
      }
    }
  }
  return Array.from(visited);
}

function canReact(u1, u2) {
  if (u1 === u2) return false;
  if (getDegree(u1) >= 2 || getDegree(u2) >= 2) return false;
  const chain1 = getChainMembers(u1);
  if (chain1.includes(u2)) return false;

  if (u1.spec.mechanism === 'condensation' && u2.spec.mechanism === 'condensation') {
    const validPair =
      (u1.spec.functionalGroup === 'COOH' && u2.spec.functionalGroup === 'NH2') ||
      (u1.spec.functionalGroup === 'NH2' && u2.spec.functionalGroup === 'COOH');
    if (!validPair) return false;
    return temperature >= 120;
  }

  if (u1.spec.mechanism === 'addition' && u2.spec.mechanism === 'addition') {
    if (!u1.radical && !u2.radical) return false;
    if (sequenceRule === 'alternating') {
      if (u1.type === u2.type && units.some(u => u.spec.mechanism === 'addition' && u.type !== u1.type)) return false;
    } else if (sequenceRule === 'block') {
      if (chain1.length > 1 && chain1.length < 5 && u1.type !== u2.type) return false;
    }
    return true;
  }

  return false;
}

function formSulfurCrosslinks() {
  for (let i = 0; i < units.length; i++) {
    for (let j = i + 1; j < units.length; j++) {
      const a = units[i], b = units[j];
      if (getDegree(a) === 2 && getDegree(b) === 2) {
        const chainA = getChainMembers(a);
        if (!chainA.includes(b)) {
          const d = Math.hypot(a.x - b.x, a.y - b.y);
          if (d < 95 && crosslinks.length < 18) {
            const alreadyLinked = crosslinks.some(c => c.a === a || c.b === a || c.a === b || c.b === b);
            if (!alreadyLinked) {
              crosslinks.push({ a, b, len: 68 });
              spawnBondPulse((a.x + b.x) / 2, (a.y + b.y) / 2, '#CA8A04');
              playBondSound('crosslink');
            }
          }
        }
      }
    }
  }
}

function clearReactor() {
  units = [];
  bonds = [];
  waterMolecules = [];
  bondPulses = [];
  crosslinks = [];
  totalWaterReleased = 0;
  sulfurActive = false;
  document.getElementById('sulfur-btn').classList.remove('active');
  updateInspector();
}

function loadPresetNylon() {
  clearReactor();
  temperature = 225;
  document.getElementById('temp-slider').value = 225;
  updateTemp(225);

  const seq = ['AA', 'HMDA', 'AA', 'HMDA'];
  const startX = W * 0.25;
  const startY = H * 0.46;
  let prev = null;

  seq.forEach((key, idx) => {
    const u = {
      id: Math.random(),
      type: key,
      spec: MONOMERS[key],
      x: startX + idx * 78,
      y: startY + (idx % 2 === 0 ? -7 : 7),
      vx: 0,
      vy: 0,
      angle: 0,
      radical: false
    };
    units.push(u);
    if (prev) {
      bonds.push({ a: prev, b: u, len: 78, type: 'amide' });
    }
    prev = u;
  });

  for (let i = 0; i < 3; i++) {
    spawnWater(startX + 40 + i * 75, startY - 38);
  }

  injectMonomers('AA', 5);
  injectMonomers('HMDA', 5);
  updateBlueprintSVG();
}

function loadPresetPVC() {
  clearReactor();
  temperature = 85;
  document.getElementById('temp-slider').value = 85;
  updateTemp(85);

  const startX = W * 0.24;
  const startY = H * 0.48;
  let prev = null;
  for (let i = 0; i < 7; i++) {
    const u = {
      id: Math.random(),
      type: 'VC',
      spec: MONOMERS.VC,
      x: startX + i * 56,
      y: startY + (i % 2 === 0 ? -8 : 8),
      vx: 0,
      vy: 0,
      angle: 0,
      radical: i === 6
    };
    units.push(u);
    if (prev) {
      bonds.push({ a: prev, b: u, len: 56, type: 'cc' });
    }
    prev = u;
  }
  injectMonomers('VC', 9);
  updateBlueprintSVG();
}

canvas.addEventListener('pointerdown', (e) => {
  ensureAudio();
  const rect = canvas.getBoundingClientRect();
  const mx = e.clientX - rect.left;
  const my = e.clientY - rect.top;
  let best = null, bestD = 42;
  for (const u of units) {
    const d = Math.hypot(u.x - mx, u.y - my);
    if (d < bestD) { bestD = d; best = u; }
  }
  draggedUnit = best;
});

window.addEventListener('pointermove', (e) => {
  if (!draggedUnit) return;
  const rect = canvas.getBoundingClientRect();
  draggedUnit.x = Math.max(48, Math.min(W - 48, e.clientX - rect.left));
  draggedUnit.y = Math.max(48, Math.min(H - 48, e.clientY - rect.top));
  draggedUnit.vx = 0;
  draggedUnit.vy = 0;
});

window.addEventListener('pointerup', () => { draggedUnit = null; });

function stepPhysics() {
  if (condensationBoost > 0) condensationBoost--;
  const thermalAgitation = (temperature / 120) * 0.28;
  const baseRate = Number(document.getElementById('rate-slider').value) * 0.035;
  const stepGrowthBonus = condensationBoost > 0 ? 0.14 : 0.0;

  const activeWaterCount = waterMolecules.length;
  const equilibriumFactor = Math.max(0.25, 1.0 - activeWaterCount * 0.04);

  for (let i = 0; i < units.length; i++) {
    const u = units[i];
    if (u !== draggedUnit) {
      u.vx += (Math.random() - 0.5) * thermalAgitation;
      u.vy += (Math.random() - 0.5) * thermalAgitation;
      u.vx *= 0.91;
      u.vy *= 0.91;
      u.x += u.vx;
      u.y += u.vy;

      const margin = u.spec.mechanism === 'condensation' ? 62 : 48;
      if (u.x < margin) { u.x = margin; u.vx *= -0.7; }
      if (u.x > W - margin) { u.x = W - margin; u.vx *= -0.7; }
      if (u.y < margin) { u.y = margin; u.vy *= -0.7; }
      if (u.y > H - margin) { u.y = H - margin; u.vy *= -0.7; }
    }

    for (let j = i + 1; j < units.length; j++) {
      const v = units[j];
      const dx = v.x - u.x;
      const dy = v.y - u.y;
      const dist = Math.hypot(dx, dy) || 1;

      const minSep = (u.spec.mechanism === 'condensation' || v.spec.mechanism === 'condensation') ? 68 : 50;
      if (dist < minSep) {
        const push = (minSep - dist) * 0.035;
        const nx = dx / dist, ny = dy / dist;
        if (u !== draggedUnit) { u.x -= nx * push; u.y -= ny * push; }
        if (v !== draggedUnit) { v.x += nx * push; v.y += ny * push; }
      }

      const reactDist = (u.spec.mechanism === 'condensation') ? 84 : 62;
      const effProb = u.spec.mechanism === 'condensation'
        ? (baseRate + stepGrowthBonus) * equilibriumFactor
        : baseRate;

      if (dist < reactDist && Math.random() < effProb && canReact(u, v)) {
        const mx = (u.x + v.x) / 2;
        const my = (u.y + v.y) / 2;

        if (u.spec.mechanism === 'condensation') {
          bonds.push({ a: u, b: v, len: 78, type: 'amide' });
          spawnWater(mx, my);
          spawnBondPulse(mx, my, '#0284C7');
          playBondSound('condensation');
        } else {
          bonds.push({ a: u, b: v, len: 56, type: 'cc' });
          if (u.radical && getDegree(u) === 2) u.radical = false;
          if (v.radical && getDegree(v) === 2) v.radical = false;
          if (getDegree(v) === 1) v.radical = true;
          else if (getDegree(u) === 1) u.radical = true;

          const newChainLen = getChainMembers(u).length;
          spawnBondPulse(mx, my, '#EA580C');
          playBondSound('addition', newChainLen);
        }
      }
    }
  }

  for (const b of bonds) {
    const dx = b.b.x - b.a.x;
    const dy = b.b.y - b.a.y;
    const dist = Math.hypot(dx, dy) || 1;
    const diff = (dist - b.len) * 0.18;
    const nx = dx / dist, ny = dy / dist;
    if (b.a !== draggedUnit) { b.a.x += nx * diff; b.a.y += ny * diff; }
    if (b.b !== draggedUnit) { b.b.x -= nx * diff; b.b.y -= ny * diff; }
    b.a.angle = Math.atan2(dy, dx);
    b.b.angle = b.a.angle;
  }

  for (let i = waterMolecules.length - 1; i >= 0; i--) {
    const w = waterMolecules[i];
    w.age++;
    w.vx += (Math.random() - 0.5) * 0.12;
    w.vy += w.purging ? -0.18 : -0.02;
    w.vx *= 0.96;
    w.vy *= 0.97;
    w.x += w.vx;
    w.y += w.vy;
    if (w.purging || w.age > 240) {
      w.alpha -= w.purging ? 0.04 : 0.012;
    }
    if (w.alpha <= 0 || w.y < 15) {
      waterMolecules.splice(i, 1);
    }
  }

  for (let i = bondPulses.length - 1; i >= 0; i--) {
    const p = bondPulses[i];
    p.r += 1.8;
    p.alpha -= 0.038;
    if (p.alpha <= 0) bondPulses.splice(i, 1);
  }

  if (sulfurActive) {
    if (Math.random() < 0.08) formSulfurCrosslinks();
    for (const c of crosslinks) {
      const dx = c.b.x - c.a.x;
      const dy = c.b.y - c.a.y;
      const dist = Math.hypot(dx, dy) || 1;
      const diff = (dist - c.len) * 0.06;
      const nx = dx / dist, ny = dy / dist;
      if (c.a !== draggedUnit) { c.a.x += nx * diff; c.a.y += ny * diff; }
      if (c.b !== draggedUnit) { c.b.x -= nx * diff; c.b.y -= ny * diff; }
    }
  }
}

function drawAtom(x, y, label, fill, textColor = '#FFFFFF', radius = 10) {
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, Math.PI * 2);
  ctx.fillStyle = fill;
  ctx.fill();
  ctx.lineWidth = 1.5;
  ctx.strokeStyle = '#18181B';
  ctx.stroke();

  ctx.fillStyle = textColor;
  ctx.font = '600 9px "IBM Plex Mono", monospace';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(label, x, y + 0.5);
}

function drawPill(x, y, angle, label, fill, stroke, textColor, w = 44, h = 22) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.beginPath();
  ctx.roundRect(-w / 2, -h / 2, w, h, 6);
  ctx.fillStyle = fill;
  ctx.fill();
  ctx.lineWidth = 1.7;
  ctx.strokeStyle = stroke;
  ctx.stroke();

  ctx.fillStyle = textColor;
  ctx.font = '600 10px "IBM Plex Mono", monospace';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(label, 0, 0.5);
  ctx.restore();
}

function render() {
  ctx.clearRect(0, 0, W, H);

  // Visual Acoustic Ripple Rings on Bond Formation
  for (const p of bondPulses) {
    ctx.save();
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
    ctx.strokeStyle = p.color;
    ctx.globalAlpha = Math.max(0, p.alpha);
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.restore();
  }

  // 1. Sulfur Cross-Links
  for (const c of crosslinks) {
    const mx = (c.a.x + c.b.x) / 2;
    const my = (c.a.y + c.b.y) / 2;
    ctx.beginPath();
    ctx.moveTo(c.a.x, c.a.y);
    ctx.lineTo(c.b.x, c.b.y);
    ctx.strokeStyle = '#CA8A04';
    ctx.lineWidth = 2.5;
    ctx.setLineDash([4, 3]);
    ctx.stroke();
    ctx.setLineDash([]);
    drawAtom(mx - 8, my, 'S', '#FACC15', '#18181B', 8.5);
    drawAtom(mx + 8, my, 'S', '#FACC15', '#18181B', 8.5);
  }

  // 2. Covalent Backbone Bonds
  for (const b of bonds) {
    ctx.beginPath();
    ctx.moveTo(b.a.x, b.a.y);
    ctx.lineTo(b.b.x, b.b.y);
    ctx.strokeStyle = b.type === 'amide' ? '#0284C7' : '#18181B';
    ctx.lineWidth = b.type === 'amide' ? 3.5 : 3.2;
    ctx.stroke();

    if (b.type === 'amide') {
      const mx = (b.a.x + b.b.x) / 2;
      const my = (b.a.y + b.b.y) / 2;
      ctx.save();
      ctx.fillStyle = '#FFFFFF';
      ctx.strokeStyle = '#0284C7';
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.roundRect(mx - 22, my - 9, 44, 18, 4);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = '#0369A1';
      ctx.font = '700 8.5px "IBM Plex Mono", monospace';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('CO–NH', mx, my + 0.5);
      ctx.restore();
    }
  }

  // 3. Draw Units
  units.forEach((u, idx) => {
    const deg = getDegree(u);
    const cos = Math.cos(u.angle);
    const sin = Math.sin(u.angle);

    if (u.spec.mechanism === 'condensation') {
      const span = 27;
      const lx = u.x - cos * span;
      const ly = u.y - sin * span;
      const rx = u.x + cos * span;
      const ry = u.y + sin * span;

      ctx.strokeStyle = '#18181B';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(lx, ly);
      ctx.lineTo(rx, ry);
      ctx.stroke();

      const leftLabel = deg >= 1 ? u.spec.reactedLabel : u.spec.endLabel;
      const rightLabel = deg >= 2 ? u.spec.reactedLabel : u.spec.endLabel;

      drawPill(u.x, u.y, u.angle, u.spec.coreLabel, u.spec.coreColor, u.spec.coreStroke, '#18181B', 42, 21);
      drawPill(
        lx, ly, u.angle, leftLabel,
        deg >= 1 ? '#F1F5F9' : u.spec.endColor,
        deg >= 1 ? '#64748B' : '#18181B',
        deg >= 1 ? '#334155' : '#FFFFFF',
        32, 17
      );
      drawPill(
        rx, ry, u.angle, rightLabel,
        deg >= 2 ? '#F1F5F9' : u.spec.endColor,
        deg >= 2 ? '#64748B' : '#18181B',
        deg >= 2 ? '#334155' : '#FFFFFF',
        32, 17
      );
    } else {
      const isPolymerized = deg > 0;
      const halfBond = 13;
      const c1x = u.x - cos * halfBond;
      const c1y = u.y - sin * halfBond;
      const c2x = u.x + cos * halfBond;
      const c2y = u.y + sin * halfBond;

      let flip = 1;
      if (tacticity === 'syndiotactic' && idx % 2 === 1) flip = -1;
      if (tacticity === 'atactic' && Math.sin(u.id * 99) > 0) flip = -1;
      const px = -sin * flip;
      const py = cos * flip;

      ctx.strokeStyle = isPolymerized ? '#18181B' : '#EA580C';
      ctx.lineWidth = 2.6;
      if (isPolymerized) {
        ctx.beginPath();
        ctx.moveTo(c1x, c1y);
        ctx.lineTo(c2x, c2y);
        ctx.stroke();
      } else {
        const offX = -sin * 2.5, offY = cos * 2.5;
        ctx.beginPath();
        ctx.moveTo(c1x + offX, c1y + offY);
        ctx.lineTo(c2x + offX, c2y + offY);
        ctx.moveTo(c1x - offX, c1y - offY);
        ctx.lineTo(c2x - offX, c2y - offY);
        ctx.stroke();
      }

      const arm = 21;
      const p1TopX = c1x + px * arm, p1TopY = c1y + py * arm;
      const p1BotX = c1x - px * arm, p1BotY = c1y - py * arm;
      const p2TopX = c2x + px * arm, p2TopY = c2y + py * arm;
      const p2BotX = c2x - px * arm, p2BotY = c2y - py * arm;

      ctx.strokeStyle = '#52525B';
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(c1x, c1y); ctx.lineTo(p1TopX, p1TopY);
      ctx.moveTo(c1x, c1y); ctx.lineTo(p1BotX, p1BotY);
      ctx.moveTo(c2x, c2y); ctx.lineTo(p2TopX, p2TopY);
      ctx.moveTo(c2x, c2y); ctx.lineTo(p2BotX, p2BotY);
      ctx.stroke();

      drawAtom(p1TopX, p1TopY, u.spec.topA, '#FFFFFF', '#18181B', 8.5);
      drawAtom(p1BotX, p1BotY, u.spec.botA, '#FFFFFF', '#18181B', 8.5);
      const isSpecialB = u.spec.topB !== 'H';
      drawAtom(
        p2TopX, p2TopY,
        u.spec.topB,
        isSpecialB ? u.spec.colorB : '#FFFFFF',
        isSpecialB ? '#FFFFFF' : '#18181B',
        isSpecialB ? 10.5 : 8.5
      );
      drawAtom(p2BotX, p2BotY, u.spec.botB, '#FFFFFF', '#18181B', 8.5);

      drawAtom(c1x, c1y, 'C', '#18181B', '#FFFFFF', 10);
      drawAtom(c2x, c2y, 'C', '#18181B', '#FFFFFF', 10);

      if (u.radical) {
        ctx.beginPath();
        ctx.arc(c2x + cos * 14, c2y + sin * 14, 4.5, 0, Math.PI * 2);
        ctx.fillStyle = '#EA580C';
        ctx.fill();
      }
    }
  });

  // 4. Draw Condensed Water (H2O) Byproduct Molecules
  for (const w of waterMolecules) {
    ctx.save();
    ctx.globalAlpha = Math.max(0, w.alpha);
    ctx.strokeStyle = '#0284C7';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(w.x - 9, w.y + 6);
    ctx.lineTo(w.x, w.y - 2);
    ctx.lineTo(w.x + 9, w.y + 6);
    ctx.stroke();

    drawAtom(w.x, w.y - 2, 'O', '#0284C7', '#FFFFFF', 7.5);
    drawAtom(w.x - 9, w.y + 6, 'H', '#E0F2FE', '#0369A1', 6);
    drawAtom(w.x + 9, w.y + 6, 'H', '#E0F2FE', '#0369A1', 6);

    ctx.fillStyle = '#0369A1';
    ctx.font = '600 8.5px "IBM Plex Mono", monospace';
    ctx.textAlign = 'center';
    ctx.fillText('−H₂O', w.x, w.y - 13);
    ctx.restore();
  }
}

function updateBlueprintSVG() {
  const counts = {};
  let hasCondensation = false;
  let hasAddition = false;

  for (const u of units) {
    counts[u.type] = (counts[u.type] || 0) + 1;
    if (u.spec.mechanism === 'condensation') hasCondensation = true;
    else hasAddition = true;
  }

  const pill = document.getElementById('mechanism-pill');
  const card = document.getElementById('material-card');
  const fourthLabel = document.getElementById('stat-fourth-label');

  if (hasCondensation && !hasAddition) {
    pill.textContent = 'MECHANISM: STEP-GROWTH CONDENSATION (–H₂O)';
    pill.style.background = '#0369A1';
    card.classList.add('polyamide');
    fourthLabel.textContent = 'H₂O Condensed Out';

    document.getElementById('mat-title').textContent = 'Nylon-6,6 [Poly(hexamethylene adipamide)]';
    document.getElementById('mat-desc').textContent =
      'Step-growth condensation of Adipic Acid + Hexamethylenediamine eliminates H₂O to form strong hydrogen-bonded –CO–NH– amide linkages.';

    document.getElementById('svg-blueprint').innerHTML = `
      <svg width="310" height="118" viewBox="0 0 310 118" xmlns="http://www.w3.org/2000/svg">
        <path d="M 28 18 L 18 18 L 18 96 L 28 96" fill="none" stroke="#18181B" stroke-width="2.3"/>
        <path d="M 282 18 L 292 18 L 292 96 L 282 96" fill="none" stroke="#18181B" stroke-width="2.3"/>
        <text x="297" y="102" font-family="IBM Plex Mono" font-size="13" font-weight="600" fill="#18181B">n</text>

        <line x1="6" y1="62" x2="304" y2="62" stroke="#18181B" stroke-width="2"/>

        <rect x="26" y="50" width="32" height="24" rx="4" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.4"/>
        <text x="42" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#0369A1">NH</text>

        <rect x="66" y="50" width="48" height="24" rx="4" fill="#FAF8F3" stroke="#18181B" stroke-width="1.3"/>
        <text x="90" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="10.5" font-weight="600" fill="#18181B">(CH₂)₆</text>

        <rect x="122" y="50" width="32" height="24" rx="4" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.4"/>
        <text x="138" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#0369A1">NH</text>

        <rect x="162" y="50" width="28" height="24" rx="4" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4"/>
        <text x="176" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#B91C1C">C</text>
        <line x1="173" y1="34" x2="173" y2="50" stroke="#DC2626" stroke-width="1.6"/>
        <line x1="179" y1="34" x2="179" y2="50" stroke="#DC2626" stroke-width="1.6"/>
        <text x="176" y="29" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#DC2626">O</text>

        <rect x="198" y="50" width="48" height="24" rx="4" fill="#FAF8F3" stroke="#18181B" stroke-width="1.3"/>
        <text x="222" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="10.5" font-weight="600" fill="#18181B">(CH₂)₄</text>

        <rect x="252" y="50" width="26" height="24" rx="4" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4"/>
        <text x="265" y="66" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#B91C1C">C</text>
        <line x1="262" y1="34" x2="262" y2="50" stroke="#DC2626" stroke-width="1.6"/>
        <line x1="268" y1="34" x2="268" y2="50" stroke="#DC2626" stroke-width="1.6"/>
        <text x="265" y="29" text-anchor="middle" font-family="IBM Plex Mono" font-size="11" font-weight="700" fill="#DC2626">O</text>

        <text x="155" y="112" text-anchor="middle" font-family="IBM Plex Mono" font-size="9.5" fill="#0369A1">Amide Linkage (–CO–NH–) + H₂O Eliminated</text>
      </svg>
    `;
    return;
  }

  pill.textContent = hasAddition && hasCondensation
    ? 'MECHANISM: HYBRID REACTOR VESSEL'
    : 'MECHANISM: CHAIN-GROWTH RADICAL ADDITION';
  pill.style.background = '#18181B';
  card.classList.remove('polyamide');
  fourthLabel.textContent = 'S–S Cross-Links';

  const dominantKey = Object.keys(counts).sort((a, b) => counts[b] - counts[a])[0] || 'VC';
  const spec = MONOMERS[dominantKey];

  document.getElementById('mat-title').textContent =
    Object.keys(counts).length > 1
      ? `Copolymer Alloy (${Object.keys(counts).map(k => MONOMERS[k].code).join('-')})`
      : spec.polymer;

  document.getElementById('mat-desc').textContent =
    crosslinks.length > 0
      ? `Thermoset / Vulcanized Network (${crosslinks.length} S–S bridges): Prevents chain slippage, eliminates melting, and creates elastic memory.`
      : spec.desc;

  if (spec.mechanism === 'addition') {
    document.getElementById('svg-blueprint').innerHTML = `
      <svg width="260" height="118" viewBox="0 0 260 118" xmlns="http://www.w3.org/2000/svg">
        <path d="M 62 16 L 50 16 L 50 104 L 62 104" fill="none" stroke="#18181B" stroke-width="2.5"/>
        <path d="M 198 16 L 210 16 L 210 104 L 198 104" fill="none" stroke="#18181B" stroke-width="2.5"/>
        <text x="216" y="110" font-family="IBM Plex Mono" font-size="14" font-weight="600" fill="#18181B">n</text>

        <line x1="26" y1="60" x2="88" y2="60" stroke="#18181B" stroke-width="2.2"/>
        <line x1="106" y1="60" x2="154" y2="60" stroke="#18181B" stroke-width="2.2"/>
        <line x1="172" y1="60" x2="234" y2="60" stroke="#18181B" stroke-width="2.2"/>

        <line x1="97" y1="33" x2="97" y2="48" stroke="#18181B" stroke-width="2"/>
        <line x1="97" y1="72" x2="97" y2="87" stroke="#18181B" stroke-width="2"/>
        <line x1="163" y1="33" x2="163" y2="48" stroke="#18181B" stroke-width="2"/>
        <line x1="163" y1="72" x2="163" y2="87" stroke="#18181B" stroke-width="2"/>

        <text x="97" y="65" text-anchor="middle" font-family="Space Grotesk" font-size="17" font-weight="700" fill="#18181B">C</text>
        <text x="163" y="65" text-anchor="middle" font-family="Space Grotesk" font-size="17" font-weight="700" fill="#18181B">C</text>

        <text x="97" y="27" text-anchor="middle" font-family="Space Grotesk" font-size="15" font-weight="600" fill="#18181B">${spec.topA}</text>
        <text x="97" y="102" text-anchor="middle" font-family="Space Grotesk" font-size="15" font-weight="600" fill="#18181B">${spec.botA}</text>
        <text x="163" y="27" text-anchor="middle" font-family="Space Grotesk" font-size="15" font-weight="700" fill="${spec.colorB}">${spec.topB}</text>
        <text x="163" y="102" text-anchor="middle" font-family="Space Grotesk" font-size="15" font-weight="600" fill="#18181B">${spec.botB}</text>
      </svg>
    `;
  }
}

function updateInspector() {
  let maxLen = 0, maxMw = 0, freeCount = 0;
  const seen = new Set();
  const hasCondensation = units.some(u => u.spec.mechanism === 'condensation');

  for (const u of units) {
    if (getDegree(u) === 0) freeCount++;
    if (!seen.has(u)) {
      const chain = getChainMembers(u);
      chain.forEach(m => seen.add(m));
      if (chain.length > maxLen) {
        maxLen = chain.length;
        const condensationLinks = chain.filter(m => m.spec.mechanism === 'condensation').length - 1;
        const waterLoss = condensationLinks > 0 ? condensationLinks * 18.015 : 0;
        maxMw = Math.max(0, chain.reduce((acc, m) => acc + m.spec.mw, 0) - waterLoss);
      }
    }
  }

  document.getElementById('stat-dp').textContent = `${maxLen} units`;
  document.getElementById('stat-mw').textContent = `${maxMw.toFixed(1)} g/mol`;
  document.getElementById('stat-free').textContent = `${freeCount}`;
  document.getElementById('stat-fourth').textContent = hasCondensation
    ? `${totalWaterReleased} mol`
    : `${crosslinks.length}`;
}

let frameCount = 0;
function loop() {
  stepPhysics();
  render();
  if (frameCount++ % 15 === 0) updateInspector();
  requestAnimationFrame(loop);
}

loadPresetNylon();
loop();
</script>
</body>
</html>
"""

components.html(POLYCHEM_HTML, height=795, scrolling=False)