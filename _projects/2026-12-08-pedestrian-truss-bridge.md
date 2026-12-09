---
layout: project
math: true
title: "Lightweight Pedestrian Truss Bridge"
description: "Design and structural verification of a 12-meter steel pedestrian bridge for ENGRD 2020."
technologies: [Statics, Mechanics of Materials, Truss Analysis, Truzme, Structural Design]
image: /assets/images/bridge-geometry.svg
imagealt: "Dimensioned side elevation of the proposed steel truss with nine circular tube members."
featured: false
---

<style>
.project .bridge-results { font-size: 0.9rem; }
.project .bridge-results th { white-space: nowrap; }
.project .bridge-results td { overflow-wrap: normal; }
.project .bridge-equations mjx-container { padding: 0.25rem 0; }
</style>

*Figure 1. Dimensioned elevation of the final longitudinal truss.*

## Design Overview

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
{: .bridge-results}

## Geometry and Design Approach

The truss consists of six joints and nine members. The lower chord has three 4 m panels, and the upper chord is 3 m above the deck. A pin at A restrains both translations, while a roller at B restrains vertical translation only. The two trusses are spaced 2 m apart and receive equal pedestrian loads. Deck framing and lateral bracing are conceptual and are not sized in this analysis.

The elevation above specifies outside diameter × wall thickness in millimeters. Both longitudinal trusses are spaced 2 m apart.

| Joint | x (m) | y (m) |
|---|---:|---:|
| A | 0 | 0 |
| D | 4 | 0 |
| C | 4 | 3 |
| F | 8 | 0 |
| E | 8 | 3 |
| B | 12 | 0 |
{: .bridge-results}

The determinacy count is:

$$
m+r=9+3=12=2j
$$

 The connected triangulated geometry is stable in the plane under the assumed supports. CF is necessary to prevent the central panel from becoming a mechanism, even though it carries no axial force in the selected symmetric gravity load case.

## Preliminary Loading and Free-Body Analysis

The total uniformly distributed pedestrian load is 30 kN. Each longitudinal truss carries 15 kN, giving a line load of 15/12 = 1.25 kN/m. Tributary lengths of 2 m at A and B and 4 m at D and F give the following downward joint loads:

| Joint | Pedestrian force (kN) |
|---|---:|
| A, B | 2.5 each |
| D, F | 5.0 each |
| C, E | 0 |
{: .bridge-results}

### Support Reactions

Taking moments about A and applying force equilibrium:

$$
\begin{aligned}
\sum M_A&=12B_y-5(4)-5(8)-2.5(12)=0\\
B_y&=7.5\,\mathrm{kN}\\
\sum F_y&=A_y+B_y-15=0
\end{aligned}
$$

$$
\boxed{A_y=B_y=7.5\,\mathrm{kN},\quad A_x=0}
$$

The inclined end members form 3–4–5 triangles:

$$
\sin\theta=\frac35,\qquad \cos\theta=\frac45
$$

### Method of Joints

At joint A, assuming tension positive:

$$
\begin{aligned}
\sum F_y&=7.5-2.5+0.6F_{AC}=0\\
F_{AC}&=\boxed{-8.333\,\mathrm{kN}}\\
\sum F_x&=F_{AD}+0.8F_{AC}=0\\
F_{AD}&=\boxed{6.667\,\mathrm{kN}}
\end{aligned}
$$

A negative result indicates compression; a positive result indicates tension.

At D, F_DF = F_AD and F_CD = 5 kN. At B, F_BE = −8.333 kN and F_BF = 6.667 kN. At E, F_CE = −6.667 kN and F_EF = 5 kN. At F, horizontal equilibrium gives F_CF = 0. The handwritten free-body diagrams and original calculations appear on pages 1–2 of the calculation record described below.

## Material and Cross-Section Selection

The selected material is steel, modeled using the following nominal properties (ASTM A500 Grade C assumed):

| Property | Value |
|---|---:|
| Young's modulus | 200,000 MPa |
| Yield strength | 345 MPa |
| Density | 7,850 kg/m³ |
| Gravitational acceleration | 9.81 m/s² |
{: .bridge-results}

I selected hollow circular sections because moving material away from the centroid increases the second moment of area relative to a solid section of the same area, while the circular geometry provides equal bending stiffness about centroidal axes. This is especially useful for the long compression members, which are controlled by buckling rather than yielding.

### Circular Tube Properties

For outside diameter D, inside diameter d and wall thickness 2 mm:

$$
\begin{aligned}
d&=D-2t\\
A&=\frac{\pi}{4}(D^2-d^2)\\
I&=\frac{\pi}{64}(D^4-d^4)
\end{aligned}
$$

### Minimum Required Section Properties

The preliminary minimum area is:

$$
A_{\min}=\frac{FS\,|F|}{\sigma_y}=\frac{2|F|}{345}
$$

 For AC and BE, A_min = 48.31 mm²; for CE and the lower chord, 38.65 mm²; for CD and EF, 28.99 mm². Euler buckling, using an effective length factor of 1 for ideal pinned ends, requires:

$$
I_{\min}=\frac{FS\,|F|(KL)^2}{\pi^2E}
$$

 The preliminary I_min is approximately 211,086 mm⁴ for AC/BE and 108,076 mm⁴ for CE.

For AC, selecting an outside diameter of 70 mm and an inside diameter of 66 mm gives:

$$
\begin{aligned}
A_{AC}&=\frac{\pi}{4}(70^2-66^2)=427.26\,\mathrm{mm^2}\\
I_{AC}&=\frac{\pi}{64}(70^4-66^4)\\
&=247167.94\,\mathrm{mm^4}
\end{aligned}
$$

The remaining dimensions follow the same equations.

| Member(s) | OD (mm) | ID (mm) | Length (m) | Area (mm²) | I (mm⁴) |
|---|---:|---:|---:|---:|---:|
| AC, BE | 70 | 66 | 5 | 427.26 | 247,167.94 |
| CE | 55 | 51 | 4 | 333.01 | 117,094.23 |
| AD, DF, BF | 25 | 21 | 4 | 144.51 | 9,628.20 |
| CD, EF | 20 | 16 | 3 | 113.10 | 4,636.99 |
| CF | 40 | 36 | 5 | 238.76 | 43,215.75 |
{: .bridge-results}

CF was assigned a nominal 40 mm tube to retain rigidity. Its zero-force result does not establish capacity under different load distributions. The tube dimensions are nominal design choices, not verified catalog sizes.

## Member Self-Weight and Final Forces

### Member Weight

The weight of each member is calculated using its actual section area:

$$
\begin{aligned}
W_i&=\rho A_iL_ig\\
W_{AC}&=7850(427.26\times10^{-6})(5)(9.81)\\
&=164.51\,\mathrm{N}
\end{aligned}
$$

 Half of each member's weight is assigned to each endpoint, preserving the ideal pin-jointed loading model. The total member weight per truss is 0.70934 kN.

| Joint | Self-weight (kN) | Total downward force (kN) |
|---|---:|---:|
| A | 0.10451 | 2.60451 |
| B | 0.10451 | 2.60451 |
| C | 0.19258 | 0.19258 |
| D | 0.05758 | 5.05758 |
| E | 0.14661 | 0.14661 |
| F | 0.10355 | 5.10355 |
{: .bridge-results}

### Updated Support Reactions

Taking moments about A with all nodal loads gives:

$$
\begin{aligned}
0={}&12B_y-4(0.19258+5.05758)\\
&-8(0.14661+5.10355)-12(2.60451)\\
B_y={}&7.85467\,\mathrm{kN}
\end{aligned}
$$

$$
\boxed{A_y=B_y=7.85467\,\mathrm{kN},\quad A_x=0}
$$

### Updated Member Forces

At joint A:

$$
\begin{aligned}
0&=7.85467-2.60451+0.6F_{AC}\\
F_{AC}&=-8.75026\,\mathrm{kN}\\
F_{AD}&=-0.8F_{AC}=7.00021\,\mathrm{kN}
\end{aligned}
$$

 The remaining forces are obtained through joint equilibrium. My notes on page 8 record the use of Truzme for the remaining member forces; the numerical table below was also checked using a matrix stiffness calculation.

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
{: .bridge-results}

## Final Strength Verification

### Yielding and Euler Buckling

Yielding is checked for every loaded member; Euler buckling is checked for compression members.

$$
FS_y=\frac{\sigma_y A}{|F|},\qquad FS_b=\frac{\pi^2EI}{|F|(KL)^2}
$$

For AC, using the actual force and section properties:

$$
\begin{aligned}
FS_{y,AC}&=\frac{345(427.26)}{8750.26}=16.846\\
FS_{b,AC}&=\frac{\pi^2(200000)(247167.94)}{8750.26(5000)^2}\\
&=\boxed{2.230}
\end{aligned}
$$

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
{: .bridge-results}

The minimum factor of safety is **2.064**, governed by Euler buckling of CE. The smallest yielding factor of safety is 7.122, occurring in the lower chord. CF is unloaded for this case, so a load-based factor of safety is not applicable. Its nominal allowable compression at FS = 2 is about 1.706 kN; it should be checked under asymmetric loading before any real implementation.

## Vertical Deflection

I used the unit-load method to calculate vertical displacement. A downward 1 N virtual load is applied at the joint of interest, with the actual loads removed. The virtual reactions for a load at D are A_y′ = 2/3 N and B_y′ = 1/3 N. The virtual member force coefficients follow from the same joint equilibrium equations used in the real load case.

$$
\delta_j=\sum_{i=1}^{9}\frac{N_i n_{ij}L_i}{A_iE}
$$

Here N is the real member force in N, n is the virtual member force per unit load, L is in mm, A is in mm², and E is in N/mm². Positive displacement is downward.

For AC under a virtual load at D, the virtual coefficient is −10/9. Its contribution is:

$$
\begin{aligned}
\delta_{D,AC}&=\frac{(-8750.26)(-10/9)(5000)}{427.26(200000)}\\
&=0.5689\,\mathrm{mm}
\end{aligned}
$$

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
{: .bridge-results}

Summing the contributions gives δ_D = 4.08948 mm. A and B have zero vertical displacement by definition of the supports. The other joints were evaluated using the corresponding unit loads. The results can also be checked by noting that the elongation of CD equals δ_D − δ_C and the elongation of EF equals δ_F − δ_E.

| Joint | Downward deflection (mm) |
|---|---:|
| A | 0.0000 |
| B | 0.0000 |
| C | 3.4187 |
| D | 4.0895 |
| E | 2.7237 |
| F | 3.4006 |
{: .bridge-results}

![Exaggerated deformed truss compared with original geometry]({{ '/assets/images/bridge-deflection.svg' | relative_url }})

*Figure 3. Vertical displacement from the matrix stiffness check, exaggerated 90 times; dashed lines show the original geometry. Horizontal displacement is omitted.*

The maximum vertical nodal deflection occurs at D:

$$
\boxed{\delta_{\max}=4.0895\,\mathrm{mm}<25\,\mathrm{mm}}
$$

This is approximately 16.4% of the allowable limit. The central diagonal makes the deflection response asymmetric even though the principal gravity load is symmetric.

## Total Structural Mass

The mass of each tube is determined from its material density, area and length:

$$
\begin{aligned}
m_i&=\rho A_i L_i\\
m_{AC}&=7850(427.26\times10^{-6})(5)\\
&=16.770\,\mathrm{kg}
\end{aligned}
$$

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
{: .bridge-results}

The total mass of the two longitudinal trusses is:

$$
\begin{aligned}
m_{\mathrm{truss}}&=\sum_{i=1}^{9}\rho A_i L_i=72.3075\,\mathrm{kg}\\
m_{\mathrm{total}}&=2m_{\mathrm{truss}}\\
&=\boxed{144.62\,\mathrm{kg}}
\end{aligned}
$$

 This excludes the decking, transverse members, lateral bracing and joint hardware.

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
{: .bridge-results}

The increase in load is modest, but the buckling margin of CE becomes noticeably smaller. I elected to retain the selected dimensions rather than reduce the tension members further. Although their yielding margins suggest additional weight savings are possible, the nominal dimensions leave room for future connection design. I have not established a minimum-mass solution or verified that the selected tubes are commercially available. A more complete optimization would compare available sections under additional loading and stability constraints.

### Alternative Sizing Trial

A smaller-tube alternative was evaluated for comparison, not adopted. The compression members and CF were unchanged; AD, DF and BF were reduced to Ø15 × 2 mm and CD and EF to Ø12 × 2 mm. Self-weight was recalculated in both cases.

| Metric | Selected design | Smaller-tube alternative |
|---|---:|---:|
| Combined longitudinal mass (kg) | 144.62 | 128.04 |
| Minimum yielding FOS | 7.122 | 4.049 |
| Minimum Euler buckling FOS | 2.064 | 2.076 |
| Maximum vertical nodal deflection (mm) | 4.089 | 6.426 |
| Mass savings | — | 11.46% |
{: .bridge-results}

The alternative passes the same idealized checks and is lighter, but its much smaller tension tubes have not been checked for connection practicality or availability. I retained my original dimensions rather than adopt this alternative. This is a feasible design, not a demonstrated minimum-weight solution.

## Engineering Reflection and Recommendations

The bridge was optimized to the best of our abilities by balancing structural weight, material efficiency, buckling resistance, and vertical deflection. The selected dimensions satisfy the required factors of safety while maintaining a lightweight structural configuration. Further optimization may be possible, but the final design provides a reasonable balance between structural efficiency and practical engineering considerations.

The main lesson from the design is that strength and stiffness are separate constraints. Sizing the compression members using yielding alone would produce sections that are inadequate against buckling. The hollow circular section allowed the second moment of area to be increased without a corresponding large increase in material. The final calculations also show why a zero-force member cannot automatically be removed: CF stabilizes the central panel and develops force in the virtual loading cases.

Including self-weight was important because it altered both the reactions and the member forces. Although the total self-weight is small compared with the pedestrian loading, the governing buckling factor of safety decreased from approximately 2.167 to 2.064. This illustrates why final verification must use the actual selected dimensions rather than preliminary minimum areas.

The current design meets the specified checks in the idealized planar model. Before construction, I would recommend evaluating asymmetric pedestrian loads, lateral and out-of-plane buckling, local tube buckling, connection strength, deck bending, fatigue, corrosion, wind loading and the mass of the remaining bridge components. The modest buckling margin at CE deserves particular attention. These considerations may change the required member dimensions and total mass.

## Calculation Record

The original ten-page handwritten calculation record covers joint equilibrium and preliminary sizing (pages 1–5), self-weight and revised forces (pages 6–8), and unit-load deflection (pages 9–10). The scan is retained separately. Recalculated values are used where rounding or notation differs.

[Matrix stiffness verification script (Python)]({{ '/assets/images/bridge-verification.py' | relative_url }})

## References

- ENGRD 2020, Fall 2026, Portfolio Problem (course assignment).
- Handwritten bridge calculations, December 8, 2026 (retained separately).
- Truzme, used for member-force analysis as recorded in the handwritten notes.