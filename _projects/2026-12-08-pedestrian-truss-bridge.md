---
layout: project
math: true
title: "Lightweight Pedestrian Truss Bridge"
description: "Design and structural verification of a 12-meter steel truss bridge using statics, buckling, and deflection analysis."
technologies: [Statics, Mechanics of Materials, Truss Analysis, Structural Design]
image: /assets/images/bridge-truzme-cover.svg
imagealt: "Truss analysis screenshot showing member forces and support reactions"
featured: false
---

<style>
.project > .project-hero { width:100%; max-width:100%; height:auto !important; max-height:260px !important; object-fit:contain !important; aspect-ratio:auto !important; display:block; }
.project .portfolio-figure { display:block; width:100%; height:auto; max-width:100%; margin:1rem auto; }
.project mjx-container[display="true"] { max-width:100%; overflow-x:auto; overflow-y:hidden; padding:0.35rem 0; }
.project .bridge-table-wrap { width:100%; max-width:100%; overflow-x:auto; margin:1rem 0; }
.project .bridge-table-wrap table { display:table; width:100%; margin:0; }
.project .bridge-table-wrap th, .project .bridge-table-wrap td { padding:0.5rem 0.6rem; text-align:center !important; vertical-align:middle; }
.project .bridge-table-wrap th:first-child, .project .bridge-table-wrap td:first-child { text-align:left !important; }
.project .bridge-table-wrap td:not(:first-child) { white-space:nowrap; }
</style>

## Executive Summary

This project develops a steel truss bridge intended to span a 12 m gorge in Ithaca. The bridge uses two identical longitudinal trusses, each carrying half of the specified 30 kN vertical load. Hollow circular steel members were selected according to axial force demand, buckling resistance, and vertical deflection performance. The initial analysis was completed under the applied load alone, and the final verification was then repeated with member self-weight included.

The final idealized design has a combined longitudinal truss mass of **144.62 kg**, a minimum calculated factor of safety of **2.064**, and a maximum vertical deflection of **4.089 mm**. These results satisfy the specified strength and deflection requirements within the assumptions of the planar truss model.

<div class="bridge-table-wrap" markdown="1">

| Design requirement | Selected design | Result |
|---|---:|---:|
| Span | 12 m | Meets requirement |
| Height | 3 m | Meets requirement |
| Width | 2 m | Meets requirement |
| Total vertical load | 30 kN | Analyzed |
| Minimum factor of safety | 2.064 | Pass |
| Maximum vertical deflection | 4.089 mm | Pass |
| Longitudinal truss mass | 144.62 kg | Final selection |

</div>

## Geometry and Design Approach

The truss consists of six joints and nine members. The lower level has three 4 m panels, and the upper level is 3 m above the deck. A pin at A restrains both vertical and horizontal translations, while a roller at B restrains vertical translation only. The two trusses are spaced 2 m apart and receive equal load transfer. Deck framing and lateral bracing are conceptual and are not worried about in this analysis.

<img src="{{ '/assets/images/bridge-geometry-hand.jpg' | relative_url }}" alt="Original handwritten truss member sizing diagram" class="portfolio-figure">

*Figure 1. Original handwritten member sizing diagram. Labels indicate outside diameters in millimeters; all tubes have a 2 mm wall thickness.*

The elevation shows one longitudinal truss with three 4 m panels, a 3 m height, and a 12 m span.

<div class="bridge-table-wrap" markdown="1">

| Joint | x (m) | y (m) |
|---|---:|---:|
| A | 0 | 0 |
| D | 4 | 0 |
| C | 4 | 3 |
| F | 8 | 0 |
| E | 8 | 3 |
| B | 12 | 0 |

</div>

The connected triangulated geometry is stable in the plane under the assumed supports. Member \\(CF\\) is retained to stabilize the central panel, even though it carries no axial force in the selected symmetric gravity load case.

## Preliminary Loading and Free-Body Analysis

The total uniformly distributed load is 30 kN. Each longitudinal truss carries 15 kN, giving a line load of \\(15/12 = 1.25\,\mathrm{kN/m}\\). Tributary lengths of 2 m at A and B and 4 m at D and F give the following downward joint loads:

<div class="bridge-table-wrap" markdown="1">

| Joint | Applied force (kN) |
|---|---:|
| A, B | 2.5 each |
| D, F | 5.0 each |
| C, E | 0 |

</div>

### Support Reactions

Taking moments about A and applying vertical force equilibrium:

$$
\begin{aligned}
&\sum M_A = 12B_y - 5(4) - 5(8) - 2.5(12) = 0 \\
&B_y = 7.5\,\mathrm{kN} \\
&\sum F_y = A_y + B_y - 15 = 0
\end{aligned}
$$

$$
\boxed{A_y = B_y = 7.5\,\mathrm{kN}, \qquad A_x = 0}
$$

The inclined end members form 3–4–5 triangles, so:

$$
\sin\theta = 0.6, \qquad \cos\theta = 0.8
$$

### Method of Joints

At joint A, assuming tension positive:

$$
\begin{aligned}
\sum F_y &= 7.5 - 2.5 + 0.6F_{AC} = 0 \\
F_{AC} &= -8.333\,\mathrm{kN} \quad (\text{compression}) \\
\sum F_x &= F_{AD} + 0.8F_{AC} = 0 \\
F_{AD} &= 6.667\,\mathrm{kN} \quad (\text{tension})
\end{aligned}
$$

At D, \\(F_{DF}=F_{AD}\\) and \\(F_{CD}=5\,\mathrm{kN}\\). At B, \\(F_{BE}=-8.333\,\mathrm{kN}\\) and \\(F_{BF}=6.667\,\mathrm{kN}\\). At E, \\(F_{CE}=-6.667\,\mathrm{kN}\\) and \\(F_{EF}=5\,\mathrm{kN}\\). At F, horizontal equilibrium gives \\(F_{CF}=0\\).

## Material and Cross-Section Selection

The selected material is steel, modeled using the following nominal properties, consistent with ASTM A500 Grade C assumptions:

<div class="bridge-table-wrap" markdown="1">

| Property | Value |
|---|---:|
| Young's modulus | 200,000 MPa |
| Yield strength | 345 MPa |
| Density | 7,850 kg/m³ |
| Gravitational acceleration | 9.81 m/s² |

</div>

Hollow circular sections were chosen because placing material away from the centroid increases the second moment of area relative to a solid section of the same area, while the circular geometry provides equal bending stiffness about centroidal axes. This is especially useful for the long compression members, which are controlled by buckling rather than yielding.

For outside diameter \\(D\\), inside diameter \\(d\\), and wall thickness \\(t=2\,\mathrm{mm}\\):

$$
\begin{aligned}
d &= D - 2t \\
A &= \frac{\pi}{4}\left(D^2-d^2\right) \\
I &= \frac{\pi}{64}\left(D^4-d^4\right)
\end{aligned}
$$

The preliminary minimum area is obtained from:

$$
A_{\min}=\frac{FS\,|F|}{\sigma_y}
$$

For \\(AC\\) and \\(BE\\), \\(A_{\min}=48.31\,\mathrm{mm^2}\\); for \\(CE\\) and the lower level, \\(38.65\,\mathrm{mm^2}\\); and for \\(CD\\) and \\(EF\\), \\(28.99\,\mathrm{mm^2}\\). Euler buckling gives the minimum second moment of area as:

$$
I_{\min}=\frac{FS\,|F|(KL)^2}{\pi^2E}
$$

Using \\(K=1\\) for ideal pinned ends, the preliminary values are approximately \\(211{,}086\,\mathrm{mm^4}\\) for \\(AC/BE\\) and \\(108{,}076\,\mathrm{mm^4}\\) for \\(CE\\).

For example, selecting \\(D=70\,\mathrm{mm}\\) and \\(d=66\,\mathrm{mm}\\) for member \\(AC\\) gives:

$$
\begin{aligned}
A_{AC} &= \frac{\pi}{4}(70^2-66^2)=427.26\,\mathrm{mm^2} \\
I_{AC} &= \frac{\pi}{64}(70^4-66^4)=247{,}167.94\,\mathrm{mm^4}
\end{aligned}
$$

The remaining dimensions follow from the same expressions.

<div class="bridge-table-wrap" markdown="1">

| Member(s) | OD (mm) | ID (mm) | Length (m) | Area (mm²) | I (mm⁴) |
|---|---:|---:|---:|---:|---:|
| AC, BE | 70 | 66 | 5 | 427.26 | 247,167.94 |
| CE | 55 | 51 | 4 | 333.01 | 117,094.23 |
| AD, DF, BF | 25 | 21 | 4 | 144.51 | 9,628.20 |
| CD, EF | 20 | 16 | 3 | 113.10 | 4,636.99 |
| CF | 40 | 36 | 5 | 238.76 | 43,215.75 |

</div>

Member \\(CF\\) was assigned a nominal 40 mm tube to retain rigidity. Although it is a zero-force member in the symmetric gravity case, it remains important for structural stability.

## Member Self-Weight and Final Forces

The weight of each member is calculated from:

$$
W = \rho A L g
$$

For member \\(AC\\):

$$
\begin{aligned}
W_{AC} &= 7850\left(427.26\times10^{-6}\right)(5)(9.81) \\
&= 164.51\,\mathrm{N}
\end{aligned}
$$

Half of each member's weight is assigned to each endpoint, preserving the ideal pin-jointed loading model. The total member weight per truss is \\(0.70934\,\mathrm{kN}\\).

<div class="bridge-table-wrap" markdown="1">

| Joint | Self-weight (kN) | Total downward force (kN) |
|---|---:|---:|
| A | 0.10451 | 2.60451 |
| B | 0.10451 | 2.60451 |
| C | 0.19258 | 0.19258 |
| D | 0.05758 | 5.05758 |
| E | 0.14661 | 0.14661 |
| F | 0.10355 | 5.10355 |

</div>

The updated reactions are found from:

$$
\begin{aligned}
0 ={}& 12B_y - 4(0.19258+5.05758) \\
& - 8(0.14661+5.10355) - 12(2.60451)
\end{aligned}
$$

$$
\boxed{B_y = 7.85467\,\mathrm{kN}, \qquad A_y = 7.85467\,\mathrm{kN}, \qquad A_x = 0}
$$

At joint A, the updated member forces are obtained from:

$$
\begin{aligned}
0 &= 7.85467 - 2.60451 + 0.6F_{AC} \\
F_{AC} &= -8.75026\,\mathrm{kN} \\
F_{AD} &= -0.8F_{AC} = 7.00021\,\mathrm{kN}
\end{aligned}
$$

The remaining member forces were obtained using joint equilibrium and Truzme, as recorded in the handwritten calculations. The results were also checked using the matrix stiffness method.

<img src="{{ '/assets/images/bridge-forces-hand.jpg' | relative_url }}" alt="Final member forces, joint loads, and support reactions" class="portfolio-figure">

*Figure 2. Original handwritten final member-force diagram, including self-weight. Values in the sketch are rounded; the table provides the more precise results.*

<div class="bridge-table-wrap" markdown="1">

| Member | Preliminary force (kN) | Final force (kN) | Type |
|---|---:|---:|---:|
| AC | -8.33333 | -8.75026 | Compression |
| BE | -8.33333 | -8.75026 | Compression |
| CE | -6.66667 | -7.00021 | Compression |
| AD | 6.66667 | 7.00021 | Tension |
| DF | 6.66667 | 7.00021 | Tension |
| BF | 6.66667 | 7.00021 | Tension |
| CD | 5.00000 | 5.05758 | Tension |
| EF | 5.00000 | 5.10355 | Tension |
| CF | 0.00000 | 0.00000 | Zero force |

</div>

## Final Strength Verification

Yielding is checked using:

$$
FS_y = \frac{\sigma_y A}{|F|}
$$

Compression members are also checked using Euler buckling:

$$
FS_b = \frac{\pi^2EI}{|F|(KL)^2}
$$

For member \\(AC\\):

$$
\begin{aligned}
FS_{y,AC} &= \frac{345(427.26)}{8750.26}=16.846 \\
FS_{b,AC} &= \frac{\pi^2(200000)(247167.94)}{8750.26(5000)^2}=2.230
\end{aligned}
$$

<div class="bridge-table-wrap" markdown="1">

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

</div>

The minimum factor of safety is **2.064**, governed by Euler buckling of \\(CE\\). The smallest yielding factor of safety is 7.122, occurring in the lower level. Since \\(CF\\) is unloaded for this case, a load-based factor of safety is not applicable.

## Vertical Deflection

The unit-load method was used to calculate vertical displacement. A downward \\(1\,\mathrm{N}\\) virtual load is applied at the joint of interest with the actual loads removed. For a virtual load at D, the corresponding reactions are:

$$
A_y' = \frac{2}{3}\,\mathrm{N}, \qquad B_y' = \frac{1}{3}\,\mathrm{N}
$$

The displacement expression is:

$$
\delta = \sum_{i=1}^{9}\frac{N_i n_i L_i}{A_i E}
$$

Here N<sub>i</sub> is the real member force in N, n<sub>i</sub> is the virtual member force per unit load, L<sub>i</sub> is in mm, A<sub>i</sub> is in mm², and \\(E\\) is in N/mm². Positive displacement is downward.

For member \\(AC\\) under a virtual load at D, \\(n_{AC}=-10/9\\). Its contribution is:

$$
\begin{aligned}
\delta_{AC} &= \frac{(-8750.26)(-10/9)(5000)}{427.26(200000)} \\
&= 0.5689\,\mathrm{mm}
\end{aligned}
$$

<div class="bridge-table-wrap" markdown="1">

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

</div>

Summing the contributions gives:

$$
\delta_D = 4.08948\,\mathrm{mm}
$$

A and B have zero vertical displacement by definition of the supports. The other joints are obtained from the corresponding unit-load cases.

<div class="bridge-table-wrap" markdown="1">

| Joint | Downward deflection (mm) |
|---|---:|
| A | 0.0000 |
| B | 0.0000 |
| C | 3.4187 |
| D | 4.0895 |
| E | 2.7237 |
| F | 3.4006 |

</div>

<img src="{{ '/assets/images/bridge-deflection.svg' | relative_url }}" alt="Exaggerated deformed truss compared with original geometry" class="portfolio-figure">

*Figure 3. Vertical displacement from the matrix stiffness check, exaggerated 90 times. Dashed lines show the original geometry; horizontal displacement is omitted.*

The maximum vertical deflection is **4.089 mm at D**, approximately 16.4% of the 25 mm allowable limit.

## Total Structural Mass

The mass of each tube is calculated from:

$$
 m = \rho A L
$$

For member \\(AC\\):

$$
\begin{aligned}
m_{AC} &= 7850\left(427.26\times10^{-6}\right)(5) \\
&= 16.770\,\mathrm{kg}
\end{aligned}
$$

<div class="bridge-table-wrap" markdown="1">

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

</div>

The total mass of one truss is:

$$
\sum \rho A_i L_i = 72.3075\,\mathrm{kg}
$$

The combined mass of the two longitudinal trusses is:

$$
2(72.3075)=\boxed{144.62\,\mathrm{kg}}
$$

This excludes the decking, transverse members, lateral bracing, and joint hardware.

## Design Development and Final Selection

The initial analysis was performed under the applied load alone to establish internal forces and preliminary section properties. After the circular tube dimensions were selected, self-weight was included in the final verification to confirm that the chosen members still satisfied the required checks.

<div class="bridge-table-wrap" markdown="1">

| Quantity | Applied load only | Applied load + self-weight |
|---|---:|---:|
| Total downward load per truss (kN) | 15.000 | 15.709 |
| Vertical reaction at each support (kN) | 7.500 | 7.855 |
| Largest compression force (kN) | 8.333 | 8.750 |
| Minimum yielding FOS | 7.479 | 7.122 |
| Minimum Euler buckling FOS | 2.167 | 2.064 |
| Maximum vertical deflection (mm) | 3.925 | 4.089 |
| Mass of two selected trusses (kg) | 144.62 | 144.62 |

</div>

The increase in load is manageable, but the buckling margin of \\(CE\\) becomes noticeably smaller. The final configuration balances structural mass, buckling resistance, deflection, and practical member sizing. The selected dimensions satisfy the required factors of safety while maintaining a lightweight truss layout intended for practical use.

## Engineering Reflection and Recommendations

The main lesson from this design is that strength and stiffness are separate constraints. Selecting the compression members from yielding alone would produce sections that are inadequate against buckling. The hollow circular section increases second moment of area efficiently, which is especially beneficial for the long compression members. The final calculations also show why a zero-force member cannot automatically be removed: member \\(CF\\) stabilizes the central panel and develops force in the virtual loading cases.

Including self-weight was important because it altered both the reactions and the member forces. Although the total self-weight is small compared with the applied loading, the governing buckling factor of safety decreased from approximately 2.167 to 2.064. This shows why final verification should always use the actual selected dimensions rather than preliminary minimum areas.

The current design meets the specified checks in the idealized planar model. Before construction, the design should also be checked for asymmetric live loading, lateral and out-of-plane buckling, local tube buckling, connection strength, deck bending, fatigue, corrosion, wind loading, and the mass of the remaining bridge components.

## Calculation Record

The ten-page handwritten record includes preliminary joint calculations and member sizing (pages 1–5), self-weight and revised forces (pages 6–8), and vertical deflection (pages 9–10). The original scans are retained separately; the typeset calculations above reproduce the principal results.

[Matrix stiffness verification script]({{ '/assets/images/bridge-verification.py' | relative_url }})

## References

- Handwritten bridge calculations, December 8, 2026.
- Truzme, used for member-force verification as recorded in the handwritten notes.
- ASTM A500 Grade C steel (nominal material-property assumption).