## Calculation Record and AI Disclosure

The original 10-page handwritten calculation scan is retained separately; it is not yet attached to this online page. The equations, diagrams and results below and above reproduce its main analytical steps.

The original handwritten record covers joint equilibrium and preliminary sizing (pages 1–5), self-weight and revised forces (pages 6–8), and unit-load deflection (pages 9–10). The portfolio uses recalculated values where rounding or notation in the notes differs: the mass is summed as ΣρAᵢLᵢ, the total mass rounds to 144.62 kg, and the final moment equation retains all nodal load terms.

AI was used during the design discussion for explanations of support reactions, member-force calculations, factors of safety, self-weight, virtual work and design optimization. AI also assisted with numerical checking, diagram generation and drafting this portfolio page and its reflections. Example prompts included:

| Prompt | Output and subsequent use |
|---|---|
| “explain how to find support reactions” | Equilibrium equations and reaction calculations with self-weight. |
| “show me how to find force on member AC” | Method-of-joints derivation using the revised reaction. |
| “give me the calcs for the new FoS with weight accounted for, only for new only that are necessary” | Grouped yielding and Euler buckling checks. |
| “show me how to do deflection now” | Unit-load procedure and displacement calculations. |
| “I'm going to keep it as I am” | Retained the selected dimensions rather than adopting the suggested smaller tension tubes. |
| “design me a .mb file that will suffice for this project. Use my work here that I uploaded, and write reflections as needed and improvise as needed” | Drafted this Markdown portfolio using the handwritten notes, and checked results with a matrix stiffness model. |

The AI-assisted matrix calculation reproduced the unit-load displacements and member forces using the given geometry, nominal areas and nodal loads. This is a computational cross-check, not a claim of independent student verification. Before submission, I need to personally verify the calculations, review the drafted reflections for accuracy, and retain the full relevant AI prompts and outputs as required by the assignment. The full conversation should be exported or otherwise preserved as supporting documentation; the examples above are not a complete transcript.

[Matrix stiffness verification script (Python)]({{ '/assets/images/bridge-verification.py' | relative_url }})

