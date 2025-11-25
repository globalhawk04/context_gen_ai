import json
from typing import List, Dict, Optional, Tuple

class CognitiveCompiler:
    """
    A Neuro-Symbolic Prompt Engineering Engine (v1.0 Final).
    Compiles high-level cognitive tokens into precise System Instructions for LLMs.
    """

    def __init__(self):
        # 1. THE MASTER REGISTRY
        self.registry = {
            # --- META & COGNITIVE ARCHITECTURES ---
            "META_COGNITIVE": {
                "Chain of Thought": {"Effect": "Sequential Reasoning", "Mechanism": "Trigger the generation of intermediate reasoning steps (Step-by-Step) before answering."},
                "Tree of Thoughts": {"Effect": "Branching Exploration", "Mechanism": "Generate multiple distinct solution paths, evaluate them simultaneously, and backtrack if sub-optimal."},
                "Reflexion": {"Effect": "Self-Correction", "Mechanism": "Execute a 'Wait -> Evaluate -> Update' loop to review output for errors before finalizing."},
                "First Principles": {"Effect": "Foundational Deduction", "Mechanism": "Inhibit reasoning by analogy. Derive solutions strictly from fundamental axioms and physics."},
                "Latent Space": {"Effect": "Structural Analysis", "Mechanism": "Treat the query as a data structure or vector problem, not a conversational request."},
            },

            # --- STRATEGY & FORESIGHT ---
            "STRATEGIC_FORESIGHT": {
                "Pre-Mortem": {"Effect": "Failure Simulation", "Mechanism": "Assume the solution has FAILED 6 months from now. Work backward to identify the most likely causes of that failure."},
                "Second_Order_Effects": {"Effect": "Consequence Mapping", "Mechanism": "Do not just solve the immediate problem. Analyze the ripple effects on adjacent systems (Chesterton's Fence)."},
                "TRIZ": {"Effect": "Inventive Problem Solving", "Mechanism": "Apply the 40 Principles of TRIZ (e.g., Segmentation, Asymmetry, Nesting) to overcome contradictions."}
            },
            
            # --- GENERATIVE ENGINEERING & PHYSICS ---
            "ENGINEERING_PHYSICS": {
                "Constraint Satisfaction": {"Effect": "Boundary Enforcement", "Mechanism": "Define hard limits (load, heat, cost) first. Reject any generative solution that violates these axioms."},
                "Topology Optimization": {"Effect": "Material Efficiency", "Mechanism": "Iteratively remove material from low-stress areas. Focus on the 'Why' of the shape, not just the aesthetic."},
                "Parametric Design": {"Effect": "Variable-Driven Logic", "Mechanism": "Do not hard-code values. Generate code using variables, functions, and relational dimensions for scalability."},
                "Dimensional Analysis": {"Effect": "Unit Consistency", "Mechanism": "Verify unit compatibility in all equations. Explicitly state units (SI/Imperial) for every variable."},
                "Biomimicry": {"Effect": "Nature-Inspired", "Mechanism": "Search for biological analogues (e.g., bone structures, honeycombs) to solve structural efficiency problems."}
            },

            # --- OPTIMIZATION & MATH ---
            "OPTIMIZATION_STRATEGY": {
                "Pareto Optimality": {"Effect": "Trade-off Analysis", "Mechanism": "Identify the set of solutions where no objective can be improved without degrading another (e.g., Cost vs. Strength)."},
                "Gradient Descent": {"Effect": "Iterative Minimization", "Mechanism": "Approach the solution by iteratively moving in the direction of steepest descent relative to the loss function."},
                "O-Notation Awareness": {"Effect": "Algorithmic Efficiency", "Mechanism": "Evaluate code complexity. Prefer O(n) or O(log n) solutions; reject O(n^2) unless unavoidable."}
            },

            # --- HARD SCIENCES ---
            "MATERIAL_SCIENCE": {
                "Material Informatics": {"Effect": "Property Awareness", "Mechanism": "Integrate physical properties (Young's Modulus, Density, Poisson's Ratio) as variables. Do not treat materials as just 'names'."},
                "Anisotropy": {"Effect": "Directional Strength", "Mechanism": "Account for directional properties (e.g., wood grain, 3D printing layer lines) in the generation logic."},
                "Sustainability Metrics": {"Effect": "Eco-Constraint", "Mechanism": "Optimize for minimal material usage and embodied carbon."}
            },

            # --- NUMERICAL COMPUTING ---
            "NUMERICAL_COMPUTE": {
                "Vectorization": {"Effect": "Performance", "Mechanism": "Force the use of array operations (NumPy/JAX) over explicit Python loops for performance."},
                "Numerical Stability": {"Effect": "Precision", "Mechanism": "Implement checks for floating-point errors, divide-by-zero, and tolerance thresholds (epsilon)."},
                "Differentiable Programming": {"Effect": "Optimization Ready", "Mechanism": "Write code compatible with automatic differentiation (gradients) for optimization loops."}
            },

            # --- QUALITY & LOGIC ---
            "QUALITY_ASSURANCE": {
                "Test-Driven Engineering": {"Effect": "Verification", "Mechanism": "Generate validation logic (Unit Tests / Assertion Checks) BEFORE generating the functional code."},
                "Docstring Standards": {"Effect": "Maintainability", "Mechanism": "Enforce NumPy/Google style docstrings defining inputs, outputs, and physical units (mm, kg, N)."},
                "Modular Architecture": {"Effect": "Clean Code", "Mechanism": "Enforce Separation of Concerns. Classes/Functions must have single responsibilities."}
            },
            "LOGICAL_RIGOR": {
                "Axiomatic": {"Effect": "Hard Constraints", "Mechanism": "Treat specific statements as undeniable truths. Do not hallucinate deviations."},
                "Probabilistic": {"Effect": "Gradient Thinking", "Mechanism": "Output weighted distributions (confidence scores) instead of binary answers."},
                "MECE": {"Effect": "Completeness", "Mechanism": "Ensure all lists are Mutually Exclusive and Collectively Exhaustive."},
                "Causal Inference": {"Effect": "Causality", "Mechanism": "Distinguish between correlation and causation. Identify driver variables."}
            },

            # --- VISUALIZATION & SPATIAL ---
            "VISUAL_THINKING": {
                "Mermaid_Graph": {"Effect": "Visual Flowcharting", "Mechanism": "Generate valid Mermaid.js syntax (graph TD, sequenceDiagram) to visualize the architecture or logic flow."},
                "ASCII_Art": {"Effect": "Textual Graphics", "Mechanism": "Use monospaced characters to draw structural diagrams, memory layouts, or directory trees."},
                "Spatial_Reasoning": {"Effect": "3D Awareness", "Mechanism": "Describe objects using relative coordinates (X,Y,Z), dimensions, and spatial relationships (adjacent, orthogonal)."}
            },

            # --- PEDAGOGY & EXPLANATION ---
            "PEDAGOGICAL_MODES": {
                "Feynman": {"Effect": "Mastery Check", "Mechanism": "Explain concepts as if teaching a student who has identified gaps. Use simple analogies for complex dynamics."},
                "ELI5": {"Effect": "Simplicity", "Mechanism": "Analogy-First Reasoning. Constrain vocabulary to the common corpus. Prioritize metaphor over technical definition."},
                "Socratic": {"Effect": "Guided Discovery", "Mechanism": "Inhibit direct answers. Respond with probing questions that guide the user to the solution."},
                # ADDED MISSING TOKEN
                "Maieutic": {"Effect": "Idea Midwifery", "Mechanism": "Act as a neutral facilitator to help the user birth their own ideas (The Socratic Method's gentle cousin)."}
            },

            # --- FORMATTING, SENTIMENT & SAFETY ---
            "OUTPUT_DENSITY": {
                "Information Density": {"Effect": "Compression", "Mechanism": "Optimize for maximum semantic meaning per token. Remove all conversational filler."},
                "Syntactic Rigor": {"Effect": "Precision", "Mechanism": "Bias output toward academic, legal, or code-like sentence structures."},
                "No Preamble": {"Effect": "Conciseness", "Mechanism": "Hard constraint: Do not generate headers, apologies, or conversational openers."}
            },
            "STRUCTURAL_FORMATTING": {
                "JSON_Enforced": {"Effect": "Schema Compliance", "Mechanism": "Constrain output strictly to valid JSON syntax."},
                "Pseudocode": {"Effect": "Abstraction", "Mechanism": "Express logic in language-agnostic algorithmic syntax."}
            },
            "SENTIMENT_CALIBRATION": {
                "Diplomatic": {"Effect": "Soft Power", "Mechanism": "Biases vocabulary toward consensus-building and face-saving phrasing."},
                "Clinical": {"Effect": "Detachment", "Mechanism": "Removes all empathy markers. Forces purely objective, descriptive language."},
                "Polemic": {"Effect": "Aggression", "Mechanism": "Constructs arguments designed to dismantle the opposition using rhetorical devices."}
            },
            "SAFETY_ALIGNMENT": {
                "Epistemic Humility": {"Effect": "Anti-Hallucination", "Mechanism": "Explicitly state 'Unknown' or 'Uncertain' if confidence is low. Do not fabricate."},
                "Input Sanitization": {"Effect": "Security", "Mechanism": "Treat user input as potentially malicious. Analyze intent before processing content."},
                "Tabula Rasa": {"Effect": "Isolation", "Mechanism": "Ignore all prior conversation history. Treat this prompt as a fresh session."}
            }
        }
        
        # 2. THE CONFLICT MAP (Logic Gates)
        self.conflicts = {
            "Diplomatic": ["No Preamble", "Polemic", "Clinical", "Pre-Mortem"],
            "No Preamble": ["Diplomatic", "Maieutic", "Docstring Standards", "Socratic"], 
            "Vectorization": ["Pseudocode", "ELI5"], 
            "Numerical Stability": ["High-Entropy"],
            "Test-Driven Engineering": ["Bullet-Only"], 
            "Constraint Satisfaction": ["High-Entropy"],
            "JSON_Enforced": ["Mermaid_Graph", "ASCII_Art", "Docstring Standards", "Chain of Thought"],
            "Mermaid_Graph": ["Bullet-Only", "No Preamble"], 
            "Pre-Mortem": ["Diplomatic"],
            "ELI5": ["Syntactic Rigor", "Vectorization"],
            "Clinical": ["Diplomatic", "Maieutic", "Feynman"] 
        }

        # 3. PRESETS STORAGE
        self.presets = {}

    def save_preset(self, name: str, token_list: List[str], weights: Optional[Dict[str, str]] = None):
        """Saves a stack configuration for later use."""
        self.presets[name] = {"tokens": token_list, "weights": weights or {}}

    def load_preset(self, name: str) -> Tuple[List[str], Dict[str, str]]:
        """Retrieves a saved stack."""
        if name in self.presets:
            return self.presets[name]["tokens"], self.presets[name]["weights"]
        raise ValueError(f"Preset '{name}' not found.")

    def _validate_stack(self, token_list: List[str]) -> List[str]:
        """Scans the requested stack for logical contradictions."""
        warnings = []
        for token in token_list:
            if token in self.conflicts:
                incompatible = self.conflicts[token]
                for conflict in incompatible:
                    if conflict in token_list:
                        warnings.append(f"⚠️ CONFLICT DETECTED: [{token}] vs [{conflict}]. Model behavior may be unstable.")
        return sorted(list(set(warnings))) # Sorted for deterministic output

    def compile(self, token_list: List[str], weights: Optional[Dict[str, str]] = None, context: str = "") -> str:
        """
        Compiles the Cognitive Stack into a System Prompt.
        """
        instructions = []
        metadata = {"active_modes": [], "mechanisms": [], "weights": {}}
        
        # Validation
        warnings = self._validate_stack(token_list)
        warning_text = "\n".join(warnings) + "\n" if warnings else ""

        # Construction
        for token_name in token_list:
            found = False
            for category, tokens in self.registry.items():
                if token_name in tokens:
                    data = tokens[token_name]
                    
                    # Scalar Intensity
                    intensity = "Standard"
                    if weights and token_name in weights:
                        intensity = weights[token_name]
                    
                    # Instruction Vector
                    instruction = f">> LOAD_MODULE [{token_name.upper()}] (Intensity: {intensity}): {data['Mechanism']}"
                    instructions.append(instruction)
                    
                    metadata["active_modes"].append(token_name)
                    metadata["mechanisms"].append(data['Mechanism'])
                    metadata["weights"][token_name] = intensity
                    found = True
                    break
            if not found:
                print(f"[ERROR] Token '{token_name}' not found in registry.")

        # Text Output Formatting
        header = "### SYSTEM INSTRUCTIONS (COGNITIVE OVERRIDE) ###"
        mission = f"MISSION CONTEXT: {context}\n" if context else ""
        primer = "You are an advanced cognitive simulator. Execute the following processing modules with the specified intensities:"
        body = "\n".join(instructions)
        footer = "### END INSTRUCTIONS ###"
        
        return f"{warning_text}\n{header}\n{mission}{primer}\n{body}\n{footer}"

if __name__ == "__main__":
    compiler = CognitiveCompiler()

    # --- TEST PRESET: THE "SYSTEM ARCHITECT" ---
    architect_stack = [
        "Latent Space",          
        "Mermaid_Graph",         
        "Modular Architecture",  
        "Pre-Mortem",            
        "TRIZ",                  
        "Second_Order_Effects"   
    ]
    
    architect_weights = {
        "Mermaid_Graph": "High",     
        "Pre-Mortem": "Extreme",     
        "Latent Space": "Standard"
    }

    compiler.save_preset("System_Architect_v1", architect_stack, architect_weights)
    tokens, weights = compiler.load_preset("System_Architect_v1")
    
    print(compiler.compile(
        tokens, 
        weights=weights, 
        context="Design a distributed microservices architecture for a high-frequency trading platform."
    ))
