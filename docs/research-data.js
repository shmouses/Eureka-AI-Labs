/* Generated from registry; do not edit. */
window.EUREKA_DATA = {
  "programs": [
    {
      "id": "perception-and-inference",
      "name": "Scientific Perception & Inference",
      "question": "How can AI extract reliable scientific knowledge from observations?",
      "status": "active",
      "color": "#0d9488"
    },
    {
      "id": "modeling-and-simulation",
      "name": "Scientific Modeling & Simulation",
      "question": "How can AI represent, predict and simulate physical systems?",
      "status": "active",
      "color": "#2563eb"
    },
    {
      "id": "reasoning-and-agency",
      "name": "Scientific Reasoning & Agency",
      "question": "How can AI formulate hypotheses, plan experiments and make scientific decisions?",
      "status": "active",
      "color": "#9333ea"
    },
    {
      "id": "learning-and-generalization",
      "name": "Scientific Learning & Generalization",
      "question": "How can scientific capabilities transfer across unfamiliar problems and physical domains?",
      "status": "emerging",
      "color": "#d97706"
    }
  ],
  "projects": [
    {
      "id": "scireason-rl",
      "name": "SciReason-RL",
      "status": "proposed",
      "primary_program": "reasoning-and-agency",
      "secondary_programs": [
        "learning-and-generalization"
      ],
      "description": "Benchmark and compare scientific sequential decision strategies."
    },
    {
      "id": "eelspecnet",
      "name": "EELSpecNet",
      "status": "existing",
      "primary_program": "perception-and-inference",
      "secondary_programs": [],
      "description": "Deep learning for EELS spectral signal reconstruction."
    },
    {
      "id": "richardson-lucy-net",
      "name": "Richardson-Lucy-Net",
      "status": "existing",
      "primary_program": "perception-and-inference",
      "secondary_programs": [],
      "description": "Potential signal reconstruction asset."
    },
    {
      "id": "spectrum-image-analysis",
      "name": "SpectrumImageAnalysisPy",
      "status": "existing",
      "primary_program": "perception-and-inference",
      "secondary_programs": [],
      "description": "Potential microscopy spectral-image analysis asset."
    },
    {
      "id": "spdfem",
      "name": "SPDFEM",
      "status": "existing",
      "primary_program": "modeling-and-simulation",
      "secondary_programs": [],
      "description": "Finite-element electromagnetic and photonic simulation."
    },
    {
      "id": "automatoor",
      "name": "AutoMatOOr",
      "status": "existing",
      "primary_program": "reasoning-and-agency",
      "secondary_programs": [
        "modeling-and-simulation"
      ],
      "description": "Scientific ML and optimization workflow."
    },
    {
      "id": "autorec",
      "name": "AutoREC",
      "status": "existing",
      "primary_program": "reasoning-and-agency",
      "secondary_programs": [
        "learning-and-generalization"
      ],
      "description": "Reinforcement learning for electrochemical circuit model generation."
    },
    {
      "id": "hitl-active-learning",
      "name": "Human-in-the-loop Adaptive Active Learning",
      "status": "existing",
      "primary_program": "reasoning-and-agency",
      "secondary_programs": [],
      "description": "Sequential optimization of experimental conditions."
    },
    {
      "id": "soke-graph",
      "name": "SOKE Graph",
      "status": "existing",
      "primary_program": "reasoning-and-agency",
      "secondary_programs": [
        "perception-and-inference"
      ],
      "description": "Scientific knowledge representation and reasoning."
    }
  ],
  "laboratories": [
    {
      "id": "electron-microscopy-lab",
      "name": "Electron Microscopy Lab",
      "status": "in-development",
      "domain": "Microscopy and spectroscopy"
    },
    {
      "id": "photonics-lab",
      "name": "Computational Photonics Lab",
      "status": "proposed",
      "domain": "Photonics and electromagnetic simulation"
    },
    {
      "id": "electrochemistry-lab",
      "name": "Electrochemistry Lab",
      "status": "proposed",
      "domain": "Electrochemical models and measurements"
    },
    {
      "id": "materials-discovery-lab",
      "name": "Materials Discovery Lab",
      "status": "proposed",
      "domain": "Adaptive materials and process optimization"
    },
    {
      "id": "synthetic-discovery-lab",
      "name": "Synthetic Scientific Discovery",
      "status": "proposed",
      "domain": "Procedurally generated experimental decision tasks"
    }
  ],
  "relationships": [
    {
      "source": "eelspecnet",
      "target": "electron-microscopy-lab",
      "kind": "observation-processing",
      "status": "proposed"
    },
    {
      "source": "spectrum-image-analysis",
      "target": "electron-microscopy-lab",
      "kind": "observation-processing",
      "status": "proposed"
    },
    {
      "source": "richardson-lucy-net",
      "target": "electron-microscopy-lab",
      "kind": "observation-processing",
      "status": "proposed"
    },
    {
      "source": "spdfem",
      "target": "photonics-lab",
      "kind": "simulation",
      "status": "proposed"
    },
    {
      "source": "autorec",
      "target": "electrochemistry-lab",
      "kind": "decision-policy",
      "status": "proposed"
    },
    {
      "source": "hitl-active-learning",
      "target": "materials-discovery-lab",
      "kind": "prior-research",
      "status": "proposed"
    },
    {
      "source": "automatoor",
      "target": "scireason-rl",
      "kind": "baseline-candidate",
      "status": "proposed"
    },
    {
      "source": "scireason-rl",
      "target": "synthetic-discovery-lab",
      "kind": "benchmark",
      "status": "proposed"
    },
    {
      "source": "scireason-rl",
      "target": "electron-microscopy-lab",
      "kind": "benchmark",
      "status": "proposed"
    }
  ]
};
