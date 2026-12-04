# Instrument family reference

Use the exact model, installed options, and firmware to choose the command set. Coverage here means the vendor documents a LAN remote-control path for the listed family. Confirm the actual unit's interfaces and settings before connecting.

| Category | Family | LAN connection and command starting point | Evidence |
| --- | --- | --- | --- |
| Oscilloscope | Rohde & Schwarz RTC1000, including RTC1002 | Raw SCPI socket, default TCP 5025 with LF. Check the configured port on the front panel. [User manual](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/pdm/cl_manuals/user_manual/1335_7352_01/RTC_UserManual_en_08.pdf#page=162) | RTC1002 bench-verified for identity, waveform, and screenshot |
| Oscilloscope | Keysight InfiniiVision HD3 | Follow the LAN remote-control setup in the model guide. Read the waveform preamble and scaling for the chosen transfer mode. [Programmer's guide](https://www.keysight.com/gb/en/assets/9924-01795/programming-guides/InfiniiVision-HD3-Series-Oscilloscopes-Programmers-Guide.pdf) | Vendor documentation |
| Oscilloscope | Tektronix 4/5/6 Series MSO | Check LAN and remote-control settings, then select the manual for the model and firmware. Check waveform transfer settings and scaling before reading data. [Programmer manual](https://www.tek.com/en/manual/oscilloscope/4-5-6-series-mso-5-series-mso-mixed-signal-oscilloscope-077130513) | Vendor documentation |
| Oscilloscope | RIGOL DHO800/DHO900 | Add the LAN instrument in a VISA client using the documented resource. Select the waveform source and check the transfer mode and format. [Programming guide](https://download.rigol.com/en/Manual/Digital%20Oscilloscope/DHO900/DHO800900_ProgrammingGuide_EN.pdf) | Vendor documentation |
| Digital multimeter | Keysight Truevolt 34460A/34461A/34465A/34470A | Confirm LAN availability on the unit and use a documented LAN resource. Verify function, range, and trigger before starting a new reading. [Operating and service guide](https://www.keysight.com/pk/en/assets/9018-03876/service-manuals/9018-03876.pdf) | Vendor documentation |
| Digital multimeter | Keithley DMM6500 | The manual lists VXI-11, Telnet, and a raw socket on TCP 5025. Confirm the active command language before sending SCPI measurement commands. [Reference manual](https://www.tek.com/en/tektronix-and-keithley-digital-multimeter/dmm6500-manual/model-dmm6500-6-1-2-digit-multimeter-3) | Vendor documentation |
| Digital multimeter | RIGOL DM858 Series | Use the documented LAN connection and SCPI commands. Check whether the query configures and initiates a measurement or retrieves a prior result. [Programming guide](https://download.rigol.com/en/Manual/Digital%20Multimeters/DM858/DM858_ProgrammingGuide_EN.pdf) | Vendor documentation |
| Power supply | Keysight E36300 Series, including E36312A | Use the model's documented LAN interface. The E36312A bench setup used raw TCP 5025 with LF. [User's guide](https://www.keysight.com/pl/en/assets/9018-04576/user-manuals/9018-04576.pdf#page=46) · [Programming guide](https://www.keysight.com/ba/en/assets/9018-04577/programming-guides/9018-04577.pdf) | E36312A bench-verified for identity and readback |
| Power supply | Rohde & Schwarz NGP800 | Check LAN and remote-control configuration. Use the documented channel selection and output queries. [Getting started guide](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/pdm/cl_manuals/getting_started/5601_5603_01/NGP800_Getting_Started_en_13.pdf#page=27) | Vendor documentation |
| Power supply | SIGLENT SPD4000X | Use the LAN programming setup for the unit and verify channel numbering before making queries. [User and programming guides](https://siglentna.com/resources/documents/dc-power-supplies/) | Vendor documentation |

## Verified E36312A readback

| Query | Result |
| --- | --- |
| `OUTP? (@1:3)` | Output enable state for all three channels |
| `VOLT? (@2)` / `CURR? (@2)` | Channel 2 voltage setpoint and current limit |
| `MEAS:VOLT? (@2)` / `MEAS:CURR? (@2)` | Channel 2 measured supply-side voltage and current |

See the [bench walkthrough](../README.md) for the original E36312A and RTC1002 setup and observations.
