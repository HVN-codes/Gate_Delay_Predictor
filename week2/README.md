# Week 2 – Build the Dataset

## Project Overview
This project extracts timing data from the SKY130 HD Standard Cell Liberty file and converts it into a structured dataset for machine learning.

## Source Data
- Library: SKY130 HD
- Process corner: Typical (TT)
- Temperature: 25°C
- Voltage: 1.80 V

## Extraction Process
A Python parser was developed using:
- Python
- Regular Expressions (`re`)
- Pandas

The parser extracts:
- Standard cell name
- Cell type
- Drive strength
- Input slew
- Output load
- Timing type (rise/fall)
- Propagation delay

## Dataset Summary
- **Total rows:** 131,516
- **Unique cells:** 414
- **Missing values:** 0

## Dataset Columns

| Column | Description |
|---|---|
| cell | Full standard cell name |
| cell_type | Type of logic cell |
| drive_strength | Cell drive strength |
| slew | Input transition time (ns) |
| load | Output capacitance (pF) |
| timing_type | Rise or fall |
| delay | Propagation delay (ns) |

## Validation
- Checked missing values.
- Examined delay and slew distributions.
- Verified rise and fall timing entries.
- Preserved negative delay values found in the original Liberty data rather than modifying source values.

## Files
- `parse_liberty.py` – Python script used to extract timing data.
- `dataset.csv` – Extracted and structured timing dataset.

## Outcome
Successfully converted SKY130 HD Liberty timing tables into a structured dataset containing 131,516 rows across 414 unique standard cells. This dataset will be used for the next stage of the project: training and comparing machine learning models.
