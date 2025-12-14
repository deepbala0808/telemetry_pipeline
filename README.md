 # Level 1 Core Firmware Task - Telemetry Pipeline

## Overview
This project implements a simulated sensor telemetry pipeline as per the Level 1 requirements. It consists of a C-based firmware transmitter that generates synthetic sensor data (Accelerometer, Gyroscope, Altitude, Temperature) and transmits it via a UART serial interface. A corresponding Python script acts as the receiver to validate the checksum, parse, and log the data into a .csv file.

## Deliverables
* `telemetry_tx.c`: Firmware source code for data generation and transmission.
* `uart_rx.py`: Python receiver script for checksum validation and CSV logging.
* `telemetry_log.csv`: Sample output log generated during testing.
* `README.md`: Project documentation.

## Prerequisites
To run this simulation on Linux (or WSL), you need the following tools:
* **GCC** (for compiling C code)
* **Python 3** (with `pyserial` library)
* **socat** (to create virtual serial ports)

## Assumptions and Simplifications
* [cite_start]**Magnetometer Data Omission:** The assignment instructions listed magnetometer ("mag") data in the "Sensor Data Generation" . However, the required UART Telemetry Frame Format (`$L1...`) did not include placeholders for magnetometer.
* **Hardware Simulation:** As physical hardware was not available, the `socat` utility was used to emulate the UART serial connection. This simulates the logical byte-stream of a UART interface but simplifies physical layer constraints (like voltage noise or baud rate mismatches) that would exist in a real circuit.
* **Timing Mechanism:** The firmware uses the standard C `usleep()` function to achieve the 20Hz (50ms) transmission rate. In a real embedded System context, this would typically be implemented using  hardware timers for hard real-time guarantees, rather than a software delay.
* [cite_start]**Sensor Physics:** Sensor data is generated using `sin`/`cos` functions and random noise generation. This is a functional simplification of real MEMS sensor behavior, which would otherwise require complex calibration for bias, scale factor, and temperature drift.