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

### NAND2 Cell Delay Table Inspection

I examined the `sky130_fd_sc_hd__nand2_1` cell in the SKY130 HD Liberty file and extracted its `cell_rise` lookup table.

**Table Structure:**
- `index_1`: Input transition values (ns).
- `index_2`: Output load values (pF).
- `values`: A 7 × 7 matrix containing corresponding cell rise-delay values (ns).

**Observations:**
- The table contains 7 input slew points and 7 output load points.
- Cell rise delay generally increases with increasing output load.
- Higher input slew values also result in higher rise delay for the corresponding load.

This inspection helped me understand how timing information is characterized and stored for NAND2 standard cells.

**Liberty Code Excerpt:**

```liberty
cell_rise ("del_1_7_7") {
    index_1("0.0100000000, 0.0230506000, 0.0531329000, 0.1224740000, 0.2823110000, 0.6507430000, 1.5000000000");

    index_2("0.0005000000, 0.0013165500, 0.0034665900, 0.0091278700, 0.0240345000, 0.0632852000, 0.1666360000");

    values(
        "0.0240063000, 0.0297255000, 0.0438504000, 0.0795463000, 0.1715528000, 0.4137325000, 1.0495054000",
        "0.0289988000, 0.0346509000, 0.0487512000, 0.0844679000, 0.1772878000, 0.4204850000, 1.0572072000"
    );
}
```


## 6. Conclusion

In Week 1, the fundamentals of logic gates, standard cells, propagation delay, input slew, and output load were studied.

The SKY130 Liberty file was inspected to understand timing lookup tables, and an inverter delay-versus-load graph was created.

This knowledge provides the foundation for extracting timing features and developing a machine learning-based gate delay predictor in the upcoming weeks.
