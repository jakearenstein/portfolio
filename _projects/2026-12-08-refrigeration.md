---
layout: project
math: true
title: "Air Conditioning System Redesign"
description: "A comparative thermodynamic analysis of R-134a and R-1234yf in an automotive vapor-compression refrigeration system."
technologies: [Thermodynamics, Engineering Design, Excel]
image: /assets/images/refrigeration-ts.png
imagealt: "Temperature-entropy diagram of the R-1234yf refrigeration cycle showing the saturation dome and five thermodynamic states"
featured: true
---

<style>
  .project .cycle-configuration th,
  .project .state-table th,
  .project .cycle-configuration td:nth-child(-n+2),
  .project .state-table td:not(:nth-child(2)) {
    white-space: nowrap;
    overflow-wrap: normal;
  }
  .project .state-table {
    font-size: 0.8rem;
  }
  .project .state-table th,
  .project .state-table td {
    padding-right: 0.45rem;
    overflow-wrap: normal;
  }
</style>

*Figure 1. R-1234yf temperature-entropy diagram. The saturation boundary is plotted from the supplied property data; process paths are schematic.*

## Project Overview

For MAE 2210 (Thermodynamics) at Cornell University, I analyzed the change of an automotive air conditioning system from R-134a to R-1234yf. The goal was to keep the same cooling capacity while determining how this new refrigerant affects operating pressures, mass flow rate, compressor power, coefficient of performance (COP), and the sizing of system components.

## Design Requirements and Assumptions

| Parameter | Specified value |
|---|---:|
| Evaporator cooling capacity | 6.50 kW |
| Evaporator saturation temperature | 5°C |
| Condenser saturation temperature | 50°C |
| Compressor isentropic efficiency | 75% |
| Compressor inlet superheat | 0 K |
| Condenser outlet subcooling | 0 K |

Both systems are assumed to operate at steady state, with negligible pressure losses in the heat exchangers and connecting lines, negligible changes in kinetic and potential energy, and adiabatic compression. Saturated vapor enters the compressor, saturated liquid leaves the condenser, and the expansion valve is isenthalpic.

## System Configuration

The vapor-compression refrigeration cycle consists of four processes:

| Process | Component | Thermodynamic relationship |
|---|---|---|
| 1 → 2 | Compressor | Pressure and enthalpy increase; ideal compression has constant entropy |
| 2 → 3 | Condenser | Heat rejection at constant pressure |
| 3 → 4 | Expansion valve | Constant enthalpy; pressure decreases |
| 4 → 1 | Evaporator | Heat absorption at constant pressure and temperature |
{: .cycle-configuration}

## Part A: Operating Pressures

Using the R-1234yf saturated-temperature table:

At 5°C:

$$
P_1=P_4=P_{\mathrm{sat}}=3.73075\,\mathrm{bar}=373.075\,\mathrm{kPa}
$$

At 50°C:

$$
P_2=P_3=P_{\mathrm{sat}}=13.023\,\mathrm{bar}=1302.3\,\mathrm{kPa}
$$

The pressure ratio is:

$$
r_p=\frac{P_2}{P_1}=\frac{13.023}{3.73075}=\boxed{3.4907}
$$

The original R-134a pressure ratio was 3.64, so the conversion results in a slightly lower pressure ratio. All pressures used in the ratios are absolute.

## Part B: Thermodynamic States

### Saturated property-table values

The following values were taken directly from the Temperature Table worksheet of the supplied R-1234yf property spreadsheet.

| Property | Units | At 5°C | At 50°C |
|---|---|---:|---:|
| Saturation pressure | bar | 3.73075 | 13.023 |
| Saturated liquid enthalpy, h_f | kJ/kg | 206.51 | 269.85 |
| Saturated vapor enthalpy, h_g | kJ/kg | 366.52 | 391.98 |
| Saturated liquid entropy, s_f | kJ/(kg·K) | 1.0234 | 1.2312 |
| Saturated vapor entropy, s_g | kJ/(kg·K) | 1.5987 | 1.6092 |
| Saturated liquid specific volume, v_f | m³/kg | 8.62 × 10⁻⁴ | 1.01 × 10⁻³ |
| Saturated vapor specific volume, v_g | m³/kg | 0.048235 | 0.01318 |

<!-- Original v_f table entries retained for calculations: 5°C = 0.00086178 m³/kg (source: 0.0008617783564291517); 50°C = 0.00100969 m³/kg (source: 0.001009693053311793). -->

Both required saturation temperatures are listed explicitly, so interpolation between saturation-temperature table entries is not necessary.

### State 1: Compressor Inlet

The refrigerant enters the compressor as saturated vapor at 5°C.

$$
\begin{aligned}
h_1&=h_g=366.52\,\mathrm{kJ/kg}\\
s_1&=s_g=1.5987\,\mathrm{kJ/(kg\cdot K)}\\
v_1&=v_g=0.048235\,\mathrm{m^3/kg}
\end{aligned}
$$

### State 3: Condenser Outlet

The refrigerant leaves the condenser as saturated liquid at 50°C.

$$
h_3=h_f=\boxed{269.85\,\mathrm{kJ/kg}}
$$

### State 4: Expansion Valve Outlet

The expansion valve is isenthalpic, so:

$$
h_4=h_3=\boxed{269.85\,\mathrm{kJ/kg}}
$$

At the evaporator pressure, h₄ lies between the saturated liquid and saturated vapor enthalpies. The refrigerant is therefore a saturated mixture with quality:

$$
x_4=\frac{h_4-h_f}{h_g-h_f}=\frac{269.85-206.51}{366.52-206.51}=\boxed{0.39585}
$$

Approximately 39.59% of the refrigerant mass is vapor at state 4.

### State 2s: Ideal Compressor Outlet

For isentropic compression at the condenser pressure:

$$
s_{2s}=s_1=1.5987\,\mathrm{kJ/(kg\cdot K)}
$$

At 50°C, the saturation table gives s_f = 1.2312 and s_g = 1.6092 kJ/(kg·K). Since s₂ₛ lies between these values, the ideal compressor outlet is inside the saturation dome.

Using the saturated-mixture relationship:

$$
x_{2s}=\frac{s_{2s}-s_f}{s_g-s_f}=\frac{1.5987-1.2312}{1.6092-1.2312}=\boxed{0.97222}
$$

The ideal discharge enthalpy is:

$$
\begin{aligned}
h_{2s}&=h_f+x_{2s}(h_g-h_f)\\
&=269.85+(0.972222\ldots)(391.98-269.85)\\
&=\boxed{388.5875\,\mathrm{kJ/kg}}
\end{aligned}
$$

No superheated-table interpolation is necessary to determine h₂ₛ because this state is a saturated mixture.

### State 2: Actual Compressor Outlet

The compressor isentropic efficiency is:

$$
\eta_c=\frac{h_{2s}-h_1}{h_2-h_1}=0.75
$$

Solving for the actual discharge enthalpy:

$$
\begin{aligned}
h_2&=h_1+\frac{h_{2s}-h_1}{\eta_c}\\
&=366.52+\frac{388.5875-366.52}{0.75}\\
&=\boxed{395.9433\,\mathrm{kJ/kg}}
\end{aligned}
$$

This exceeds the saturated vapor enthalpy of 391.98 kJ/kg at the condenser pressure. Therefore, the actual outlet is superheated vapor.

For the T–s diagram, the discharge temperature and entropy can additionally be estimated by interpolation. At 55°C, the superheated table gives h = 398.30 kJ/kg and s = 1.6290 kJ/(kg·K) at 13 bar, and h = 395.80 kJ/kg and s = 1.6170 kJ/(kg·K) at 14 bar.

Interpolating to 13.023 bar:

$$
\begin{aligned}
h(55^\circ\mathrm C)&=398.30+\frac{13.023-13}{14-13}(395.80-398.30)\\
&=398.2425\,\mathrm{kJ/kg}\\
s(55^\circ\mathrm C)&=1.6290+\frac{13.023-13}{14-13}(1.6170-1.6290)\\
&=1.628724\,\mathrm{kJ/(kg\cdot K)}
\end{aligned}
$$

Using the saturated vapor values at 50°C and these interpolated values at 55°C:

$$
\begin{aligned}
f&=\frac{395.9433-391.98}{398.2425-391.98}=0.63287\\
T_2&\approx50+0.63287(55-50)=\boxed{53.16^\circ\mathrm C}\\
s_2&\approx1.6092+0.63287(1.628724-1.6092)\\
&=\boxed{1.62156\,\mathrm{kJ/(kg\cdot K)}}
\end{aligned}
$$

These estimates are not used to calculate cycle performance.

### Thermodynamic State Table — R-1234yf

| State | Phase | Pressure (bar) | Temperature (°C) | h (kJ/kg) | s (kJ/(kg·K)) | v (m³/kg) | Quality |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Saturated vapor | 3.73075 | 5 | 366.52 | 1.5987 | 0.048235 | 1 |
| 2s | Saturated mixture | 13.023 | 50 | 388.59 | 1.5987 | — | 0.97222 |
| 2 | Superheated vapor | 13.023 | ≈53.16 | 395.94 | ≈1.62156 | — | N/A |
| 3 | Saturated liquid | 13.023 | 50 | 269.85 | 1.2312 | — | 0 |
| 4 | Saturated mixture | 3.73075 | 5 | 269.85 | 1.25113 | — | 0.39585 |
{: .state-table}

State 4 entropy, used for the diagram:

$$
s_4=1.0234+0.39585(1.5987-1.0234)=1.25113\,\mathrm{kJ/(kg\cdot K)}
$$

## Part C: System Performance

### 1. Refrigeration Effect

$$
q_e=h_1-h_4=366.52-269.85=\boxed{96.67\,\mathrm{kJ/kg}}
$$

### 2. Refrigerant Mass Flow Rate

Using the evaporator energy balance:

$$
\dot m=\frac{\dot Q_e}{q_e}=\frac{6.50\,\mathrm{kJ/s}}{96.67\,\mathrm{kJ/kg}}=\boxed{0.067239\,\mathrm{kg/s}}
$$

### 3. Compressor Power

$$
\begin{aligned}
\dot W_c&=\dot m(h_2-h_1)\\
&=(0.067239\,\mathrm{kg/s})[(395.9433-366.52)\,\mathrm{kJ/kg}]\\
&=\boxed{1.978397\,\mathrm{kW}}
\end{aligned}
$$

### 4. Cooling Coefficient of Performance

$$
\mathrm{COP}_R=\frac{\dot Q_e}{\dot W_c}=\frac{6.50\,\mathrm{kW}}{1.978397\,\mathrm{kW}}=\boxed{3.28549}
$$

### 5. Condenser Heat Rejection

$$
\dot Q_c=\dot Q_e+\dot W_c=6.50+1.978397=\boxed{8.478397\,\mathrm{kW}}
$$

The condenser energy balance provides a check:

$$
\dot m(h_2-h_3)=0.067239(395.9433-269.85)\approx8.4784\,\mathrm{kW}
$$

### 6. Compressor Inlet Volumetric Flow Rate

$$
\begin{aligned}
\dot V_1&=\dot m v_1\\
&=(0.067239\,\mathrm{kg/s})(0.048235\,\mathrm{m^3/kg})\\
&=0.00324328\,\mathrm{m^3/s}
\end{aligned}
$$

Converting to cubic meters per hour:

$$
\dot V_1=(0.00324328\,\mathrm{m^3/s})(3600\,\mathrm{s/h})=\boxed{11.6758\,\mathrm{m^3/h}}
$$

## Part D: Refrigerant Conversion Evaluation

All percentage changes are relative to the supplied R-134a baseline:

$$
\%\Delta=\frac{X_{\mathrm{R-1234yf}}-X_{\mathrm{R-134a}}}{X_{\mathrm{R-134a}}}\times100\%
$$

### Performance Comparison

| Quantity | R-134a | R-1234yf | Change |
|---|---:|---:|---:|
| Evaporator Pressure (bar) | 3.626 | 3.73075 | +2.89% |
| Condenser Pressure (bar) | 13.189 | 13.023 | −1.26% |
| Compressor Pressure Ratio | 3.64 | 3.4907 | −4.10% |
| Refrigeration Effect (kJ/kg) | 129.20 | 96.67 | −25.18% |
| Mass Flow Rate (kg/s) | 0.05031 | 0.067239 | +33.65% |
| Compressor Discharge Enthalpy (kJ/kg) | 286.22 | 395.94 | — |
| Compressor Power (kW) | 1.79 | 1.978397 | +10.52% |
| Cooling COP | 3.63 | 3.28549 | −9.49% |
| Condenser Heat Rejection (kW) | 8.29 | 8.478397 | +2.27% |
| Compressor Inlet Volume Flow (m³/h) | 10.19 | 11.6758 | +14.58% |
| Relative Compressor Displacement | 1.000 | 1.1458 | +14.58% |
| Cooling Capacity (kW) | 6.50 | 6.50 | 0% |
| Evaporator Temperature (°C) | 5 | 5 | Unchanged |
| Condenser Temperature (°C) | 50 | 50 | Unchanged |

### Calculations

**1. Mass flow rate**

$$
\frac{0.067239-0.05031}{0.05031}\times100\%=\boxed{33.65\%\ \text{increase}}
$$

**2. Compressor inlet volumetric flow**

$$
\frac{11.6758-10.19}{10.19}\times100\%=\boxed{14.58\%\ \text{increase}}
$$

**3. Compressor displacement**

With volumetric efficiency and rotational speed held constant:

$$
\dot V_1=\eta_v V_d N
$$

$$
\frac{V_{d,\mathrm{yf}}}{V_{d,\mathrm{134a}}}=\frac{11.6758}{10.19}=1.1458
$$

The required displacement increases by **14.58%**.

**4. Compressor power**

$$
\frac{1.978397-1.79}{1.79}\times100\%=\boxed{10.52\%\ \text{increase}}
$$

**5. Cooling COP**

$$
\frac{3.28549-3.63}{3.63}\times100\%=\boxed{-9.49\%}
$$

**6. Condenser heat rejection**

$$
\frac{8.478397-8.29}{8.29}\times100\%=\boxed{2.27\%\ \text{increase}}
$$

**7. Operating pressures**

Evaporator pressure:

$$
\frac{3.73075-3.626}{3.626}\times100\%=\boxed{+2.89\%}
$$

Absolute change: +0.10475 bar.

Condenser pressure:

$$
\frac{13.023-13.189}{13.189}\times100\%=\boxed{-1.26\%}
$$

Absolute change: −0.166 bar.

Pressure ratio:

$$
\frac{3.4907-3.64}{3.64}\times100\%=\boxed{-4.10\%}
$$

### Why might changing the refrigerant require changes to the compressor and expansion valve even when the cooling capacity and evaporator temperature are unchanged?

R-1234yf has a lower refrigeration effect per unit mass, requiring a higher mass flow rate to maintain the same cooling capacity. This requires a 14.58% increase in compressor displacement, assuming constant compressor speed and volumetric efficiency. The expansion valve may also need to be resized or recalibrated to accommodate the increased mass flow rate and different operating pressures.

## Conclusion

The conversion from R-134a to R-1234yf maintains the required 6.50 kW cooling capacity, but the new system requires approximately 33.65% more refrigerant mass flow and 10.52% more compressor power. The cooling COP decreases by 9.49%, and the condenser must reject approximately 2.27% more heat.

These results demonstrate why a refrigerant conversion may require changes to system components even when the cooling capacity and operating temperatures are unchanged. This simplified analysis isolates the effects of refrigerant selection; actual component selection would also require consideration of compressor performance maps, pressure losses, heat exchanger capacity, and expansion valve characteristics.

## References

- Supplied R-1234yf property spreadsheet, Temperature Table worksheet (saturation properties, based on ASHRAE data).
- Supplied R-1234yf textbook-format superheated vapor property tables, pressure blocks at 13 and 14 bar.
