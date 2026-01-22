import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

cpu_cycles = pd.read_csv("csv/cpu_cycles.csv")
# stalls_cpu = pd.read_csv("csv/stalls_cpu.csv")
stalls_l1_program = pd.read_csv("csv/stalls_l1_program.csv")
stalls_l1_data = pd.read_csv("csv/stalls_l1_data.csv")
stalls_l2 = pd.read_csv("csv/stalls_l2.csv")

scale_coefficient = {
	'Aliquot': 1,
	'MatMul_100': 4**3,
	'MatMul_180': 4**3,
	'Bubble_10k': 50**2,
	'Bubble_12k5': 50**2
}

def get_cycles_per_run(riscv,prog):
	return int(cpu_cycles[cpu_cycles['Program'] == prog][riscv].iloc[0]) * scale_coefficient[prog] + \
		int(stalls_l2[stalls_l2['Program'] == prog][riscv].iloc[0]) * scale_coefficient[prog] + \
		int(stalls_l1_data[stalls_l1_data['Program'] == prog][riscv].iloc[0]) * scale_coefficient[prog] + \
		int(stalls_l1_program[stalls_l1_program['Program'] == prog][riscv].iloc[0]) # no scale coeffient for instructions


# RISC-V-1 - Data hazard Detection, Stall-on-branch
# RISC-V-2 - Data hazard Detection, Branch Predictor: Always not taken without BTB (#bits=0)
# RISC-V-3 - Data hazard Detection, Branch Predictor: 1 prediction-bit, BTB & BHT of 2 bits, BHR of 2 bit, forwarding
# RISC-V-4 - Data hazard Detection, Branch Predictor: 2 prediction-bit, BTB & BHT of 3 bits, BHR of 2 bit, forwarding

riscvLabels = ['RISC-V-1','RISC-V-2','RISC-V-3','RISC-V-4'] # ,'RISC-V-4'

# MHz = 10 ^ 20 Hz = 10 ^ 20 cycles/sec
frequency = {
	'RISC-V-1': 200e6,
	'RISC-V-2': 210e6,
	'RISC-V-3': 245e6,
	'RISC-V-4': 255e6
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

numOfProcessors = 100000

for riscv in riscvLabels:
     
	energyPerCPU_J = power[riscv] * totalTimeOn
	totalEnergy_J = numOfProcessors * energyPerCPU_J
	energyCost = totalEnergy_J * kwhCost / 3_600_000

	TCO[riscv] = (numOfProcessors * cost[riscv]) + energyCost
	print(riscv, TCO[riscv])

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
profit = {}
for riscv in riscvLabels:
	allCycles = numOfProcessors * frequency[riscv] * totalTimeOn

	revenue[riscv] = 0
	allExecutions[riscv] = 0
	# print(riscv)
	executions[riscv] = {}
	for prog in ['Aliquot', 'MatMul_100', 'MatMul_180', 'Bubble_10k', 'Bubble_12k5']:
		cycles_for[prog] = percentiles[prog] * allCycles

		cycles_per_run[prog] = get_cycles_per_run(riscv,prog)
	
		# print(prog, cycles_per_run[prog])

		executions[riscv][prog] = cycles_for[prog] / cycles_per_run[prog]
		revenue[riscv] += executions[riscv][prog] * costs[prog]
	
	profit[riscv] = revenue[riscv] - TCO[riscv]
	print(riscv, profit[riscv])

os.makedirs("plots", exist_ok=True)

# Plot 1: Executions per program 
programs = list(costs.keys())
x = np.arange(len(programs))
width = 0.2

plt.figure(figsize=(14, 6))

for i, riscv in enumerate(riscvLabels):
    values = [executions[riscv][p] for p in programs]
    plt.bar(x + i*width, values, width, label=riscv)

plt.xticks(x + width*1.5, programs, rotation=20)
plt.ylabel('Number of Executions')
plt.yscale('log')
plt.title('Program Executions per CPU Architecture')
plt.legend()
plt.tight_layout()
plt.savefig("plots/plot1_program_executions.png")
plt.close()

# Plot 2: TCO – Revenue – Profit per CPU
x = np.arange(len(riscvLabels))
width = 0.25

plt.figure(figsize=(12, 6))
plt.yscale("log")

plt.bar(x - width, [TCO[r] for r in riscvLabels], width, label='TCO (€)')
plt.bar(x, [revenue[r] for r in riscvLabels], width, label='Revenue (€)')
plt.bar(x + width, [profit[r] for r in riscvLabels], width, label='Profit (€)')

plt.xticks(x, riscvLabels)
plt.ylabel('Euro (€)')
plt.title('TCO, Revenue and Profit per RISC-V Architecture')
plt.legend()
plt.tight_layout()
plt.savefig("plots/plot2_tco_revenue_profit.png")
plt.close()

# Plot 3:ROI (Return on Investment) = Profit / TCO
roi = {r: profit[r] / TCO[r] for r in riscvLabels}

plt.figure(figsize=(10, 5))
plt.bar(riscvLabels, [roi[r] for r in riscvLabels])
plt.ylabel('ROI (Profit / TCO)')
plt.title('Return on Investment per RISC-V Architecture')
plt.tight_layout()
plt.savefig("plots/plot3_roi.png")
plt.close()