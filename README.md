# 以太网台架仪器连接与采集 | Ethernet Bench Instruments

[中文](#中文) · [English](#english)

## 中文

用一台电脑通过以太网分别访问 Keysight E36312A 三路电源和 Rohde & Schwarz RTC1002 示波器。两台仪器使用同一种传输方式：TCP 5025 上的 ASCII SCPI 命令，文本命令以 LF 结尾。Python 标准库 `socket` 或 PowerShell 的 .NET `TcpClient` 都可以直接使用这个接口。

```mermaid
flowchart LR
  PC["测试电脑"] -->|Ethernet / SCPI| PSU["E36312A 电源"]
  PC -->|Ethernet / SCPI| SCOPE["RTC1002 示波器"]
  PSU -->|供电线| PCB["被测板"]
  SCOPE -->|探头| PCB
```

电源曾用电脑网口直连，示波器使用已登记的静态地址。逐台直连即可复测。若电脑只有一个网口且需要同时接两台，可以通过独立交换机把三者接入同一局域网。

### 连接与排查

1. 确认仪器已开机、网线链路正常，并检查电脑有线网卡和仪器的 IPv4 配置。项目中使用过 `169.254.x.x/16` 本地链路地址。
2. 电源优先解析其 `.local` 主机名，或从电源面板读取当前 LAN IPv4。电源地址在重新接线后曾变化。示波器则到面板核对登记的静态 IP 和掩码。
3. 对每台仪器单独检查 TCP 5025，然后发 `*IDN?`，核对型号与预期设备。将网口连通、TCP 端口可达、SCPI 身份核验分别记录。若端口可达但查询无响应，复核 LF 终止符、超时及是否有其他客户端占用。
4. 确认身份后再查询电源状态、设定与源端回读，或读取示波器的采集状态。对 PCB 的供电线、探头和地夹仍需现场核对。

<a name="scpi-identity-check"></a>

#### 只读身份查询

保存为 `identify.py`，用 `python identify.py <hostname-or-IP>` 对每台仪器运行一次。需要 Python 3，仅发送 `*IDN?`。

```python
import socket
import sys


def identify(host):
    with socket.create_connection((host, 5025), timeout=2) as connection:
        connection.sendall(b"*IDN?\n")
        with connection.makefile("rb") as response_stream:
            response = response_stream.readline(4097)
    if len(response) > 4096 or not response.endswith(b"\n"):
        raise ValueError("Expected a complete line of at most 4096 bytes")
    return response.decode("ascii").strip()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python identify.py <hostname-or-IP>")
    print(identify(sys.argv[1]))
```

### 电源回读与示波器采集

| 仪器 | 记录什么 |
| --- | --- |
| Keysight E36312A | 用 `OUTP? (@1:3)` 读输出状态，用 `VOLT? (@2)` 和 `CURR? (@2)` 读 CH2 设定电压及限流，用 `MEAS:VOLT? (@2)` 和 `MEAS:CURR? (@2)` 读源端电压及电流。单独记录板端测点实测电压。 |
| R&S RTC1002 | 记录通道、探头倍率、耦合、时基、触发、采集状态、时间戳，以及原始波形与 PNG 截图。按设备的响应格式读取完整二进制数据。对冻结记录标明采集时间，对无效测量值标明原因。 |

采集逻辑 PWM 时，记录两个通道各自对应的测试点。普通接地探头的地夹只接已确认的接地参考点。电源设定、限流、保护与输出启停按当轮测试方案执行。

### 现场记录

- 电源直连后曾成功返回身份。在一次只读检查中，也回读了三路输出状态和 CH2 的设定值。后续复查时，旧 IP 超时，按主机名取得新地址后成功读回身份。
- 示波器此前成功返回身份和测量值，读出 6,000 点波形并保存 PNG。后来一次只读复查中，示波器在登记地址连接超时，电源身份查询成功。
- 把供电状态、测点、采集时间和波形归入同一次测试记录，便于复盘板卡调试。PWM 频率、极性和死区是否通过，仍需根据该轮有效采集和验收阈值判断。

仪器参考：[Keysight E36300 系列用户手册](https://www.keysight.com/pl/en/assets/9018-04576/user-manuals/9018-04576.pdf#page=46) · [R&S RTC1000 用户手册](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/pdm/cl_manuals/user_manual/1335_7352_01/RTC_UserManual_en_08.pdf#page=162)。

## English

Use one computer to access a Keysight E36312A three-output power supply and a Rohde & Schwarz RTC1002 oscilloscope over Ethernet. Both instruments in this setup accept ASCII SCPI commands on TCP port 5025, with each text command terminated by a line feed (LF). You can connect using Python's standard `socket` module or PowerShell's .NET `TcpClient`.

```mermaid
flowchart LR
  PC["Test computer"] -->|Ethernet / SCPI| PSU["E36312A power supply"]
  PC -->|Ethernet / SCPI| SCOPE["RTC1002 oscilloscope"]
  PSU -->|Power leads| PCB["Board under test"]
  SCOPE -->|Probes| PCB
```

The power supply was connected directly to the computer's Ethernet port. The oscilloscope used a known static IP address. To repeat the setup, you can connect to each instrument in turn. If the computer has one Ethernet port and needs to reach both instruments at once, connect all three to the same LAN through a dedicated switch.

### Connection and troubleshooting

1. Confirm the instrument is powered on and the Ethernet link is active. Check the IPv4 settings on the computer's wired adapter and the instrument. This setup used `169.254.x.x/16` link-local addresses.
2. For the power supply, resolve its `.local` hostname or read its current LAN IPv4 address from the front panel. Its address changed after reconnecting. For the oscilloscope, check the configured static address and subnet mask on its front panel.
3. Check TCP port 5025 for each instrument, then send `*IDN?` and verify that the response identifies the expected model. Record link status, TCP reachability, and SCPI identity separately. If the port is reachable but the query gets no reply, check the LF terminator, timeout, and whether another client is using the connection.
4. Once you verify the instrument's identity, query the power supply output states, settings, and readbacks, or check the oscilloscope acquisition state. Verify the power leads, probes, and ground clips at the bench.

#### Read-only identity check

Save the [shared Python example](#scpi-identity-check) as `identify.py`. Run `python identify.py <hostname-or-IP>` for each instrument. The example requires Python 3 and only sends `*IDN?`.

### Power-supply readback and oscilloscope capture

| Instrument | What to record |
| --- | --- |
| Keysight E36312A | Use `OUTP? (@1:3)` to read the output states, `VOLT? (@2)` and `CURR? (@2)` to read the CH2 voltage setpoint and current limit, and `MEAS:VOLT? (@2)` and `MEAS:CURR? (@2)` to read voltage and current at the supply. Record separately the voltages measured at the board's test points. |
| R&S RTC1002 | Record the channel, probe attenuation, coupling, timebase, trigger, acquisition state, and timestamp. Save the raw waveform and a PNG screenshot. Read the complete binary response according to the instrument's response format. For a stopped acquisition, record when the waveform was captured. Flag invalid readings and explain why. |

When capturing logic-level PWM, record which test point each channel probes. Attach ground clips on standard ground-referenced probes only to a confirmed ground reference. Follow the test plan for supply settings, current limits, protection, and output switching.

### Bench observations

- The power supply returned its identity over a direct Ethernet connection. During one read-only check, it also returned all three output states and the CH2 settings. A later check at the old IP address timed out. Resolving the hostname again recovered the connection and confirmed the supply's identity.
- The oscilloscope previously returned its identity and measurement values, and a 6,000-point waveform and PNG screenshot were saved. On a later read-only check, the oscilloscope timed out at its recorded address while the power supply returned its identity.
- Keep the supply state, test-point assignments, acquisition time, and waveform together for each run. Evaluate PWM frequency, polarity, and dead time against the acceptance criteria using a valid capture from that run.

Instrument manuals [Keysight E36300 Series User's Guide](https://www.keysight.com/pl/en/assets/9018-04576/user-manuals/9018-04576.pdf#page=46) · [R&S RTC1000 User Manual](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/pdm/cl_manuals/user_manual/1335_7352_01/RTC_UserManual_en_08.pdf#page=162).
