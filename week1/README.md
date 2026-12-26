# Week 1 – Fundamentals of Gate Delay Prediction

## 1. Introduction

This week focuses on understanding digital logic gates, standard cells, and propagation delay using the SKY130 standard-cell library.

The objective is to understand how gate delay changes with input slew and output load by inspecting Liberty timing data.

## 2. Objectives

- Understand logic gates and standard cells.
- Understand propagation delay, input slew, and output load.
- Learn how to read timing lookup tables in Liberty files.
- Inspect inverter and NAND2 cell timing data.
- Plot cell delay versus output load.

## 3. Basic Concepts

### Logic Gates

Logic gates are fundamental building blocks of digital circuits. Examples include AND, OR, NOT, NAND, and NOR gates.

### Standard Cells

Standard cells are pre-designed and characterized logic blocks used in integrated circuit design.

Examples:
- Inverter (INV)
- NAND2
- AND2
- NOR2

### Propagation Delay

Propagation delay is the time taken for a change at the input of a logic gate to produce a corresponding change at its output.

### Input Slew

Input slew represents how quickly the input signal transitions from one logic level to another.

### Output Load

Output load is the capacitance connected to the output of a cell. Higher output capacitance generally increases propagation delay.

## 4. Liberty File Analysis

A Liberty (`.lib`) file contains timing, power, and other electrical characteristics of standard cells.

For this project, the SKY130 standard-cell library was inspected.

The following cells were examined:

- `sky130_fd_sc_hd__inv_1`
- `sky130_fd_sc_hd__nand2_1`

The `cell_rise` timing table was used to study propagation delay.

### Understanding the Lookup Table

A Liberty timing table contains three important components:

**1. index_1**

Represents input transition time (input slew), measured in nanoseconds.

**2. index_2**

Represents total output net capacitance (output load), measured in picofarads.

**3. values**

Contains the corresponding cell delay values for combinations of input slew and output load.

Each row corresponds to an input slew value, and each column corresponds to an output load value.

### Units

The inspected Liberty file specifies:

- Time unit: `1ns`
- Capacitive load unit: `1pf`

Therefore, delay and input slew are measured in nanoseconds, while output load is measured in picofarads.

## 5. Delay vs Output Load

The inverter cell `sky130_fd_sc_hd__inv_1` was used to study the relationship between output load and cell rise delay.

For this plot:
- Cell: `sky130_fd_sc_hd__inv_1`
- Input slew: 0.01 ns (fixed)
- X-axis: Output load (pF)
- Y-axis: Cell rise delay (ns)

The image is in the file  
inv1_delay_vs_load_units.png attached with the folder

### Observation

As output load increases, the cell rise delay also increases.

This demonstrates that output capacitance has a significant effect on the propagation delay of a standard cell.

## 6. Conclusion

In Week 1, the fundamentals of logic gates, standard cells, propagation delay, input slew, and output load were studied.

The SKY130 Liberty file was inspected to understand timing lookup tables, and an inverter delay-versus-load graph was created.

This knowledge provides the foundation for extracting timing features and developing a machine learning-based gate delay predictor in the upcoming weeks.
