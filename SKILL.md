---
name: ethernet-bench-instruments
description: Connect and troubleshoot Ethernet-enabled benchtop power supplies and oscilloscopes using SCPI over TCP. Use for direct LAN connections, changing instrument addresses, identity checks, read-only power-supply verification, and waveform or screenshot capture, especially with the Keysight E36312A and Rohde & Schwarz RTC1002.
---

# Ethernet Bench Instruments

## Establish the connection

1. Identify each instrument and check the wired link and current IPv4 configuration. Use the address shown on the front panel or a known hostname. If a previously working power-supply address stops responding after reconnection, resolve its configured hostname again.
2. Confirm the model's SCPI transport, port, and command terminator in the instrument manual. For the E36312A and RTC1002 setup described in [README.md](README.md), use raw TCP port 5025 and terminate ASCII commands with LF.
3. Check each instrument independently. Connect to the configured endpoint, send `*IDN?`, and compare the response with the expected make and model. If it fails, report the first failing step: wired link, address resolution or subnet, TCP connection, or SCPI response. Confirm the instrument identity before proceeding.

## Read back the supply

1. Start with read-only queries. On the E36312A, read output states with `OUTP? (@1:3)`. For channel 2, read the set voltage and current limit with `VOLT? (@2)` and `CURR? (@2)`, and the measured output with `MEAS:VOLT? (@2)` and `MEAS:CURR? (@2)`.
2. Report setpoints, source-side measurements, and measurements taken at the board as distinct values. Follow the user's test plan for any output or protection changes.

## Capture scope data

1. Confirm the probe locations and reference points with the person at the bench. Record each channel's probe factor and coupling, along with the timebase, trigger, and acquisition state.
2. Use the documented commands for the instrument and firmware. Read waveform and screenshot responses according to their transfer format. For a definite-length binary block, read the header and the declared number of payload bytes, then handle any terminator specified by the manual.
3. Save the raw waveform and any screenshot with the acquisition timestamp and settings. Label the record as live or frozen. Flag invalid measurement values and evaluate frequency, polarity, or dead time only when the relevant capture and acceptance criteria are available.

Report the actual query responses or capture results, where failures occurred, and which bench conditions still need confirmation.
