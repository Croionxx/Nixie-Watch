#!/usr/bin/env python3
"""
Add all missing components to the Nixie Watch schematic.

Sections:
1. MC34063 HV Boost Converter (U4) + supporting components
2. PCF8563 RTC (U5) + crystal + bypass
3. 12x IN-3 Neon Lamps with MMBTA42 drivers
4. Net labels connecting to existing STM32 MCU (U3)
"""

import uuid
import copy

SCHEMATIC_FILE = "Nixie_Watch.kicad_sch"
PROJECT_UUID = "efeb7f98-ce56-49a6-bb47-6f35dcdd5252"


def uid():
    return str(uuid.uuid4())


# ===========================================================================
# LIB SYMBOL DEFINITIONS (to insert into the lib_symbols section)
# ===========================================================================

def make_lib_symbols():
    """Return lib_symbol definitions for all new component types."""
    symbols = []

    # --- Device:L (Inductor) ---
    symbols.append(f'''
\t\t(symbol "Device:L"
\t\t\t(pin_numbers
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(pin_names
\t\t\t\t(offset 0.254)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "L"
\t\t\t\t(at 1.27 1.27 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "L"
\t\t\t\t(at 1.27 -1.27 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "Inductor"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "L_0_1"
\t\t\t\t(arc
\t\t\t\t\t(start 0 -2.54)
\t\t\t\t\t(mid 0.6323 -1.905)
\t\t\t\t\t(end 0 -1.27)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(arc
\t\t\t\t\t(start 0 -1.27)
\t\t\t\t\t(mid 0.6323 -0.635)
\t\t\t\t\t(end 0 0)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(arc
\t\t\t\t\t(start 0 0)
\t\t\t\t\t(mid 0.6323 0.635)
\t\t\t\t\t(end 0 1.27)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(arc
\t\t\t\t\t(start 0 1.27)
\t\t\t\t\t(mid 0.6323 1.905)
\t\t\t\t\t(end 0 2.54)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "L_1_1"
\t\t\t\t(pin passive line
\t\t\t\t\t(at 0 3.81 270)
\t\t\t\t\t(length 1.27)
\t\t\t\t\t(name ""
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 0 -3.81 90)
\t\t\t\t\t(length 1.27)
\t\t\t\t\t(name ""
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Device:D (Diode) ---
    symbols.append(f'''
\t\t(symbol "Device:D"
\t\t\t(pin_numbers
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(pin_names
\t\t\t\t(offset 1.016)
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "D"
\t\t\t\t(at 0 2.54 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "D"
\t\t\t\t(at 0 -2.54 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "Diode"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "D_0_1"
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy -1.27 1.27) (xy -1.27 -1.27)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 1.27 0) (xy -1.27 0)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 1.27 1.27) (xy 1.27 -1.27) (xy -1.27 0) (xy 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "D_1_1"
\t\t\t\t(pin passive line
\t\t\t\t\t(at -3.81 0 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "K"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 3.81 0 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "A"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Device:Crystal ---
    symbols.append(f'''
\t\t(symbol "Device:Crystal"
\t\t\t(pin_numbers
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(pin_names
\t\t\t\t(offset 1.016)
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "Y"
\t\t\t\t(at 0 3.81 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "Crystal"
\t\t\t\t(at 0 -2.54 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "Two pin crystal"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "Crystal_0_1"
\t\t\t\t(rectangle
\t\t\t\t\t(start -0.762 1.524)
\t\t\t\t\t(end 0.762 -1.524)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy -1.524 -1.778) (xy -1.524 1.778)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.508)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 1.524 -1.778) (xy 1.524 1.778)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.508)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "Crystal_1_1"
\t\t\t\t(pin passive line
\t\t\t\t\t(at -3.81 0 0)
\t\t\t\t\t(length 2.286)
\t\t\t\t\t(name ""
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 3.81 0 180)
\t\t\t\t\t(length 2.286)
\t\t\t\t\t(name ""
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Nixie:MC34063 (Generic 8-pin IC) ---
    # Pin layout: left side pins 1-4 (top to bottom), right side pins 5-8 (bottom to top)
    # Pin1=SWC(out), Pin2=SWE(in), Pin3=TC(passive), Pin4=GND(pwr_in)
    # Pin5=CII(in), Pin6=VCC(pwr_in), Pin7=Ipk(in), Pin8=DRC(passive)
    symbols.append(f'''
\t\t(symbol "Nixie:MC34063"
\t\t\t(pin_names
\t\t\t\t(offset 1.016)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "U"
\t\t\t\t(at -7.62 8.89 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "MC34063"
\t\t\t\t(at 2.54 8.89 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
\t\t\t\t(at 0 -12.7 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "DC-DC Converter Controller, boost/buck/inverting"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "MC34063_0_1"
\t\t\t\t(rectangle
\t\t\t\t\t(start -7.62 7.62)
\t\t\t\t\t(end 7.62 -7.62)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type background)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "MC34063_1_1"
\t\t\t\t(pin output line
\t\t\t\t\t(at -10.16 5.08 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "SWC"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin input line
\t\t\t\t\t(at -10.16 2.54 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "SWE"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at -10.16 0 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "TC"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "3"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin power_in line
\t\t\t\t\t(at -10.16 -2.54 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "GND"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "4"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin input line
\t\t\t\t\t(at 10.16 -5.08 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "CII"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "5"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin power_in line
\t\t\t\t\t(at 10.16 -2.54 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "VCC"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "6"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin input line
\t\t\t\t\t(at 10.16 0 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "Ipk"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "7"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 10.16 2.54 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "DRC"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "8"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Nixie:PCF8563 (RTC 8-pin IC) ---
    # Pin1=OSCI, Pin2=OSCO, Pin3=INT, Pin4=VSS
    # Pin5=SDA, Pin6=SCL, Pin7=CLKOUT, Pin8=VDD
    symbols.append(f'''
\t\t(symbol "Nixie:PCF8563"
\t\t\t(pin_names
\t\t\t\t(offset 1.016)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "U"
\t\t\t\t(at -7.62 8.89 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "PCF8563"
\t\t\t\t(at 2.54 8.89 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
\t\t\t\t(at 0 -12.7 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "Real-time clock/calendar I2C"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "PCF8563_0_1"
\t\t\t\t(rectangle
\t\t\t\t\t(start -7.62 7.62)
\t\t\t\t\t(end 7.62 -7.62)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type background)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "PCF8563_1_1"
\t\t\t\t(pin input line
\t\t\t\t\t(at -10.16 5.08 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "OSCI"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin output line
\t\t\t\t\t(at -10.16 2.54 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "OSCO"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin open_collector line
\t\t\t\t\t(at -10.16 0 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "~{{INT}}"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "3"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin power_in line
\t\t\t\t\t(at -10.16 -2.54 0)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "VSS"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "4"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin bidirectional line
\t\t\t\t\t(at 10.16 -5.08 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "SDA"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "5"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin bidirectional line
\t\t\t\t\t(at 10.16 -2.54 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "SCL"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "6"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin output line
\t\t\t\t\t(at 10.16 0 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "CLKOUT"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "7"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin power_in line
\t\t\t\t\t(at 10.16 2.54 180)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "VDD"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "8"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Nixie:MMBTA42 (NPN HV transistor) ---
    # Pin1=B, Pin2=E, Pin3=C (SOT-23)
    symbols.append(f'''
\t\t(symbol "Nixie:MMBTA42"
\t\t\t(pin_names
\t\t\t\t(offset 0)
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "Q"
\t\t\t\t(at 5.08 1.905 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "MMBTA42"
\t\t\t\t(at 5.08 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" "Package_TO_SOT_SMD:SOT-23"
\t\t\t\t(at 5.08 -1.905 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "300V 0.5A NPN High Voltage Transistor, SOT-23"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "MMBTA42_0_1"
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.635 0.635) (xy 2.54 2.54)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.635 -0.635) (xy 2.54 -2.54)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.635 1.905) (xy 0.635 -1.905)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.508)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 1.27 -1.27) (xy 0.635 -0.635) (xy 1.905 -1.905)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type outline)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "MMBTA42_1_1"
\t\t\t\t(pin passive line
\t\t\t\t\t(at -2.54 0 0)
\t\t\t\t\t(length 3.175)
\t\t\t\t\t(name "B"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 2.54 -5.08 90)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "E"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 2.54 5.08 270)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "C"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "3"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Nixie:NMOS_IRF840 (N-Channel MOSFET) ---
    # Pin1=G, Pin2=S, Pin3=D
    symbols.append(f'''
\t\t(symbol "Nixie:NMOS_IRF840"
\t\t\t(pin_names
\t\t\t\t(offset 0)
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "Q"
\t\t\t\t(at 5.08 1.905 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "IRF840"
\t\t\t\t(at 5.08 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t\t(justify left)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" "Package_TO_SOT_THT:TO-220-3_Vertical"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "500V 8A N-Channel MOSFET, TO-220"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "NMOS_IRF840_0_1"
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.254 1.778) (xy 0.254 -1.778)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.508)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.762 -1.27) (xy 0.762 -2.286)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.762 0.508) (xy 0.762 -0.508)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.762 2.286) (xy 0.762 1.27)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 2.54 2.54) (xy 2.54 1.778) (xy 0.762 1.778)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 2.54 -2.54) (xy 2.54 0) (xy 0.762 0)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.762 -1.778) (xy 2.54 -1.778) (xy 2.54 -2.54)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy 0.762 0.508) (xy 1.778 0) (xy 0.762 -0.508) (xy 0.762 0.508)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type outline)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "NMOS_IRF840_1_1"
\t\t\t\t(pin input line
\t\t\t\t\t(at -2.54 0 0)
\t\t\t\t\t(length 2.794)
\t\t\t\t\t(name "G"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 2.54 -5.08 90)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "S"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 2.54 5.08 270)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "D"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "3"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    # --- Nixie:NeonLamp (2-pin) ---
    symbols.append(f'''
\t\t(symbol "Nixie:NeonLamp"
\t\t\t(pin_numbers
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(pin_names
\t\t\t\t(offset 1.016)
\t\t\t\t(hide yes)
\t\t\t)
\t\t\t(exclude_from_sim no)
\t\t\t(in_bom yes)
\t\t\t(on_board yes)
\t\t\t(in_pos_files yes)
\t\t\t(duplicate_pin_numbers_are_jumpers no)
\t\t\t(property "Reference" "NE"
\t\t\t\t(at 0 3.81 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Value" "IN-3"
\t\t\t\t(at 0 -3.81 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Footprint" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Datasheet" ""
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(property "Description" "Neon indicator lamp IN-3"
\t\t\t\t(at 0 0 0)
\t\t\t\t(show_name no)
\t\t\t\t(do_not_autoplace no)
\t\t\t\t(hide yes)
\t\t\t\t(effects
\t\t\t\t\t(font
\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "NeonLamp_0_1"
\t\t\t\t(circle
\t\t\t\t\t(center 0 0)
\t\t\t\t\t(radius 2.54)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0.254)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(polyline
\t\t\t\t\t(pts
\t\t\t\t\t\t(xy -0.762 -0.508) (xy 0 1.016) (xy 0.762 -0.508)
\t\t\t\t\t)
\t\t\t\t\t(stroke
\t\t\t\t\t\t(width 0)
\t\t\t\t\t\t(type default)
\t\t\t\t\t)
\t\t\t\t\t(fill
\t\t\t\t\t\t(type none)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(symbol "NeonLamp_1_1"
\t\t\t\t(pin passive line
\t\t\t\t\t(at 0 5.08 270)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "A"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "1"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t\t(pin passive line
\t\t\t\t\t(at 0 -5.08 90)
\t\t\t\t\t(length 2.54)
\t\t\t\t\t(name "K"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t\t(number "2"
\t\t\t\t\t\t(effects
\t\t\t\t\t\t\t(font
\t\t\t\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t\t\t\t)
\t\t\t\t\t\t)
\t\t\t\t\t)
\t\t\t\t)
\t\t\t)
\t\t\t(embedded_fonts no)
\t\t)''')

    return "\n".join(symbols)


# ===========================================================================
# HELPER FUNCTIONS for generating schematic elements
# ===========================================================================

PWR_NUM = [30]  # mutable counter for #PWR references

def next_pwr():
    PWR_NUM[0] += 1
    return f"#PWR{PWR_NUM[0]:03d}"


def make_symbol_instance(lib_id, ref, value, x, y, angle, pin_count_or_list, footprint="", description=""):
    """Generate a symbol instance block."""
    u = uid()
    lines = []
    lines.append(f'\t(symbol')
    lines.append(f'\t\t(lib_id "{lib_id}")')
    lines.append(f'\t\t(at {x} {y} {angle})')
    lines.append(f'\t\t(unit 1)')
    lines.append(f'\t\t(body_style 1)')
    lines.append(f'\t\t(exclude_from_sim no)')
    lines.append(f'\t\t(in_bom yes)')
    lines.append(f'\t\t(on_board yes)')
    lines.append(f'\t\t(in_pos_files yes)')
    lines.append(f'\t\t(dnp no)')
    lines.append(f'\t\t(fields_autoplaced yes)')
    lines.append(f'\t\t(uuid "{u}")')

    # Reference property
    lines.append(f'\t\t(property "Reference" "{ref}"')
    lines.append(f'\t\t\t(at {x+2} {y-3} 0)')
    if ref.startswith("#"):
        lines.append(f'\t\t\t(hide yes)')
    lines.append(f'\t\t\t(show_name no)')
    lines.append(f'\t\t\t(do_not_autoplace no)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size 1.27 1.27)')
    lines.append(f'\t\t\t\t)')
    if not ref.startswith("#"):
        lines.append(f'\t\t\t\t(justify left)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')

    # Value property
    lines.append(f'\t\t(property "Value" "{value}"')
    lines.append(f'\t\t\t(at {x+2} {y-5} 0)')
    lines.append(f'\t\t\t(show_name no)')
    lines.append(f'\t\t\t(do_not_autoplace no)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size 1.27 1.27)')
    lines.append(f'\t\t\t\t)')
    if not ref.startswith("#"):
        lines.append(f'\t\t\t\t(justify left)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')

    # Footprint property
    lines.append(f'\t\t(property "Footprint" "{footprint}"')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(hide yes)')
    lines.append(f'\t\t\t(show_name no)')
    lines.append(f'\t\t\t(do_not_autoplace no)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size 1.27 1.27)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')

    # Datasheet property
    lines.append(f'\t\t(property "Datasheet" ""')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(hide yes)')
    lines.append(f'\t\t\t(show_name no)')
    lines.append(f'\t\t\t(do_not_autoplace no)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size 1.27 1.27)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')

    # Description property
    lines.append(f'\t\t(property "Description" "{description}"')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(hide yes)')
    lines.append(f'\t\t\t(show_name no)')
    lines.append(f'\t\t\t(do_not_autoplace no)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size 1.27 1.27)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')

    # Pins
    if isinstance(pin_count_or_list, int):
        pins = [str(i+1) for i in range(pin_count_or_list)]
    else:
        pins = [str(p) for p in pin_count_or_list]

    for p in pins:
        lines.append(f'\t\t(pin "{p}"')
        lines.append(f'\t\t\t(uuid "{uid()}")')
        lines.append(f'\t\t)')

    # Instances
    lines.append(f'\t\t(instances')
    lines.append(f'\t\t\t(project "Nixie_Watch"')
    lines.append(f'\t\t\t\t(path "/{PROJECT_UUID}"')
    lines.append(f'\t\t\t\t\t(reference "{ref}")')
    lines.append(f'\t\t\t\t\t(unit 1)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t)')

    return "\n".join(lines)


def make_wire(x1, y1, x2, y2):
    return f'''\t(wire
\t\t(pts
\t\t\t(xy {x1} {y1}) (xy {x2} {y2})
\t\t)
\t\t(stroke
\t\t\t(width 0)
\t\t\t(type default)
\t\t)
\t\t(uuid "{uid()}")
\t)'''


def make_label(name, x, y, angle=0):
    return f'''\t(label "{name}"
\t\t(at {x} {y} {angle})
\t\t(effects
\t\t\t(font
\t\t\t\t(size 1.27 1.27)
\t\t\t)
\t\t\t(justify left bottom)
\t\t)
\t\t(uuid "{uid()}")
\t)'''


def make_junction(x, y):
    return f'''\t(junction
\t\t(at {x} {y})
\t\t(diameter 0)
\t\t(color 0 0 0 0)
\t\t(uuid "{uid()}")
\t)'''


def make_gnd(x, y):
    ref = next_pwr()
    return make_symbol_instance("power:GND", ref, "GND", x, y, 0, [1],
                                description='Power symbol creates a global label with name "GND" , ground')


def make_33v(x, y, angle=0):
    ref = next_pwr()
    return make_symbol_instance("power:+3.3V", ref, "+3.3V", x, y, angle, [1],
                                description='Power symbol creates a global label with name "+3.3V"')


def make_vbat_label(x, y, angle=0):
    """Use net label VBAT to connect to battery voltage"""
    return make_label("VBAT", x, y, angle)


def make_rectangle(x1, y1, x2, y2):
    return f'''\t(rectangle
\t\t(start {x1} {y1})
\t\t(end {x2} {y2})
\t\t(stroke
\t\t\t(width 0)
\t\t\t(type default)
\t\t)
\t\t(fill
\t\t\t(type none)
\t\t)
\t\t(uuid "{uid()}")
\t)'''


def make_text(text, x, y):
    return f'''\t(text "{text}"
\t\t(exclude_from_sim no)
\t\t(at {x} {y} 0)
\t\t(effects
\t\t\t(font
\t\t\t\t(size 1.27 1.27)
\t\t\t)
\t\t)
\t\t(uuid "{uid()}")
\t)'''


# ===========================================================================
# SECTION 1: HV BOOST CONVERTER
# ===========================================================================

def build_boost_converter():
    """Build the MC34063 HV boost converter section."""
    elements = []

    # --- Section box and title ---
    elements.append(make_rectangle(10, 148, 105, 215))
    elements.append(make_text("HV Boost Converter (~90V)", 12, 150))

    # MC34063 (U4) at center of boost section
    # IC placed at (45, 175)
    # Left pins exit at x=34.84, right pins exit at x=55.16
    # Pin1=SWC at (34.84, 169.92)  -> left, y=175-5.08
    # Pin2=SWE at (34.84, 172.46)  -> left, y=175-2.54
    # Pin3=TC  at (34.84, 175)     -> left, y=175
    # Pin4=GND at (34.84, 177.54)  -> left, y=175+2.54
    # Pin5=CII at (55.16, 180.08)  -> right, y=175+5.08
    # Pin6=VCC at (55.16, 177.54)  -> right, y=175+2.54
    # Pin7=Ipk at (55.16, 175)     -> right, y=175
    # Pin8=DRC at (55.16, 172.46)  -> right, y=175-2.54
    u4_x, u4_y = 45, 175
    elements.append(make_symbol_instance("Nixie:MC34063", "U4", "MC34063", u4_x, u4_y, 0, 8,
                                          footprint="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
                                          description="DC-DC Converter Controller"))

    # --- Pin 2 (SWE) → GND ---
    # SWE exits left at (34.84, 172.46)
    swe_x, swe_y = 34.84, 172.46
    elements.append(make_wire(swe_x, swe_y, 30.48, swe_y))
    elements.append(make_gnd(30.48, swe_y))

    # --- Pin 4 (GND) → GND ---
    gnd_x, gnd_y = 34.84, 177.54
    elements.append(make_wire(gnd_x, gnd_y, 30.48, gnd_y))
    elements.append(make_gnd(30.48, gnd_y))

    # --- Pin 3 (TC) → Ct (680pF) → GND ---
    tc_x, tc_y = 34.84, 175
    ct_x, ct_y = 27.94, 175  # capacitor placed horizontally, rotated
    elements.append(make_wire(tc_x, tc_y, ct_x, tc_y))
    elements.append(make_symbol_instance("Device:C", "C_t", "680pF", ct_x, ct_y+5.08, 0, 2,
                                          description="Timing capacitor"))
    # Ct pin 1 at top (ct_x, ct_y+5.08-3.81) = (27.94, 176.27)
    # Ct pin 2 at bottom (ct_x, ct_y+5.08+3.81) = (27.94, 183.89)
    elements.append(make_wire(ct_x, tc_y, ct_x, 176.27))  # TC pin to Ct pin1
    elements.append(make_gnd(ct_x, 183.89))  # Ct pin2 to GND

    # --- Pin 8 (DRC) → VCC line ---
    drc_x, drc_y = 55.16, 172.46
    elements.append(make_wire(drc_x, drc_y, 60.96, drc_y))
    elements.append(make_wire(60.96, drc_y, 60.96, 167.64))
    elements.append(make_label("VBAT_BOOST", 60.96, 167.64, 90))

    # --- Pin 6 (VCC) → VBAT_BOOST ---
    vcc_x, vcc_y = 55.16, 177.54
    elements.append(make_wire(vcc_x, vcc_y, 60.96, vcc_y))
    elements.append(make_wire(60.96, vcc_y, 60.96, 172.46))
    elements.append(make_junction(60.96, 172.46))

    # --- C14 bypass cap near VCC: (63.5, 177.54) ---
    elements.append(make_symbol_instance("Device:C", "C14", "100nF", 63.5, 177.54, 0, 2,
                                          description="MC34063 bypass"))
    # C14 pin1 at (63.5, 173.73), pin2 at (63.5, 181.35)
    elements.append(make_wire(60.96, 177.54, 63.5, 177.54))
    elements.append(make_junction(60.96, 177.54))
    elements.append(make_wire(63.5, 177.54, 63.5, 173.73))
    elements.append(make_gnd(63.5, 181.35))

    # --- Pin 7 (Ipk) → Rsc junction ---
    ipk_x, ipk_y = 55.16, 175
    # Wire right to Rsc/source junction
    elements.append(make_wire(ipk_x, ipk_y, 68.58, ipk_y))
    elements.append(make_wire(68.58, ipk_y, 68.58, 190.5))

    # --- Pin 5 (CII) → Feedback midpoint ---
    cii_x, cii_y = 55.16, 180.08
    elements.append(make_wire(cii_x, cii_y, 78.74, cii_y))
    elements.append(make_wire(78.74, cii_y, 78.74, 185.42))
    elements.append(make_label("FB_MID", 78.74, 180.08))

    # --- Pin 1 (SWC) → R_gate (100Ω) → Q_HV gate ---
    swc_x, swc_y = 34.84, 169.92
    # R_gate horizontal: placed at (25.4, 169.92) rotated 90deg
    rg_x, rg_y = 25.4, 169.92
    elements.append(make_symbol_instance("Device:R", "R_gate", "100R", rg_x, rg_y, 90, 2,
                                          description="Gate resistor"))
    # R rotated 90°: pin1 at (rg_x-3.81, rg_y), pin2 at (rg_x+3.81, rg_y)
    elements.append(make_wire(swc_x, swc_y, rg_x+3.81, swc_y))  # SWC to R_gate pin2

    # Q_HV (NMOS IRF840) at (17.78, 175)
    # Gate pin at (17.78-2.54, 175) = (15.24, 175)
    # Source pin at (17.78+2.54, 175+5.08) = (20.32, 180.08)
    # Drain pin at (17.78+2.54, 175-5.08) = (20.32, 169.92)
    qhv_x, qhv_y = 17.78, 175
    elements.append(make_symbol_instance("Nixie:NMOS_IRF840", "Q_HV", "IRF840", qhv_x, qhv_y, 0, [1, 2, 3],
                                          footprint="Package_TO_SOT_THT:TO-220-3_Vertical",
                                          description="HV switching MOSFET"))
    # R_gate pin1 at (21.59, 169.92) → wire down to gate
    elements.append(make_wire(rg_x-3.81, swc_y, 15.24, swc_y))
    elements.append(make_wire(15.24, swc_y, 15.24, 175))  # down to gate

    # --- Q_HV Drain → L1 ---
    # Drain at (20.32, 169.92)
    drain_x, drain_y = 20.32, 169.92
    elements.append(make_wire(drain_x, drain_y, 20.32, 158))

    # L1 (inductor) horizontal at (30, 158) rotated 90
    l1_x, l1_y = 30.48, 158
    elements.append(make_symbol_instance("Device:L", "L1", "100uH", l1_x, l1_y, 90, 2,
                                          description="Boost inductor"))
    # L rotated 90: pin1 at (l1_x-3.81, l1_y), pin2 at (l1_x+3.81, l1_y)
    elements.append(make_wire(20.32, 158, l1_x-3.81, 158))  # Drain to L1 pin1

    # L1 pin2 → VBAT
    elements.append(make_wire(l1_x+3.81, 158, 40.64, 158))
    elements.append(make_label("VBAT", 40.64, 158, 0))

    # --- Q_HV Drain junction → D2 → HV_90V ---
    # D2 (diode) horizontal at (20.32, 153)
    # Actually, from the drain node (20.32, 158), we branch up to the diode
    elements.append(make_junction(20.32, 158))

    d2_x, d2_y = 20.32, 153
    elements.append(make_symbol_instance("Device:D", "D2", "FR107", d2_x-7.62, d2_y, 0, 2,
                                          description="Fast recovery diode"))
    # D horizontal: pin1 (K) at (d2_x-7.62-3.81, d2_y), pin2 (A) at (d2_x-7.62+3.81, d2_y)
    # Anode connects to drain/inductor junction
    elements.append(make_wire(20.32, 158, 20.32, 153))  # drain to diode level
    elements.append(make_wire(20.32, 153, d2_x-7.62+3.81, 153))  # to diode anode

    # Cathode → HV_90V output
    elements.append(make_wire(d2_x-7.62-3.81, 153, d2_x-7.62-3.81-2.54, 153))
    hv_out_x = d2_x - 7.62 - 3.81 - 2.54  # about 6.35
    elements.append(make_wire(hv_out_x, 153, hv_out_x, 155))

    # C_out (1µF/150V) from HV to GND
    cout_x = hv_out_x
    elements.append(make_symbol_instance("Device:C", "C_out", "1uF/150V", cout_x-5.08, 158, 0, 2,
                                          description="HV output cap"))
    elements.append(make_wire(cout_x, 155, cout_x, 153))
    elements.append(make_wire(cout_x-5.08, 154.19, cout_x-5.08, 153))
    elements.append(make_wire(cout_x-5.08, 153, cout_x, 153))
    elements.append(make_junction(cout_x, 153))
    elements.append(make_gnd(cout_x-5.08, 161.81))

    # HV_90V label
    elements.append(make_label("HV_90V", hv_out_x, 153, 180))

    # --- Q_HV Source → Rsc (0.33Ω) → GND ---
    source_x, source_y = 20.32, 180.08
    elements.append(make_symbol_instance("Device:R", "R_sc", "0.33R", 20.32, 190.5, 0, 2,
                                          description="Current sense resistor"))
    # Rsc pin1 at (20.32, 186.69), pin2 at (20.32, 194.31)
    elements.append(make_wire(source_x, source_y, 20.32, 186.69))
    elements.append(make_gnd(20.32, 194.31))

    # Ipk sense wire: junction at source/Rsc junction
    elements.append(make_wire(68.58, 190.5, 20.32, 190.5))
    elements.append(make_junction(20.32, 190.5))
    # Actually connect Ipk to the Rsc/Source junction point
    elements.append(make_wire(20.32, 186.69, 20.32, 190.5))

    # --- Feedback divider: HV_90V → R4a(330k) → R4b(330k) → FB_MID → R5(10k) → GND ---
    # Place vertically at x=78.74
    fb_x = 78.74

    # R4a at (fb_x, 161)
    elements.append(make_symbol_instance("Device:R", "R4a", "330k", fb_x, 161, 0, 2,
                                          description="Feedback divider top"))
    # R4a pin1 at (fb_x, 157.19), pin2 at (fb_x, 164.81)
    elements.append(make_wire(fb_x, 155, fb_x, 157.19))
    elements.append(make_label("HV_90V", fb_x, 155, 0))

    # R4b at (fb_x, 171)
    elements.append(make_symbol_instance("Device:R", "R4b", "330k", fb_x, 171, 0, 2,
                                          description="Feedback divider top 2"))
    # R4b pin1 at (fb_x, 167.19), pin2 at (fb_x, 174.81)
    elements.append(make_wire(fb_x, 164.81, fb_x, 167.19))

    # R5 at (fb_x, 191)
    elements.append(make_symbol_instance("Device:R", "R5", "10k", fb_x, 191, 0, 2,
                                          description="Feedback divider bottom"))
    # R5 pin1 at (fb_x, 187.19), pin2 at (fb_x, 194.81)
    elements.append(make_wire(fb_x, 174.81, fb_x, 185.42))
    elements.append(make_junction(fb_x, 185.42))
    elements.append(make_wire(fb_x, 185.42, fb_x, 187.19))
    elements.append(make_gnd(fb_x, 194.81))

    # --- BOOST_EN circuit: MMBTA42 (Q13) to switch VCC ---
    # Q13 at (90, 167)
    # Base at (87.46, 167), Emitter at (92.54, 172.08), Collector at (92.54, 161.92)
    q13_x, q13_y = 90, 167
    elements.append(make_symbol_instance("Nixie:MMBTA42", "Q13", "MMBTA42", q13_x, q13_y, 0, [1, 2, 3],
                                          footprint="Package_TO_SOT_SMD:SOT-23",
                                          description="Boost enable switch"))
    # Collector → VBAT_BOOST label
    elements.append(make_wire(92.54, 161.92, 92.54, 158))
    elements.append(make_label("VBAT", 92.54, 158, 0))

    # Emitter → VBAT_BOOST label (to MC34063 VCC)
    elements.append(make_wire(92.54, 172.08, 92.54, 175))
    elements.append(make_label("VBAT_BOOST", 92.54, 175, 0))

    # Base ← R_ben resistor ← BOOST_EN label
    rben_x, rben_y = 82.55, 167
    elements.append(make_symbol_instance("Device:R", "R_ben", "10k", rben_x, rben_y, 90, 2,
                                          description="Boost enable base resistor"))
    elements.append(make_wire(87.46, 167, rben_x+3.81, 167))
    elements.append(make_wire(rben_x-3.81, 167, 76.2, 167))
    elements.append(make_label("BOOST_EN", 76.2, 167, 0))

    return "\n".join(elements)


# ===========================================================================
# SECTION 2: PCF8563 RTC
# ===========================================================================

def build_rtc():
    """Build the PCF8563 RTC section."""
    elements = []

    # Section box and title
    elements.append(make_rectangle(110, 148, 200, 210))
    elements.append(make_text("RTC (PCF8563) + 32.768kHz Crystal", 112, 150))

    # U5 at (140, 170)
    # Left pins:
    #   Pin1 OSCI at (129.84, 164.92)
    #   Pin2 OSCO at (129.84, 167.46)
    #   Pin3 ~INT  at (129.84, 170)
    #   Pin4 VSS  at (129.84, 172.54)
    # Right pins:
    #   Pin5 SDA  at (150.16, 175.08)
    #   Pin6 SCL  at (150.16, 172.54)
    #   Pin7 CLKOUT at (150.16, 170)
    #   Pin8 VDD  at (150.16, 167.46)
    u5_x, u5_y = 140, 170
    elements.append(make_symbol_instance("Nixie:PCF8563", "U5", "PCF8563", u5_x, u5_y, 0, 8,
                                          footprint="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
                                          description="Real-time clock/calendar"))

    # --- Crystal Y1 between OSCI and OSCO ---
    # Y1 at (120, 166.19) horizontal
    y1_x, y1_y = 120, 166.19
    elements.append(make_symbol_instance("Device:Crystal", "Y1", "32.768kHz", y1_x, y1_y, 0, 2,
                                          description="32.768kHz RTC crystal"))
    # Crystal pin1 at (116.19, 166.19), pin2 at (123.81, 166.19)
    # OSCI at (129.84, 164.92) → wire to crystal pin2
    elements.append(make_wire(129.84, 164.92, 125, 164.92))
    elements.append(make_wire(125, 164.92, 125, 166.19))
    elements.append(make_wire(125, 166.19, 123.81, 166.19))

    # OSCO at (129.84, 167.46) → wire to crystal pin1
    elements.append(make_wire(129.84, 167.46, 115, 167.46))
    elements.append(make_wire(115, 167.46, 115, 166.19))
    elements.append(make_wire(115, 166.19, 116.19, 166.19))

    # --- Pin 4 (VSS) → GND ---
    elements.append(make_wire(129.84, 172.54, 125, 172.54))
    elements.append(make_gnd(125, 172.54))

    # --- Pin 8 (VDD) → +3.3V + C15 bypass ---
    elements.append(make_wire(150.16, 167.46, 157.48, 167.46))
    elements.append(make_33v(157.48, 162.56))
    elements.append(make_wire(157.48, 162.56, 157.48, 167.46))

    # C15 bypass near VDD
    elements.append(make_symbol_instance("Device:C", "C15", "100nF", 160.02, 170, 0, 2,
                                          description="RTC bypass cap"))
    # C15 pin1 at (160.02, 166.19), pin2 at (160.02, 173.81)
    elements.append(make_wire(157.48, 167.46, 160.02, 167.46))
    elements.append(make_junction(157.48, 167.46))
    elements.append(make_wire(160.02, 166.19, 160.02, 167.46))
    elements.append(make_gnd(160.02, 173.81))

    # --- Pin 5 (SDA) → R7 pull-up → I2C_SDA label ---
    sda_x, sda_y = 150.16, 175.08
    elements.append(make_wire(sda_x, sda_y, 165.1, sda_y))
    elements.append(make_label("I2C_SDA", 165.1, sda_y, 0))

    # R7 (4.7k SDA pull-up) vertical at (165.1, 165)
    elements.append(make_symbol_instance("Device:R", "R7", "4.7k", 165.1, 165, 0, 2,
                                          description="I2C SDA pull-up"))
    # R7 pin1 at (165.1, 161.19), pin2 at (165.1, 168.81)
    elements.append(make_wire(165.1, 175.08, 165.1, 168.81))
    elements.append(make_33v(165.1, 157.48))
    elements.append(make_wire(165.1, 157.48, 165.1, 161.19))

    # --- Pin 6 (SCL) → R6 pull-up → I2C_SCL label ---
    scl_x, scl_y = 150.16, 172.54
    elements.append(make_wire(scl_x, scl_y, 172.72, scl_y))
    elements.append(make_label("I2C_SCL", 172.72, scl_y, 0))

    # R6 (4.7k SCL pull-up) vertical at (172.72, 165)
    elements.append(make_symbol_instance("Device:R", "R6", "4.7k", 172.72, 165, 0, 2,
                                          description="I2C SCL pull-up"))
    elements.append(make_wire(172.72, 172.54, 172.72, 168.81))
    elements.append(make_33v(172.72, 157.48))
    elements.append(make_wire(172.72, 157.48, 172.72, 161.19))

    # --- Pin 3 (~INT) → R8 pull-up → RTC_INT label ---
    int_x, int_y = 129.84, 170
    elements.append(make_wire(int_x, int_y, 120, 170))
    elements.append(make_label("RTC_INT", 115, 170, 0))
    elements.append(make_wire(120, 170, 115, 170))

    # R8 (10k INT pull-up) vertical at (120, 162)
    elements.append(make_symbol_instance("Device:R", "R8", "10k", 120, 162, 0, 2,
                                          description="RTC INT pull-up"))
    elements.append(make_wire(120, 170, 120, 165.81))
    elements.append(make_junction(120, 170))
    elements.append(make_33v(120, 155.65))
    elements.append(make_wire(120, 155.65, 120, 158.19))

    # --- Pin 7 (CLKOUT) → label ---
    clk_x, clk_y = 150.16, 170
    elements.append(make_wire(clk_x, clk_y, 157.48, 170))
    elements.append(make_label("CLKOUT", 157.48, 170, 0))

    return "\n".join(elements)


# ===========================================================================
# SECTION 3: 12× NEON DISPLAY CHANNELS
# ===========================================================================

def build_neon_display():
    """Build 12 neon lamp channels with MMBTA42 drivers."""
    elements = []

    # Section box and title
    elements.append(make_rectangle(10, 220, 280, 370))
    elements.append(make_text("12x IN-3 Neon Display with MMBTA42 Drivers", 12, 222))

    # GPIO assignments
    gpio_map = {
        1: "PA0", 2: "PA1", 3: "PA2", 4: "PA3",
        5: "PA4", 6: "PA5", 7: "PA6", 8: "PA7",
        9: "PA8", 10: "PA11", 11: "PA12", 12: "PA15"
    }

    # 3 rows × 4 columns
    # Starting position
    base_x = 30
    base_y = 240
    col_spacing = 60
    row_spacing = 43

    for idx in range(1, 13):
        row = (idx - 1) // 4
        col = (idx - 1) % 4
        cx = base_x + col * col_spacing
        cy = base_y + row * row_spacing
        gpio = gpio_map[idx]

        # Each channel layout (vertical, top to bottom):
        # HV_90V label at top
        # R_lim (68k) resistor
        # NE (neon lamp)
        # Q (MMBTA42) collector-emitter
        # GND at bottom
        # R_base (47k) to GPIO label on left

        # R_lim at (cx, cy)
        r_lim_ref = f"R{20+idx}"
        elements.append(make_symbol_instance("Device:R", r_lim_ref, "68k", cx, cy, 0, 2,
                                              description=f"Current limiting resistor NE{idx}"))
        # R pin1 at (cx, cy-3.81), pin2 at (cx, cy+3.81)
        # HV_90V at top
        elements.append(make_wire(cx, cy-3.81, cx, cy-6.35))
        elements.append(make_label("HV_90V", cx, cy-6.35, 90))

        # Neon lamp at (cx, cy+12)
        ne_ref = f"NE{idx}"
        ne_y = cy + 12.7
        elements.append(make_symbol_instance("Nixie:NeonLamp", ne_ref, "IN-3", cx, ne_y, 0, 2,
                                              description=f"Neon indicator lamp {idx}"))
        # NE pin1 (A) at (cx, ne_y-5.08), pin2 (K) at (cx, ne_y+5.08)
        elements.append(make_wire(cx, cy+3.81, cx, ne_y-5.08))

        # MMBTA42 at (cx, cy+25.4)
        q_ref = f"Q{idx}"
        q_y = cy + 25.4
        elements.append(make_symbol_instance("Nixie:MMBTA42", q_ref, "MMBTA42", cx, q_y, 0, [1, 2, 3],
                                              footprint="Package_TO_SOT_SMD:SOT-23",
                                              description=f"HV NPN switch for NE{idx}"))
        # Q pin1 (B) at (cx-2.54, q_y)
        # Q pin2 (E) at (cx+2.54, q_y+5.08)
        # Q pin3 (C) at (cx+2.54, q_y-5.08)
        # NE cathode to Q collector
        elements.append(make_wire(cx, ne_y+5.08, cx+2.54, ne_y+5.08))
        elements.append(make_wire(cx+2.54, ne_y+5.08, cx+2.54, q_y-5.08))

        # Q emitter to GND
        elements.append(make_gnd(cx+2.54, q_y+5.08))

        # Q base ← R_base (47k) ← GPIO label
        rb_ref = f"R{40+idx}"
        rb_x = cx - 10.16
        elements.append(make_symbol_instance("Device:R", rb_ref, "47k", rb_x, q_y, 90, 2,
                                              description=f"Base resistor Q{idx}"))
        # R rotated 90: pin1 at (rb_x-3.81, q_y), pin2 at (rb_x+3.81, q_y)
        elements.append(make_wire(rb_x+3.81, q_y, cx-2.54, q_y))

        # GPIO label at R_base pin1
        elements.append(make_wire(rb_x-3.81, q_y, rb_x-6.35, q_y))
        elements.append(make_label(gpio, rb_x-6.35, q_y, 0))

    return "\n".join(elements)


# ===========================================================================
# SECTION 4: MCU NET LABELS (connect to existing STM32)
# ===========================================================================

def build_mcu_labels():
    """Add net labels at MCU pin endpoints for new connections."""
    elements = []

    # MCU is at (163.83, 116.84)
    mcu_x, mcu_y = 163.83, 116.84

    # Right-side pins exit at x = mcu_x + 15.24 = 179.07
    # Pin positions are: mcu_y + pin_offset
    # From the lib_symbol definition:
    #   PA0:  15.24, 20.32  → pin exits right at (179.07, mcu_y-20.32) = (179.07, 96.52)
    #   PA1:  15.24, 17.78  → (179.07, 99.06)
    #   PA2:  15.24, 15.24  → (179.07, 101.6)
    #   PA3:  15.24, 12.7   → (179.07, 104.14)
    #   PA4:  15.24, 10.16  → (179.07, 106.68)
    #   PA5:  15.24, 7.62   → (179.07, 109.22)
    #   PA6:  15.24, 5.08   → (179.07, 111.76)
    #   PA7:  15.24, 2.54   → (179.07, 114.3)
    #   PA8:  15.24, 0      → (179.07, 116.84)
    #   PA9:  15.24, -2.54  → (179.07, 119.38)
    #   PA10: 15.24, -5.08  → (179.07, 121.92)
    #   PA11: 15.24, -7.62  → (179.07, 124.46)
    #   PA12: 15.24, -10.16 → (179.07, 127)
    #   PA15: 15.24, -17.78 → (179.07, 134.62)

    # Left-side pins exit at x = mcu_x - 15.24 = 148.59
    #   PB0:  -15.24, 2.54  → (148.59, 114.3)   ... wait, that's wrong
    # Actually in the symbol def, the pin offset is relative to center of symbol.
    # Pin position in symbol: (at -15.24 2.54 0) means the pin endpoint is at symbol_x + (-15.24) = 148.59
    # and symbol_y + (-2.54) = ... no, wait. KiCad inverts Y. Let me recalculate.
    #
    # Actually in KiCad schematic, symbol (at 163.83 116.84 0) means center.
    # Pin (at -15.24 2.54 0) in the lib means: pin stub is at dx=-15.24, dy=2.54 from center.
    # In schematic coords: x = 163.83 + (-15.24) = 148.59, y = 116.84 + (-2.54) = 114.3
    # Wait, KiCad schematic Y increases downward. But in lib_symbols, pin positions use
    # standard math Y (up = positive). When placed on schematic:
    #   schematic_x = symbol_x + pin_dx
    #   schematic_y = symbol_y - pin_dy  (inverted Y)
    #
    # So for PB0: pin at (-15.24, 2.54) → schematic (163.83-15.24, 116.84-2.54) = (148.59, 114.3)
    # For PA0: pin at (15.24, 20.32) → schematic (163.83+15.24, 116.84-20.32) = (179.07, 96.52)

    right_pin_x = 179.07
    left_pin_x = 148.59

    # Right side GPIO labels (wires extend a bit then label)
    right_pins = [
        ("PA0",  mcu_y - 20.32),   # 96.52
        ("PA1",  mcu_y - 17.78),   # 99.06
        ("PA2",  mcu_y - 15.24),   # 101.6
        ("PA3",  mcu_y - 12.7),    # 104.14
        ("PA4",  mcu_y - 10.16),   # 106.68
        ("PA5",  mcu_y - 7.62),    # 109.22
        ("PA6",  mcu_y - 5.08),    # 111.76
        ("PA7",  mcu_y - 2.54),    # 114.3
        ("PA8",  mcu_y - 0),       # 116.84
        ("I2C_SCL", mcu_y + 2.54), # 119.38  (PA9)
        ("I2C_SDA", mcu_y + 5.08), # 121.92  (PA10)
        ("PA11", mcu_y + 7.62),    # 124.46
        ("PA12", mcu_y + 10.16),   # 127
        ("PA15", mcu_y + 17.78),   # 134.62
    ]

    for label_name, pin_y in right_pins:
        # Add short wire stub and label
        elements.append(make_wire(right_pin_x, pin_y, right_pin_x + 7.62, pin_y))
        elements.append(make_label(label_name, right_pin_x + 7.62, pin_y, 0))

    # Left side pins
    left_pins = [
        ("RTC_INT", mcu_y - 2.54),   # 114.3  (PB0)
        ("CLKOUT",  mcu_y - 0),       # 116.84 (PB1)
        ("BOOST_EN", mcu_y + 2.54),   # 119.38 (PB3)
    ]

    for label_name, pin_y in left_pins:
        elements.append(make_wire(left_pin_x, pin_y, left_pin_x - 7.62, pin_y))
        elements.append(make_label(label_name, left_pin_x - 10.16, pin_y, 0))

    # Also add VBAT label at the battery output point
    # Connect existing VBAT net — the battery positive terminal should have this label
    # We'll need to figure out where the battery is connected. Let's add a VBAT label
    # near the existing charging circuit output.

    return "\n".join(elements)


# ===========================================================================
# MAIN: Read, modify, write
# ===========================================================================

def main():
    print("Reading schematic file...")
    with open(SCHEMATIC_FILE, 'r') as f:
        content = f.read()

    lines = content.split('\n')
    total_lines = len(lines)
    print(f"Total lines: {total_lines}")

    # Find the end of lib_symbols section
    # The lib_symbols section ends with a closing paren at the same indent level
    # We know it's at line 2815 (0-indexed: 2814) which is "\t)"
    lib_symbols_end = None
    for i in range(len(lines)):
        if lines[i].strip() == ')' and i > 100:
            # Check if the previous non-empty line ends a symbol definition
            # The lib_symbols closing `)` is at the first `)` after all symbols at indent level 1
            pass

    # More reliable: find the exact line "\t)" that closes (lib_symbols
    # We know from inspection it's line 2815 (1-indexed), which is index 2814
    # Let's verify
    for i in range(2810, 2820):
        if lines[i] == '\t)':
            lib_symbols_end = i
            break

    if lib_symbols_end is None:
        # Fallback: search for it
        depth = 0
        in_lib = False
        for i, line in enumerate(lines):
            if '(lib_symbols' in line:
                in_lib = True
                depth = 1
                continue
            if in_lib:
                depth += line.count('(') - line.count(')')
                if depth <= 0:
                    lib_symbols_end = i
                    break

    print(f"lib_symbols section ends at line {lib_symbols_end + 1}")

    # Find sheet_instances
    sheet_instances_line = None
    for i in range(len(lines)):
        if '(sheet_instances' in lines[i]:
            sheet_instances_line = i
            break

    print(f"sheet_instances at line {sheet_instances_line + 1}")

    # Build all new content
    print("Building lib_symbol definitions...")
    new_lib_symbols = make_lib_symbols()

    print("Building HV boost converter...")
    boost_content = build_boost_converter()

    print("Building RTC section...")
    rtc_content = build_rtc()

    print("Building neon display section...")
    neon_content = build_neon_display()

    print("Building MCU labels...")
    mcu_labels = build_mcu_labels()

    # Insert lib_symbols before the closing of lib_symbols section
    # Insert before line at lib_symbols_end (the "\t)" line)
    new_lines = []
    new_lines.extend(lines[:lib_symbols_end])
    new_lines.append(new_lib_symbols)
    new_lines.extend(lines[lib_symbols_end:sheet_instances_line])
    # Insert schematic elements before sheet_instances
    new_lines.append(boost_content)
    new_lines.append(rtc_content)
    new_lines.append(neon_content)
    new_lines.append(mcu_labels)
    new_lines.extend(lines[sheet_instances_line:])

    # Write output
    output = '\n'.join(new_lines)
    print(f"Writing modified schematic ({len(output)} bytes)...")
    with open(SCHEMATIC_FILE, 'w') as f:
        f.write(output)

    print("Done! Schematic updated successfully.")
    print(f"New file size: {len(output)} bytes (was {len(content)} bytes)")


if __name__ == "__main__":
    main()
