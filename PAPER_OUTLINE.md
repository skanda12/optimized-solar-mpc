# IEEE Research Paper Plan: Resilient Solar-Battery Management using MPC

## Goal
Draft a comprehensive research paper suitable for IEEE conferences/journals. The paper will present the developed Model Predictive Control (MPC) system, highlighting its advantages over traditional rule-based controllers, specifically for regions with unreliable grid connections (e.g., India).

## Paper Title Ideas
1.  **"Resilient Energy Management for Solar-Storage Systems in Weak Grids using Model Predictive Control"**
2.  **"Optimizing Battery Health and Outage Resilience in Residential Microgrids: An MPC Approach"**
3.  **"Techno-Economic Analysis of MPC vs. Rule-Based Control for Solar-Battery Systems under Frequent Power Outages"**

## Structure (IEEE Format)

### 1. Abstract
- **Context**: Rising residential solar adoption in developing nations with unstable grids.
- **Problem**: Standard controllers maximize self-consumption but fail to manage outages or degradation effectively.
- **Solution**: A linear MPC framework incorporating grid availability forecasts and battery health constraints.
- **Results**: Demonstration of X% cost savings, Y% battery life extension, and improved outage survival compared to rule-based methods.

### 2. Introduction
- Global shift to distributed energy resources (DERs).
- Challenges in developing countries: Load shedding, voltage instability.
- The dual role of batteries: Economic optimization (arbitrage/self-use) vs. Reliability (backup).
- Contribution of this paper: A unified control framework balancing these conflicting objectives.

### 3. System Modeling
- **Photovoltaic (PV) System**: Generation model.
- **Battery Energy Storage System (BESS)**:
    - State of Charge (SoC) dynamics.
    - Simplified degradation model (cycle aging + calendar aging proxies).
- **Grid Model**:
    - Availability variable $A(t) \in \{0, 1\}$ (0 = outage).
    - Tariffs ($/kWh).

### 4. Proposed Methodology (MPC Formulation)
- **Objective Function**:
    $$J = \sum_{t=k}^{k+N} [ C_{grid}(t) \cdot P_{grid}(t) + \alpha \cdot D_{batt}(t) + \beta \cdot P_{penalty}(t) ]$$
- **Constraints**:
    - Power balance: $P_{pv} + P_{grid} + P_{batt} = P_{load}$
    - Grid availability constraint: $P_{grid}(t) \cdot (1 - A(t)) = 0$
    - SoC limits: $SoC_{min} \le SoC(t) \le SoC_{max}$
    - Battery Health (Soft constraints for 20-80% usage).

### 5. Simulation Setup
- **Data**: Real/Synthetic load and solar profiles (based on Indian context).
- **Outage Scenarios**: Random vs. Scheduled outages.
- **Baseline**: Standard Rule-Based Controller (Greedy approach).
- **Parameters**: 10kWh battery, 5kWp solar, specific degradation costs.

### 6. Results and Discussion
- **Economic Analysis**: Monthly/Annual savings.
- **Resilience Analysis**: Comparison of "Unmet Load" during outages.
- **Battery Health**: Cycle count reduction and "Total Cost of Ownership" (TCO) discussion.
- **Visuals**: SoC curves during outages (MPC pre-charging vs Rule-based failing).

### 7. Conclusion
- Summary of findings.
- Future work (Stochastic MPC for uncertain outages, hardware implementation).

## Key Technical Details to Include from Code
- The specific linear formulation used in `src/mpc.py` (CVXPY).
- The definition of `battery_health_mode` (soft constraints).
- The outage logic in `unmet_load` slack variables.

## User Action Required
- Review the title options.
- Confirm the specific "Results" data points (we can run a fresh simulation to get concrete numbers for the paper).
