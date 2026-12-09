---
title: "Lightweight Pedestrian Truss Bridge"
description: "Design and structural verification of a 12-meter steel pedestrian bridge for ENGRD 2020."
technologies: [Statics, Mechanics of Materials, Truss Analysis, Truzme, Structural Design]
image: /assets/images/bridge-geometry.svg
imagealt: "Dimensioned side elevation of the proposed steel truss with nine circular tube members."
featured: false
---

## Executive Summary

For this project, I developed a steel truss bridge intended to span a 12-meter gorge in Ithaca. The bridge uses two identical longitudinal trusses, each carrying half of the specified 30 kN pedestrian load. My design uses hollow circular steel members sized according to their axial forces and resistance to buckling. I first analyzed the truss under pedestrian loading alone, selected member dimensions, and then repeated the analysis with member self-weight included.

The final idealized design has a combined longitudinal truss mass of **144.62 kg**, a minimum calculated factor of safety of **2.064**, and a maximum vertical nodal deflection of **4.089 mm**. These satisfy the specified strength and deflection requirements within the assumptions of the planar truss model. The design is a preliminary academic concept, not a construction-ready bridge.

| Design requirement | Selected design | Result |
|---|---:|---|
| Span | 12 m | Meets requirement |
| Height | 3 m | Meets requirement |
| Width | 2 m | Meets requirement |
| Pedestrian load | 30 kN total | Analyzed |
| Minimum factor of safety | 2.064 | Pass (idealized model) |
| Maximum vertical deflection | 4.089 mm | Pass (25 mm limit) |
| Longitudinal truss mass | 144.62 kg | Baseline retained |

## Geometry and Design Approach

The truss consists of six joints and nine members. The lower chord has three 4 m panels, and the upper chord is 3 m above the deck. A pin at A restrains both translations, while a roller at B restrains vertical translation only. The two trusses are spaced 2 m apart and receive equal pedestrian loads. Deck framing and lateral bracing are conceptual and are not sized in this analysis.

![Final dimensioned truss side elevation]({{ '/assets/images/bridge-geometry.svg' | relative_url }})

*Figure 1. Final side elevation of one longitudinal truss. Dimensions at members are outside diameter × wall thickness in millimeters. The two identical trusses are spaced 2 m apart.*

| Joint | x (m) | y (m) |
|---|---:|---:|
| A | 0 | 0 |
| D | 4 | 0 |
| C | 4 | 3 |
| F | 8 | 0 |
| E | 8 | 3 |
| B | 12 | 0 |

The determinacy count is m + r = 9 + 3 = 12 = 2j. The connected triangulated geometry is stable in the plane under the assumed supports. CF is necessary to prevent the central panel from becoming a mechanism, even though it carries no axial force in the selected symmetric gravity load case.

## Preliminary Loading and Free-Body Analysis

The total uniformly distributed pedestrian load is 30 kN. Each longitudinal truss carries 15 kN, giving a line load of 15/12 = 1.25 kN/m. Tributary lengths of 2 m at A and B and 4 m at D and F give the following downward joint loads:

| Joint | Pedestrian force (kN) |
|---|---:|
| A, B | 2.5 each |
| D, F | 5.0 each |
| C, E | 0 |

Taking moments about A gives 12B_y − 5(4) − 5(8) − 2.5(12) = 0. Thus B_y = 7.5 kN, A_y = 7.5 kN and A_x = 0. The inclined end members form 3–4–5 triangles, so sin θ = 0.6 and cos θ = 0.8.

At joint A, assuming tension positive:

- Vertical equilibrium: 7.5 − 2.5 + 0.6F_AC = 0, giving F_AC = −8.333 kN (compression).
- Horizontal equilibrium: F_AD + 0.8F_AC = 0, giving F_AD = 6.667 kN (tension).

At D, F_DF = F_AD and F_CD = 5 kN. At B, F_BE = −8.333 kN and F_BF = 6.667 kN. At E, F_CE = −6.667 kN and F_EF = 5 kN. At F, horizontal equilibrium gives F_CF = 0. The handwritten free-body diagrams and original calculations appear on pages 1–2 of the calculation record linked below.

## Material and Cross-Section Selection

The selected material is steel, modeled using the following nominal properties (ASTM A500 Grade C assumed):

| Property | Value |
|---|---:|
| Young's modulus | 200,000 MPa |
| Yield strength | 345 MPa |
| Density | 7,850 kg/m³ |
| Gravitational acceleration | 9.81 m/s² |

I selected hollow circular sections because moving material away from the centroid increases the second moment of area relative to a solid section of the same area, while the circular geometry provides equal bending stiffness about centroidal axes. This is especially useful for the long compression members, which are controlled by buckling rather than yielding.

For outside diameter D, inside diameter d and wall thickness t = 2 mm:

- d = D − 2t
- A = π(D² − d²)/4
- I = π(D⁴ − d⁴)/64

The preliminary minimum area is A_min = 2|F|/σ_y. For AC and BE, A_min = 48.31 mm²; for CE and the lower chord, 38.65 mm²; for CD and EF, 28.99 mm². Euler buckling requires I_min = 2|F|(KL)²/(π²E), using K = 1 for ideal pinned ends. The preliminary I_min is approximately 211,086 mm⁴ for AC/BE and 108,076 mm⁴ for CE.

For AC, selecting D = 70 mm and d = 66 mm gives A = 427.26 mm² and I = 247,167.94 mm⁴. The remaining dimensions follow the same equations.

| Member(s) | OD (mm) | ID (mm) | Length (m) | Area (mm²) | I (mm⁴) |
|---|---:|---:|---:|---:|---:|
| AC, BE | 70 | 66 | 5 | 427.26 | 247,167.94 |
| CE | 55 | 51 | 4 | 333.01 | 117,094.23 |
| AD, DF, BF | 25 | 21 | 4 | 144.51 | 9,628.20 |
| CD, EF | 20 | 16 | 3 | 113.10 | 4,636.99 |
| CF | 40 | 36 | 5 | 238.76 | 43,215.75 |

CF was assigned a nominal 40 mm tube to retain rigidity. Its zero-force result does not establish capacity under different load distributions. The tube dimensions are nominal design choices, not verified catalog sizes.

## Member Self-Weight and Final Forces

The weight of a member is W = ρALg. For AC, W = 7850(427.26 × 10⁻⁶)(5)(9.81) = 164.51 N. Half of each member's weight is assigned to each endpoint, preserving the ideal pin-jointed loading model. The total member weight per truss is 0.70934 kN.

| Joint | Self-weight (kN) | Total downward force (kN) |
|---|---:|---:|
| A | 0.10451 | 2.60451 |
| B | 0.10451 | 2.60451 |
| C | 0.19258 | 0.19258 |
| D | 0.05758 | 5.05758 |
| E | 0.14661 | 0.14661 |
| F | 0.10355 | 5.10355 |

Taking moments about A with all nodal loads gives:

12B_y − 4(0.19258 + 5.05758) − 8(0.14661 + 5.10355) − 12(2.60451) = 0.

Therefore B_y = 7.85467 kN, A_y = 15.70934 − B_y = 7.85467 kN and A_x = 0.

At joint A, the updated equation is 7.85467 − 2.60451 + 0.6F_AC = 0, giving F_AC = −8.75026 kN and F_AD = 7.00021 kN. The remaining forces are obtained through joint equilibrium. My notes on page 8 record the use of Truzme for the remaining member forces; the numerical table below was also checked by an AI-assisted matrix stiffness calculation.

![Final free-body and member force diagram]({{ '/assets/images/bridge-forces.svg' | relative_url }})

*Figure 2. Final joint loads, support reactions and axial member forces. C = compression; T = tension. All magnitudes in kN.*

| Member | Preliminary force (kN) | Final force (kN) | Type |
|---|---:|---:|---|
| AC | -8.33333 | -8.75026 | Compression |
| BE | -8.33333 | -8.75026 | Compression |
| CE | -6.66667 | -7.00021 | Compression |
| AD | 6.66667 | 7.00021 | Tension |
| DF | 6.66667 | 7.00021 | Tension |
| BF | 6.66667 | 7.00021 | Tension |
| CD | 5.00000 | 5.05758 | Tension |
| EF | 5.00000 | 5.10355 | Tension |
| CF | 0.00000 | 0.00000 | Zero force |

## Final Strength Verification

Yielding is checked using FS_y = σ_y A/|F|. Compression members are also checked using Euler buckling, FS_b = π²EI/(|F|(KL)²), with K = 1. For example, AC has FS_y = 345(427.26)/8750.26 = 16.846 and FS_b = π²(200000)(247167.94)/(8750.26 × 5000²) = 2.230.

| Member | Axial stress magnitude (MPa) | Yielding FOS | Euler buckling FOS | Governing FOS |
|---|---:|---:|---:|---:|
| AC | 20.480 | 16.846 | 2.230 | 2.230 |
| BE | 20.480 | 16.846 | 2.230 | 2.230 |
| CE | 21.021 | 16.412 | 2.064 | 2.064 |
| AD | 48.440 | 7.122 | — | 7.122 |
| DF | 48.440 | 7.122 | — | 7.122 |
| BF | 48.440 | 7.122 | — | 7.122 |
| CD | 44.719 | 7.715 | — | 7.715 |
| EF | 45.125 | 7.645 | — | 7.645 |
| CF | 0.000 | — | — | — |

The minimum factor of safety is **2.064**, governed by Euler buckling of CE. The smallest yielding factor of safety is 7.122, occurring in the lower chord. CF is unloaded for this case, so a load-based factor of safety is not applicable. Its nominal allowable compression at FS = 2 is about 1.706 kN; it should be checked under asymmetric loading before any real implementation.

## Vertical Deflection

I used the unit-load method to calculate vertical displacement. A downward 1 N virtual load is applied at the joint of interest, with the actual loads removed. The virtual reactions for a load at D are A_y′ = 2/3 N and B_y′ = 1/3 N. The virtual member force coefficients follow from the same joint equilibrium equations used in the real load case.

δ = Σ(Nᵢ nᵢ Lᵢ / AᵢE)

Here N is the real member force in N, n is the virtual member force per unit load, L is in mm, A is in mm², and E is in N/mm². Positive displacement is downward.

For AC under a virtual load at D, n_AC = −10/9. Its contribution is (−8750.26)(−10/9)(5000)/(427.26 × 200000) = 0.5689 mm.

| Member | n for C | n for D | n for E | n for F | Contribution at D (mm) |
|---|---:|---:|---:|---:|---:|
| AC | -1.1111 | -1.1111 | -0.5556 | -0.5556 | 0.5689 |
| BE | -0.5556 | -0.5556 | -1.1111 | -1.1111 | 0.2844 |
| CE | -0.4444 | -0.4444 | -0.8889 | -0.8889 | 0.1869 |
| AD | 0.8889 | 0.8889 | 0.4444 | 0.4444 | 0.8612 |
| DF | 0.8889 | 0.8889 | 0.4444 | 0.4444 | 0.8612 |
| BF | 0.4444 | 0.4444 | 0.8889 | 0.8889 | 0.4306 |
| CD | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.6708 |
| EF | 0.3333 | 0.3333 | -0.3333 | 0.6667 | 0.2256 |
| CF | -0.5556 | -0.5556 | 0.5556 | 0.5556 | 0.0000 |

Summing the contributions gives δ_D = 4.08948 mm. A and B have zero vertical displacement by definition of the supports. The other joints were evaluated using the corresponding unit loads. The results can also be checked by noting that the elongation of CD equals δ_D − δ_C and the elongation of EF equals δ_F − δ_E.

| Joint | Downward deflection (mm) |
|---|---:|
| A | 0.0000 |
| B | 0.0000 |
| C | 3.4187 |
| D | 4.0895 |
| E | 2.7237 |
| F | 3.4006 |

![Exaggerated deformed truss compared with original geometry]({{ '/assets/images/bridge-deflection.svg' | relative_url }})

*Figure 3. Vertical displacement from the matrix stiffness check, exaggerated 90 times; dashed lines show the original geometry. Horizontal displacement is omitted.*

The maximum vertical nodal deflection is **4.089 mm at D**, approximately 16.4% of the 25 mm allowable limit. The central diagonal makes the deflection response asymmetric even though the principal gravity load is symmetric.

## Total Structural Mass

The mass of each tube is m = ρAL. For AC, m = 7850(427.26 × 10⁻⁶)(5) = 16.770 kg.

| Member | Mass per member (kg) |
|---|---:|
| AC | 16.770 |
| BE | 16.770 |
| CE | 10.456 |
| AD | 4.538 |
| DF | 4.538 |
| BF | 4.538 |
| CD | 2.663 |
| EF | 2.663 |
| CF | 9.371 |

Total mass of one truss = ΣρAᵢLᵢ = 72.3075 kg.

Combined mass of the two longitudinal trusses = 2(72.3075) = **144.615 kg**, or **144.62 kg** rounded. This excludes the decking, transverse members, lateral bracing and joint hardware.

## Design Development and Comparison

I initially used the pedestrian load alone to establish the internal forces and minimum section properties. After choosing circular tube sizes, I included self-weight to determine whether the original dimensions still met the requirements. This is a refinement of the analysis, rather than a change in physical dimensions.

| Quantity | Pedestrian load only | Pedestrian load + self-weight |
|---|---:|---:|
| Total downward load per truss (kN) | 15.000 | 15.709 |
| Vertical reaction at each support (kN) | 7.500 | 7.855 |
| Largest compression force (kN) | 8.333 | 8.750 |
| Minimum yielding FOS | 7.479 | 7.122 |
| Minimum Euler buckling FOS | 2.167 | 2.064 |
| Maximum vertical nodal deflection (mm) | 3.925 | 4.089 |
| Mass of two selected trusses (kg) | 144.62 | 144.62 |

The increase in load is modest, but the buckling margin of CE becomes noticeably smaller. I elected to retain the selected dimensions rather than reduce the tension members further. Although their yielding margins suggest additional weight savings are possible, the nominal dimensions leave room for future connection design. I have not established a minimum-mass solution or verified that the selected tubes are commercially available. A more complete optimization would compare available sections under additional loading and stability constraints.

### Alternative sizing trial (AI-assisted computational comparison)

A smaller-tube alternative was evaluated for comparison, not adopted. The compression members and CF were unchanged; AD, DF and BF were reduced to Ø15 × 2 mm and CD and EF to Ø12 × 2 mm. Self-weight was recalculated in both cases.

| Metric | Selected design | Smaller-tube alternative |
|---|---:|---:|
| Combined longitudinal mass (kg) | 144.62 | 128.04 |
| Minimum yielding FOS | 7.122 | 4.049 |
| Minimum Euler buckling FOS | 2.064 | 2.076 |
| Maximum vertical nodal deflection (mm) | 4.089 | 6.426 |
| Mass savings | — | 11.46% |

The alternative passes the same idealized checks and is lighter, but its much smaller tension tubes have not been checked for connection practicality or availability. I retained my original dimensions rather than adopt this alternative. This is a feasible design, not a demonstrated minimum-weight solution. The alternative calculation was added by AI during portfolio preparation and requires student review.

## Engineering Reflection and Recommendations

The main lesson from the design is that strength and stiffness are separate constraints. Sizing the compression members using yielding alone would produce sections that are inadequate against buckling. The hollow circular section allowed the second moment of area to be increased without a corresponding large increase in material. The final calculations also show why a zero-force member cannot automatically be removed: CF stabilizes the central panel and develops force in the virtual loading cases.

Including self-weight was important because it altered both the reactions and the member forces. Although the total self-weight is small compared with the pedestrian loading, the governing buckling factor of safety decreased from approximately 2.167 to 2.064. This illustrates why final verification must use the actual selected dimensions rather than preliminary minimum areas.

The current design meets the specified checks in the idealized planar model. Before construction, I would recommend evaluating asymmetric pedestrian loads, lateral and out-of-plane buckling, local tube buckling, connection strength, deck bending, fatigue, corrosion, wind loading and the mass of the remaining bridge components. The modest buckling margin at CE deserves particular attention. These considerations may change the required member dimensions and total mass.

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

## References

- ENGRD 2020, Fall 2026, Portfolio Problem (course assignment).
- Handwritten bridge calculations, December 8, 2026 (linked above).
- Truzme, used for member-force analysis as recorded in the handwritten notes.