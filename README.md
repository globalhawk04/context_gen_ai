# CognitiveCompiler 🧠⚙️


## notes:
This represents sophisticated thinking about prompt design, but I suspect in practice, a well-crafted 3-sentence prompt often outperforms a 15-token compiled instruction set. The complexity may be fighting the medium rather than leveraging it.  Hwoever the key point here is to document power tokens and understand that there are certian words that heavily influence outcome.  

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Production%20Ready-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**CognitiveCompiler** is a Neuro-Symbolic Prompt Engineering Engine designed to move beyond "vibes-based" prompting. It treats prompt engineering as a structural science, compiling high-level cognitive tokens into precise, conflict-free System Instructions for Large Language Models (LLMs).

> **Problem:** Complex prompts often degrade into "semantic drift" where instructions contradict each other or the model hallucinates.
> 
> **Solution:** CognitiveCompiler uses a registry of verified "Power Tokens," a logical conflict detection engine, and analog intensity weighting to ensure the LLM enters the exact latent space required for the task.

## 🚀 Key Features

*   **📚 The Master Registry:** Over 50+ high-leverage cognitive tokens across 14 domains (Meta-Cognition, Physics, Game Theory, Material Science, etc.).
*   **🛡️ Logic Gates (Conflict Detection):** Automatically detects structural contradictions in your prompt stack (e.g., trying to be "Diplomatic" while requesting a "Pre-Mortem" critique) to prevent model instability.
*   **🎚️ Analog Intensity Weights:** Move beyond binary instructions. Tune specific modules to `Low`, `Standard`, `High`, `Extreme`, or `Absolute` priority.
*   **💾 Persona Presets:** Save and load complex cognitive stacks (e.g., "The Quantum Physicist" or "The Systems Architect") for reusable workflows.

## 📦 Installation

No dependencies required. This is a pure Python implementation compatible with Python 3.8+.

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/CognitiveCompiler.git
   ```
2. Import the class into your workflow:
   ```python
   from cognitive_compiler import CognitiveCompiler
   ```

## 🛠️ Usage

### 1. Basic Compilation
Compile a stack of cognitive modes into a system prompt.

```python
from cognitive_compiler import CognitiveCompiler

compiler = CognitiveCompiler()

# Define your stack
stack = [
    "Chain of Thought",     # Logic
    "Tree of Thoughts",     # Advanced Branching
    "Syntactic Rigor",      # Professional Tone
    "Epistemic Humility"    # Safety
]

# Compile to string
print(compiler.compile(stack))
```

### 2. Advanced Usage: Weights & Context
Create a highly specific persona for a complex task.

```python
# The "Systems Architect" Stack
architect_stack = [
    "Latent Space",          # Structural Analysis
    "Mermaid_Graph",         # Visualization
    "Pre-Mortem",            # Failure Analysis
    "TRIZ"                   # Inventive Problem Solving
]

# Set Intensities
weights = {
    "Mermaid_Graph": "High",     # Force visual output
    "Pre-Mortem": "Extreme",     # Be highly critical of failures
    "TRIZ": "Standard"
}

# Compile with a specific Mission Context
prompt = compiler.compile(
    architect_stack, 
    weights=weights, 
    context="Design a distributed microservices architecture for a high-frequency trading platform."
)

print(prompt)
```

## 🧠 The Domain Registry

The compiler includes pre-defined tokens for specific domains:

| Domain | Examples |
| :--- | :--- |
| **Meta-Cognitive** | `Chain of Thought`, `Reflexion`, `First Principles` |
| **Engineering Physics** | `Constraint Satisfaction`, `Topology Optimization`, `Dimensional Analysis` |
| **Strategy & Foresight** | `Pre-Mortem`, `Second_Order_Effects`, `Game Theoretic` |
| **Coding & Compute** | `Vectorization`, `O-Notation Awareness`, `Modular Architecture` |
| **Visual Thinking** | `Mermaid_Graph`, `ASCII_Art`, `Spatial_Reasoning` |
| **Pedagogy** | `Feynman`, `ELI5`, `Socratic`, `Maieutic` |
| **Safety & Alignment** | `Epistemic Humility`, `Input Sanitization`, `Tabula Rasa` |

*See `cognitive_compiler.py` for the full dictionary definitions.*

## ⚠️ Conflict Detection

The engine prevents you from creating unstable prompts.

**Example:**
If you try to combine **"Diplomatic"** (soft power) with **"Pre-Mortem"** (brutal failure analysis), the compiler will output:

> `⚠️ CONFLICT DETECTED: [Pre-Mortem] vs [Diplomatic]. Model behavior may be unstable.`

## 🤝 Contributing

Contributions are welcome! If you have researched new "Power Tokens" or discovered new prompt injection conflicts:

1.  Fork the repository.
2.  Add your token to `self.registry` or conflict to `self.conflicts`.
3.  Submit a Pull Request.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

*Built for the next generation of AI Orchestration.*
