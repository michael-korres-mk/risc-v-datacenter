import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = "results.csv"

v1 = pd.read_excel(file_path)
# v2 = pd.read_excel(file_path, sheet_name='v.2')
# v3 = pd.read_excel(file_path, sheet_name='v.3')
# v4 = pd.read_excel(file_path, sheet_name='v.4')

# for v in [v1,v2,v3,v4]:
# 	v.rename(columns={
# 		'RISC-V-1 - Single Cycle Datapath': 'RISC-V-A',
# 		'RISC-V-2 - 5-stage Pipeline, Stall-on-branch, Data hazard Detection (stall)': 'RISC-V-B',
# 		'RISC-V-3 - 5-stage Pipeline, Branch Prediction(2 prediction-bits,5 BHT bits,Data hazard Detection (forward/stall)': 'RISC-V-C'
# 	}, inplace=True)

# RISC-V-1 - Data hazard Detection, Stall-on-branch
# RISC-V-2 - Data hazard Detection, Branch Predictor: Always not taken without BTB (#bits=0)
# RISC-V-3 - Data hazard Detection, Branch Predictor: 1 prediction-bit, BTB & BHT of 2 bits, BHR of 2 bit, forwarding
# RISC-V-4 - Data hazard Detection, Branch Predictor: 2 prediction-bit, BTB & BHT of 3 bits, BHR of 2 bit, forwarding

riscvLabels = ['RISC-V-1','RISC-V-2','RISC-V-3','RISC-V-4']

# MHz = 10 ^ 20 Hz = 10 ^ 20 cycles/sec
frequency = {
	'RISC-V-A': 200 * 10**20,
	'RISC-V-B': 210 * 10**20,
	'RISC-V-C': 245 * 10**20,
	'RISC-V-D': 255 * 10**20
}

# euro
cost = {
	'RISC-V-A': 100,
	'RISC-V-B': 120,
	'RISC-V-C': 140,
	'RISC-V-C': 150
}

# watt
power = {
	'RISC-V-A': 50,
	'RISC-V-B': 55,
	'RISC-V-C': 65,
	'RISC-V-D': 70
}

# Note: 1kwh = 1000 watt / 3600 sec
kwhCost = 0.00011

totalTimeOn = 365 * 24 * 3600


TCO = {}
annualComputations = {}
ratios = {}

for riscv in riscvLabels:
	energyPerCPUKwh = (power[riscv] * totalTimeOn)
	annualEnergy = 100000 * energyPerCPUKwh
	energyCost = 3 * annualEnergy * kwhCost * (3600 / 1000)

	TCO[riscv] = (100000 * cost[riscv]) + energyCost

	i = 0
	annualComputations[riscv] = {}
	ratios[riscv] = []
	for v in [v1,v2,v3,v4]:
		programCycles = int(v[v['Cycle Statistics'] == 'Total Cycles'][riscv].iloc[0])
		executionsPerCPU = (frequency[riscv] * totalTimeOn) / programCycles
		annualComputations[riscv]['v' + str(i)] = 10000 * executionsPerCPU
		ratios[riscv].append(annualComputations[riscv]['v' + str(i)] / TCO[riscv])
		i = i + 1

# Prepare data
riscv_labels = list(TCO.keys())
v_labels = ['v0', 'v1', 'v2', 'v3']

# Extract annual computation values for plotting
annual_computation_values = {
    v: [annualComputations[riscv][v] for riscv in riscv_labels] for v in v_labels
}

# Plot 1: TCO Bar Plot
plt.figure(figsize=(10, 5))
plt.bar(riscv_labels, list(TCO.values()), color=['blue', 'orange', 'green'])
plt.title('Total Cost of Ownership (TCO) for each RISC-V- Type')
plt.ylabel('TCO (€)')
plt.xlabel('RISC-V Type')
plt.tight_layout()
plt.savefig("tco_bar_plot.png")
plt.close()


# Plot 2: Annual Computations
plt.figure(figsize=(12, 6))

# Plot each version's annual computation values
for v, values in annual_computation_values.items():
    plt.plot(riscv_labels, values, marker='o', label=f'Annual Computations {v}')

plt.title('Annual Computations for each RISC-V Type and Version')
plt.xlabel('RISC-V Type')
plt.ylabel('Annual Computations')
plt.yscale('log')  # Optional: Use a log scale for better visualization of large values
plt.legend()
plt.tight_layout()
plt.savefig("annual_computations_plot.png")
plt.close()

# Plot 3: TCO/Annual Computations Ratios

plt.figure(figsize=(12, 6))
x = np.arange(len(v_labels))  # Positions for v_labels
width = 0.25

# Plot bars for each RISC-V- type
for i, riscv in enumerate(riscv_labels):
    plt.bar(x + i * width, ratios[riscv], width, label=riscv)

plt.title('TCO / Annual Computations Ratios by Version (v0, v1, v2, v3)')
plt.xlabel('Version')
plt.ylabel('TCO/Annual Computations (Ratio)')
plt.xticks(x + width, v_labels)
plt.legend()
plt.tight_layout()
plt.savefig("tco_ratios_plot.png")
plt.close()