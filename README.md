# Octagonal Nixie Watch

Welcome to the **Octagonal Nixie Watch** project! This repository contains the hardware design files and scripts for a custom-built, retro-futuristic wristwatch. The watch uses an array of IN-3 neon lamps to indicate time, controlled by an STM32 microcontroller, all packaged within a unique octagonal form factor.

## Overview

Unlike standard smartwatches, this Nixie Watch relies on vintage IN-3 neon lamps to display the time. To achieve this in a compact, battery-powered wearable device, the system includes a high-voltage boost converter to drive the lamps, a real-time clock for accurate timekeeping, and a dedicated Python script to programmatically build sections of the schematic.

## Key Hardware Components

- **Microcontroller (MCU):** STM32 (U3) acts as the brain of the watch, handling time logic, communicating with the RTC, and switching the high-voltage display drivers.
- **Display:** 12 $\times$ IN-3 Neon Lamps serve as the display elements around the octagonal watch face.
- **Display Drivers:** MMBTA42 high-voltage NPN transistors are used to safely switch the high voltage for each of the 12 IN-3 lamps.
- **High-Voltage Power Supply:** An MC34063 DC-DC boost converter (U4) steps up the low battery voltage (e.g., 3.3V) to the high voltage necessary to strike and sustain the neon lamps.
- **Real-Time Clock (RTC):** A PCF8563 I2C RTC (U5) paired with a 32.768 kHz crystal ensures accurate timekeeping even when the main MCU is in deep sleep.

## Repository Structure

- **`Nixie_Watch.kicad_pro` / `.kicad_sch` / `.kicad_pcb`**: The core KiCad project files containing the schematic design and the printed circuit board layout.
- **`add_components.py`**: A custom Python utility script designed to procedurally add components to the KiCad schematic (`Nixie_Watch.kicad_sch`). It injects:
  - The MC34063 HV boost converter circuit
  - The PCF8563 RTC circuit with its crystal and bypass capacitors
  - The 12 IN-3 Neon lamps along with their respective MMBTA42 transistor drivers
  - Net labels to correctly interface these new blocks with the existing STM32 MCU

## Getting Started

### Prerequisites

- **KiCad 7.0+** (or compatible version) to open and edit the hardware design files.
- **Python 3.x** to run the schematic generation script.

### Using the Python Script

If you are modifying the schematic and need to regenerate the procedural components:

1. Close KiCad to ensure there are no file access conflicts.
2. Run the procedural generation script:
   ```bash
   python3 add_components.py
   ```
3. Open `Nixie_Watch.kicad_sch` in KiCad. The new components (HV Boost, RTC, Lamps, and Net Labels) will be added to the schematic. You can then arrange them as needed.

THIS IS STILL WORK IN PROGRESS,

## License

*(Add your chosen license here)*
