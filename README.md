# 🧪 ChemSafe-Sense

### Safe Laboratory-Scale Liquid Leak Detection & Real-Time Emergency Alert Prototype

ChemSafe-Sense is a laboratory safety prototype designed to detect liquid leaks from chemical containers, identify the likely chemical hazard, provide local and remote alerts, and maintain a real-time incident record.

The system combines **ESP32-based sensor hardware**, a **chemical hazard database**, **real-time telemetry**, **multi-channel emergency notifications**, and an **interactive laboratory dashboard** into a single safety-monitoring platform.

> ⚠️ **Safety Notice:** ChemSafe-Sense is an educational and engineering prototype. It must not be treated as a certified chemical safety system or as a replacement for laboratory containment, PPE, SDS procedures, emergency protocols, or professionally certified detection equipment.

---

# 🚀 Key Capabilities

* Real-time liquid leak detection
* Dual-technology sensing for different liquid types
* ESP32 microcontroller with FreeRTOS multitasking
* 200 Hz sensor sampling
* Local piezoelectric alarm
* OLED status display
* Wi-Fi telemetry
* MQTT communication
* REST API
* WebSocket live data streaming
* Real-time laboratory dashboard
* Chemical hazard lookup
* NFPA 704 hazard information
* Incident triage workflow
* Persistent SQLite database
* Automated audit logging
* Multi-channel emergency notifications
* Virtual laboratory simulator
* Wokwi-compatible circuit simulation
* Automated Python test suite

---

# 🏗️ System Architecture

```text
                    ┌──────────────────────────┐
                    │     Laboratory Setup     │
                    │                          │
                    │ Chemical Containers      │
                    │ Secondary Containment    │
                    └────────────┬─────────────┘
                                 │
                         Liquid Leak Event
                                 │
                ┌────────────────▼────────────────┐
                │          ESP32 Node             │
                │                                 │
                │  Conductive Sensors             │
                │  Optical Sensors                │
                │  Ultrasonic Sensor              │
                │  OLED Display                   │
                │  Piezo Alarm                   │
                └───────────────┬─────────────────┘
                                │
                       Wi-Fi / MQTT
                                │
                ┌───────────────▼─────────────────┐
                │        FastAPI Backend           │
                │                                 │
                │ REST API                        │
                │ WebSockets                      │
                │ Database                        │
                │ Alert Dispatcher                │
                └───────┬───────────────┬─────────┘
                        │               │
             ┌──────────▼──────┐  ┌────▼────────────┐
             │ Web Dashboard    │  │ Alert Channels  │
             │                  │  │                │
             │ Live Telemetry   │  │ Email          │
             │ Chemical SDS     │  │ Webhooks       │
             │ Incident Triage  │  │ Telegram       │
             │ Lab Matrix       │  │ SMS            │
             └──────────────────┘  └─────────────────┘
```

---

# 🔬 Detection Technologies

ChemSafe-Sense uses two complementary sensing approaches.

## 1. Conductive Liquid Detection

A gold-plated conductive grid is used to detect liquids capable of producing measurable electrical conductivity.

This approach is particularly useful for:

* Polar liquids
* Ionic solutions
* Aqueous chemical solutions

Examples represented in the prototype chemical matrix include:

* H₂SO₄
* HCl
* HNO₃
* NaOH
* H₂O₂

---

## 2. Optical Detection

An optical refraction/prism-based sensor is used as a complementary technology for liquids that may not provide a strong conductive signal.

This is particularly relevant to:

* Organic solvents
* Hydrocarbon-containing liquids
* Non-polar or weakly conductive liquids

Examples include:

* Acetone
* Toluene

Using both technologies reduces reliance on a single physical detection principle.

---

# 🧠 ESP32 Firmware

The ESP32 firmware is designed around **FreeRTOS multitasking**.

## Core 0 — Real-Time Sensor Tasks

Core 0 handles time-sensitive operations including:

* Sensor sampling
* Leak detection
* Filtering
* Ultrasonic timing
* Alarm generation
* Multi-frequency PWM buzzer control

Sensor sampling is configured at:

```text
200 Hz
```

---

## Core 1 — Communication & Interface

Core 1 manages higher-level operations including:

* Wi-Fi
* MQTT telemetry
* JSON serialization
* OLED display updates
* Communication with the backend

Separating time-sensitive sensor work from network and display operations helps keep the detection loop responsive.

---

# 📁 Firmware Files

```text
esp32_firmware.ino
```

Main FreeRTOS firmware.

```text
config.h
```

Contains:

* Hardware pin definitions
* Calibration settings
* Thresholds
* Configuration parameters

```text
sensors.cpp
```

Contains sensor-related functionality including:

* Sampling
* Filtering
* Debouncing
* Ultrasonic distance measurement
* Detection logic

```text
diagram.json
```

Wokwi-compatible circuit configuration.

---

# 🧪 Chemical Safety Matrix

The chemical database is implemented in:

```text
chemical_matrix.py
```

The prototype database includes representative laboratory chemicals such as:

| Chemical          | Formula / Description | Example Hazard Data |
| ----------------- | --------------------- | ------------------- |
| Sulfuric acid     | H₂SO₄                 | NFPA information    |
| Hydrochloric acid | HCl                   | NFPA information    |
| Nitric acid       | HNO₃                  | NFPA information    |
| Sodium hydroxide  | NaOH                  | NFPA information    |
| Acetone           | Organic solvent       | NFPA information    |
| Toluene           | Organic solvent       | NFPA information    |
| Hydrogen peroxide | H₂O₂                  | NFPA information    |

The database can associate chemicals with parameters such as:

* NFPA 704 ratings
* Dielectric properties
* Detection suitability
* Sensor response scores
* Compatibility information
* Neutralization guidance

---

# ⚠️ Chemical Safety

The chemical database is intended to support **hazard awareness and incident triage**.

It must not be interpreted as permission to handle chemicals without appropriate controls.

For an actual laboratory incident:

1. Follow the laboratory's emergency procedure.
2. Keep personnel away from the affected area when required.
3. Consult the chemical's current SDS.
4. Notify the responsible laboratory/safety personnel.
5. Use appropriate PPE and containment procedures.
6. Follow the facility's spill-response protocol.

ChemSafe-Sense should supplement—not replace—these procedures.

---

# 🌐 Backend

The backend is implemented using **FastAPI**.

Main file:

```text
app.py
```

The backend provides:

* REST endpoints
* WebSocket endpoints
* Static web application serving
* Telemetry processing
* Incident handling

---

# 📡 Real-Time Telemetry

Sensor information can be transmitted from ESP32 nodes to the backend.

Typical telemetry can include:

```text
Node ID
Timestamp
Sensor status
Leak status
Liquid detection confidence
Container information
Distance measurements
Alarm state
Chemical identification
```

The WebSocket layer allows the dashboard to update without repeatedly refreshing the page.

---

# 🚨 Alert Dispatcher

The notification system is implemented in:

```text
alert_dispatcher.py
```

The dispatcher supports multiple communication channels.

Potential channels include:

* WebSocket alerts
* Email / SMTP
* HTTP webhooks
* Microsoft Teams
* Slack
* Discord
* Telegram
* SMS

The architecture is designed so additional notification providers can be added without redesigning the sensor firmware.

---

# 🖥️ Interactive Laboratory Dashboard

The web dashboard is implemented using:

```text
index.html
app.js
```

The interface provides a visual representation of the laboratory monitoring system.

## Laboratory Workbench Matrix

The dashboard includes an interactive 2D representation of laboratory stations and monitored containers.

Users can identify:

* Active nodes
* Container status
* Leak events
* Warning states
* Emergency states

---

# 📈 Real-Time Telemetry Charts

The dashboard includes live telemetry visualization using Chart.js.

Graphs can display changing sensor values over time, allowing users to observe:

* Sensor activity
* Leak detection events
* Distance measurements
* Node status
* System response

---

# 🧾 Chemical SDS Viewer

The dashboard includes a chemical-information viewer for displaying relevant safety information from the configured chemical database.

Information can include:

* Chemical identity
* Formula
* Hazard classification
* NFPA information
* Detection characteristics
* Safety guidance

The displayed information should always be cross-checked against the current SDS for the actual chemical involved.

---

# 🚑 Incident Triage

When a potential leak is detected, the dashboard provides an incident workflow.

The triage interface can be used to record and review:

* Detection time
* Affected station
* Suspected chemical
* Sensor state
* Alarm state
* Incident status
* Response actions
* Compliance/audit information

This creates a structured record rather than relying solely on an alarm notification.

---

# 🔊 Browser Alarm System

The file:

```text
audio_alarm.js
```

uses the browser's **Web Audio API** to generate warning and emergency sounds procedurally.

No external audio files are required.

The system can generate:

* Warning beeps
* Emergency siren patterns
* Repeating alarm signals

This allows the dashboard to provide an audible indication when an incident occurs.

---

# 🧮 Virtual Laboratory Simulator

The file:

```text
simulator.py
```

provides a software simulation of laboratory hardware.

The simulator can model multiple laboratory stations without requiring physical ESP32 hardware.

This is useful for:

* Dashboard development
* Backend testing
* Demonstrations
* Alert testing
* Multi-node experiments
* Software validation

---

# 💾 Database

Persistent data is handled by:

```text
database.py
```

The prototype uses:

```text
SQLite
SQLAlchemy
```

The database can store information relating to:

* Sensor nodes
* Laboratory containers
* Telemetry
* Incidents
* Compliance records
* Audit logs

This allows important events to remain available after the dashboard is restarted.

---

# 🧪 Wokwi Simulation

The project includes:

```text
diagram.json
```

which provides a Wokwi-compatible representation of the prototype circuit.

This makes it possible to test the embedded system concept virtually before connecting physical hardware.

The simulation is useful for validating:

* ESP32 firmware behavior
* Sensor connections
* Display output
* Alarm behavior
* Basic communication workflows

---

# 📦 Project Structure

```text
ChemSafe-Sense/
│
├── esp32_firmware.ino
├── config.h
├── sensors.cpp
├── diagram.json
│
├── chemical_matrix.py
│
├── app.py
├── alert_dispatcher.py
├── simulator.py
├── database.py
│
├── index.html
├── app.js
├── audio_alarm.js
│
├── HARDWARE_SCHEMATIC.md
├── BILL_OF_MATERIALS.md
├── CHEMICAL_SAFETY_MANUAL.md
├── walkthrough.md
│
├── test_backend.py
└── test_chemical_matrix.py
```

---

# 🔧 Hardware Documentation

Detailed hardware information is available in:

```text
HARDWARE_SCHEMATIC.md
```

This document covers:

* Circuit schematic
* ESP32 pin assignments
* Sensor connections
* Voltage dividers
* MOSFET driver circuits
* Piezo buzzer interface
* Display connections
* Power considerations

Always verify actual component voltage/current ratings before constructing hardware.

---

# 💰 Bill of Materials

The estimated prototype cost is approximately:

```text
$41.65 per unit
```

The detailed component list and cost breakdown are available in:

```text
BILL_OF_MATERIALS.md
```

Actual costs may vary depending on:

* Supplier
* Quantity
* Component quality
* Shipping
* Local availability
* Currency exchange rates

---

# 📖 Safety Manual

Additional chemical and hardware safety information is provided in:

```text
CHEMICAL_SAFETY_MANUAL.md
```

This document covers topics such as:

* Sensor material compatibility
* Secondary containment
* Chemical handling considerations
* Laboratory safety practices
* Relevant OSHA/NFPA considerations

The safety manual should be used together with the laboratory's official safety procedures and chemical SDS documentation.

---

# 🧪 Testing

The project contains an automated Python test suite.

## Backend Tests

Run:

```bash
pytest test_backend.py
```

These tests verify backend functionality and expected server behavior.

---

## Chemical Matrix Tests

Run:

```bash
pytest test_chemical_matrix.py
```

These tests verify the chemical database and associated safety parameters.

---

## Run All Tests

Run:

```bash
pytest
```

The current verification result is:

```text
8/8 tests passing
100% test pass rate
```

---

# 🛠️ Installation

## Requirements

Depending on which parts of the system are being used, you may need:

* Python 3.x
* Arduino IDE or compatible ESP32 development environment
* ESP32 board support
* A modern web browser
* Required Python packages
* Optional MQTT broker
* Optional notification-provider credentials

---

# 🐍 Python Environment

It is recommended to use a virtual environment.

Create one with:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Then install the project's Python dependencies:

```bash
pip install -r requirements.txt
```

If the project does not include a `requirements.txt`, install the dependencies specified by the Python modules and project configuration.

---

# ▶️ Starting the Backend

Start the FastAPI application using the project's configured entry point.

A typical development command is:

```bash
uvicorn app:app --reload
```

The exact command may vary depending on the final application configuration.

---

# 🔐 Configuration

Do not hard-code credentials directly into source code.

Sensitive configuration should be supplied through environment variables or an equivalent secure configuration mechanism.

Examples include:

```text
WIFI_SSID
WIFI_PASSWORD
MQTT_BROKER
MQTT_USERNAME
MQTT_PASSWORD
SMTP_HOST
SMTP_USERNAME
SMTP_PASSWORD
TELEGRAM_BOT_TOKEN
WEBHOOK_URL
```

Only configure notification services that are actually required.

---

# 🔄 Typical Operating Workflow

```text
┌─────────────────────┐
│ Laboratory operating│
│ normally             │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Sensors continuously│
│ monitor stations    │
└──────────┬──────────┘
           │
           ▼
     Potential leak?
       /       \
     NO         YES
     │           │
     │           ▼
     │     Local alarm
     │           │
     │           ▼
     │     ESP32 telemetry
     │           │
     │           ▼
     │     Backend receives
     │      incident data
     │           │
     │           ▼
     │     Dashboard alert
     │           │
     │           ▼
     │     Remote alerts
     │           │
     │           ▼
     │     Incident triage
     │           │
     │           ▼
     │      Audit record
     │
     └───────────────► Continue monitoring
```

---

# 🎯 Design Goals

ChemSafe-Sense was designed around five major goals:

### 1. Early Detection

Detect potential liquid leaks as quickly as practical within the capabilities of the prototype sensors.

### 2. Redundant Detection

Use different physical sensing principles to improve coverage across different liquid types.

### 3. Immediate Notification

Provide both local and remote warning mechanisms.

### 4. Traceability

Record telemetry and incident information for later review.

### 5. Low-Cost Prototyping

Use readily available development hardware and software to create an affordable proof-of-concept platform.

---

# 🔬 Prototype Validation

The completed prototype has been verified through:

* Embedded firmware testing
* Chemical-matrix validation
* Backend testing
* Software simulation
* Wokwi circuit representation
* Dashboard testing
* Automated Pytest validation

Current automated test result:

```text
8 / 8 tests passing
100% pass rate
```

---

# ⚠️ Prototype Limitations

ChemSafe-Sense is a **prototype**, and several limitations must be considered.

### Chemical Identification

Sensor responses alone should not be interpreted as definitive chemical identification.

### Environmental Conditions

Temperature, humidity, contamination, sensor aging, surface conditions, and liquid composition can affect sensor performance.

### Sensor Calibration

Detection thresholds must be calibrated for the actual hardware and intended laboratory environment.

### False Positives / Negatives

No prototype sensor system can guarantee perfect detection.

### Emergency Response

An electronic alert does not determine the correct emergency response. Laboratory safety procedures and SDS instructions remain authoritative.

### Certification

This prototype should not be represented as a certified life-safety, chemical detection, or emergency-response device unless it has undergone the required professional testing and certification.

---

# 🔮 Future Improvements

Potential future development includes:

* Machine-learning-assisted liquid classification
* Improved optical sensing
* Additional chemical signatures
* Sensor redundancy
* Battery backup
* LoRaWAN communication
* Cellular fallback communication
* Hardware watchdog and fault recovery
* Encrypted MQTT communication
* Role-based dashboard access
* Advanced incident analytics
* Automatic calibration routines
* Cloud synchronization
* Multi-building laboratory support
* Predictive sensor-failure detection
* More comprehensive compliance reporting

---

# 📚 Documentation

| Document                    | Purpose                                           |
| --------------------------- | ------------------------------------------------- |
| `README.md`                 | Project overview and setup                        |
| `walkthrough.md`            | Comprehensive implementation and test walkthrough |
| `HARDWARE_SCHEMATIC.md`     | Circuit and hardware documentation                |
| `BILL_OF_MATERIALS.md`      | Prototype component and cost information          |
| `CHEMICAL_SAFETY_MANUAL.md` | Chemical and laboratory safety guidance           |
| `chemical_matrix.py`        | Chemical hazard and sensor database               |
| `test_backend.py`           | Backend automated tests                           |
| `test_chemical_matrix.py`   | Chemical database tests                           |

---

# 🏁 Quick Start

```text
1. Clone/copy the ChemSafe-Sense project.

2. Install Python 3.x.

3. Create and activate a virtual environment.

4. Install the required Python dependencies.

5. Configure required environment variables.

6. Start the FastAPI backend.

7. Open the laboratory dashboard.

8. Connect an ESP32 node or use simulator.py.

9. Observe real-time telemetry.

10. Trigger a simulated leak event.

11. Verify local and dashboard alarms.

12. Verify notification channels if configured.

13. Run the automated test suite:

       pytest

14. Confirm:

       8/8 tests passing
```

---

# 🧑‍🔬 Intended Use

ChemSafe-Sense is intended for:

* Engineering demonstrations
* Laboratory safety research
* Embedded-systems projects
* IoT experimentation
* Chemical-safety education
* Sensor-system prototyping
* Real-time monitoring demonstrations
* Academic project demonstrations

It is **not intended to replace certified laboratory safety equipment or established emergency procedures**.

---

# 📜 Project Status

```text
STATUS: Prototype Completed and Verified

Embedded Firmware:       ✅
Sensor Architecture:     ✅
Chemical Matrix:         ✅
FastAPI Backend:         ✅
Alert Dispatcher:        ✅
Database:                ✅
Laboratory Dashboard:    ✅
Wokwi Circuit:           ✅
Virtual Simulator:       ✅
Documentation:           ✅
Automated Tests:         ✅

Test Result:             8/8 PASSING
Pass Rate:               100%
```

---

# 🧪 ChemSafe-Sense

**Detect early. Alert quickly. Record reliably.**

ChemSafe-Sense demonstrates how embedded sensing, chemical-safety data, real-time communications, and software engineering can be integrated into a laboratory-scale safety-monitoring platform.

