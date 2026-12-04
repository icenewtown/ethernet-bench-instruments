---
name: ethernet-bench-instruments
description: >-
  Connect, identify, and troubleshoot Ethernet bench oscilloscopes, digital
  multimeters (DMMs), and programmable DC power supplies. Use for SCPI or VISA
  setup, direct LAN connections, address changes, instrument timeouts, supply
  readback, DMM measurements, and scope waveform or screenshot capture.
---

# Ethernet Bench Instruments

## Connect and identify

1. Establish the exact model, installed interfaces, endpoint, and requested operation. Use the instrument panel or current bench record for addressing. Re-resolve the configured hostname if an old address fails after reconnection.
2. From a host on the bench network, verify the wired link and IPv4 settings. Open the [instrument family reference](references/instrument-families.md) for the vendor documentation. Select the transport, resource string or port, terminator, and command language supported by the actual unit.
3. Verify identity before sending model-specific commands. For a raw TCP SCPI socket with LF termination, run `python scripts/scpi_identify.py <host> --port <port>` from the skill directory. The helper sends only `*IDN?`. For a VISA instrument resource, use a VISA client and the documented resource string. If a check fails, identify the failing stage: link, addressing, transport, response, or identity mismatch. If the execution host lacks bench LAN access, identify the check to run on the bench computer.

## Operate the instrument

| Task | Procedure |
| --- | --- |
| Power supply | Start by querying output state, setpoints, current limits, and measured voltage/current for the requested channels. Record supply readbacks and board measurements separately. Verify the requested channel, wiring, and limits before a test-plan change to output or protection. |
| DMM | Confirm the function, terminals, and range before acquiring. For an existing reading, use the documented fetch or buffer command when supported. For a new reading, check whether the command changes function or starts a trigger. Record units, range, and trigger or aperture settings when relevant. |
| Oscilloscope | Confirm probe locations and reference points at the bench. Record probe attenuation, coupling, timebase, trigger, and acquisition state. Use the model's documented waveform and screenshot commands. For a definite-length binary block, read the header and declared payload length, then handle the documented terminator. Save the raw waveform with its scaling metadata, timestamp, and any screenshot. Mark frozen captures and invalid readings. |

## Report results

Record model, endpoint and transport, timestamp with time zone, command or operation, result, and evidence files. Mark unverified wiring, measurements or timing values that were unavailable, and where any failure occurred. For PWM frequency, polarity, or dead-time checks, use a valid capture and the test plan's acceptance criteria.
