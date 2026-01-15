import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = "results.csv"

v = pd.read_excel(file_path)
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
	'RISC-V-1': 200 * 10**20,
	'RISC-V-2': 210 * 10**20,
	'RISC-V-3': 245 * 10**20,
	'RISC-V-4': 255 * 10**20
}

# euro
cost = {
	'RISC-V-1': 100,
	'RISC-V-2': 120,
	'RISC-V-3': 140,
	'RISC-V-4': 150
}

# watt
power = {
	'RISC-V-1': 50,
	'RISC-V-2': 55,
	'RISC-V-3': 65,
	'RISC-V-4': 70
}

# Note: 1kwh = 1000 watt / 3600 sec
kwhCost = 0.00011

totalTimeOn = 3 * 365 * 24 * 3600


TCO = {}
totalMoney = {}
ratios = {}

numOfProcessors = 100000
executionsPerCPU = {}

for riscv in riscvLabels:
     
	energyPerCPU_J = power[riscv] * totalTimeOn
	totalEnergy_J = numOfProcessors * energyPerCPU_J
	energyCost = totalEnergy_J * kwhCost / 3_600_000

	TCO[riscv] = (numOfProcessors * cost[riscv]) + energyCost

revenue = {}
cycles_per_run = {}
cycles_for = {}
executions = {}
costs = {}

costs['Aliquot'] = 1.30
costs['MatMul_100'] = 1.20
costs['MatMul_180'] = 1.80
costs['Bubble_10k'] = 1.10
costs['Bubble_12k5'] = 1.40

percentiles = {}
percentiles['Aliquot'] = 0.25
percentiles['MatMul_100'] = 0.20
percentiles['MatMul_180'] = 0.25
percentiles['Bubble_10k'] = 0.10
percentiles['Bubble_12k5'] = 0.20

allExecutions = {}
for riscv in riscvLabels:
	# i = 0
	# ratios[riscv] = []
	# for v in [v1,v2,v3,v4]:
	
	# programCycles = int(v[v['Cycle Statistics'] == 'Total Cycles'][riscv].iloc[0])
	
	allCycles = numOfProcessors * frequency[riscv] * totalTimeOn

	revenue[riscv] = 0
	allExecutions[riscv] = 0
	for prog in ['Aliquot', 'MatMul_100', 'MatMul_180', 'Bubble_10k', 'Bubble_12k5']:
		cycles_for[prog] = percentiles[prog] * allCycles
		cycles_per_run[prog] = int(v[v['Program'] == prog][riscv].iloc[0])
		executions[prog] = cycles_for[prog] / cycles_per_run[prog]
		revenue[riscv] += executions[prog] * costs[prog]
	
	# executionsPerCPU['aliquot'] = (frequency[riscv] * totalTimeOn) / programCycles
     
	# totalMoney[riscv] = 10000 * executionsPerCPU

	ratios[riscv].append(allExecutions[riscv]['v' + str(i)] / TCO[riscv])
	# i = i + 1

# Prepare data
riscv_labels = list(TCO.keys())
# v_labels = ['v0', 'v1', 'v2', 'v3']

# Extract annual computation values for plotting
# annual_computation_values = {
#     v: [allExecutions[riscv][v] for riscv in riscv_labels] for v in v_labels
# }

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
for riscv in riscv_labels:
    plt.plot(riscv_labels, revenue[riscv], marker='o', label=f'Annual Computations')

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