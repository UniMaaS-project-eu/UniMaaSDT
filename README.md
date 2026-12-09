# UniMaaSDT

**UniMaaS Digital Twin Framework**


## Architecture

UniMaaSDT follows a component-based architecture. A Digital Twin acts as the central element, connecting the model of the system with its sensors, processes, and metrics.

### Core components

| Component | Description |
|---|---|
| `Model` | Base class for implementing system models and validation logic. |
| `Sensor` | Represents a measurement source and provides a common parsing interface. |
| `Metric` | Collects and stores measurements or operational indicators. |
| `Process` | Encapsulates an executable function associated with a digital twin. |
| `DigitalTwin` | Integrates the model, sensors, processes, and metrics. |

### Architecture overview

```text
              Digital Twin
                   |
       +-----------+-----------+
       |           |           |
     Model      Sensors     Metrics
       |           |           |
   Validation  Measurements  Data Logging
       |
    Processes
       |
  System Behaviour
```

## Repository Structure

```text
UniMaaSDT/
│
├── base_components.py   # Core Digital Twin building blocks
├── digitaltwins.py      # Example Digital Twin implementations
├── models.py            # Models and validation logic
├── sensors.py           # Sensor implementations
├── metrics.py           # Metric collection and persistence
└── LICENSE              # Apache License 2.0
```

## Components

### 1. Base Components

Implemented in `base_components.py`.

Provides the foundational classes used throughout the framework:

- `Model`: Base class for digital twin models.
- `Sensor`: Defines the common sensor interface.
- `Metric`: Stores timestamped measurements.
- `Process`: Wraps functions as executable processes.
- `DigitalTwin`: Manages the model and associated components.

The `DigitalTwin` class provides methods to add and access sensors, metrics, and processes, as well as retrieve sensor measurements and log metrics.

### 2. Sensors

Implemented in `sensors.py`.

The framework provides several basic example sensor implementations:

| Sensor | Description |
|---|---|
| `RandIntSensor` | Generates random integer measurements within a configurable range. |
| `FileSensor` | Reads raw measurements from a file. |
| `JSONSensor` | Reads and parses JSON data from a file. |
| `KeywordSensor` | Extracts a specific value from a JSON file using a keyword. |
| `NumSensor` | Reads numeric measurements from a text file. |
| `UserInputSensor` | Obtains measurements interactively from the user. |

Custom sensors can be implemented by extending the `Sensor` base class and overriding its `parse()` method.
### 3. Metrics

Implemented in `metrics.py`.

The framework provides three basic example metric implementations:

- `Metric`: Maintains timestamped measurements in an in-memory buffer.
- `JSONMetric`: Stores timestamped metric values in a JSON file.
- `SensorMetric`: Writes the latest sensor measurement to a JSON file.
- `KeywordMetric`: Updates a specific keyword in an existing JSON file.

### 4. Models

Implemented in `models.py`.

The repository includes the following basic example models:

- `ValidatorModel`: Checks whether all measurements satisfy a specified constraint.
- `SimpleRangeModel`: Validates measurements against configured minimum and maximum values.
- `StateFulleModel`: Implements a state-machine-based model with event-driven transitions.
- `PrinterModel`: Implements operational logic for a printer, including environmental monitoring, printing conditions, water heating, and sprinkler operation.

Custom models can be developed by extending the `Model` base class and implementing application-specific validation or state-transition logic.

### 5. Digital Twins

Implemented in `digitaltwins.py`.

The repository provides several example digital twin implementations:

| Digital Twin | Description |
|---|---|
| `ValidatorDigitalTwin` | Validates sensor measurements against a configurable constraint. |
| `TempPressDigitalTwin` | Monitors temperature and pressure measurements against operational ranges. |
| `InputDigitalTwin` | Demonstrates a state-machine-based digital twin driven by user input. |
| `ANV3DCPDigitalTwin` | Simulates printer operation using multiple sensors and operational metrics. |

The digital twin implementations combine sensors and models to evaluate system conditions and record operational information.


These components can be extended to support additional monitoring and data-persistence requirements.

## Installation

Clone the repository:

```bash
git clone https://github.com/UniMaaS-project-eu/UniMaaSDT.git
```

Navigate to the repository:

```bash
cd UniMaaSDT
```

The repository currently provides Python source modules without a package installer configuration (`pyproject.toml` or `setup.py`). It can be used as a Python package from its parent directory, subject to the appropriate import path.

**Requirements:** Python 3 is required. The current implementation primarily uses Python standard-library modules, including `time`, `json`, `random`, and `sleep`.

## Usage

The following example illustrates how to create a sensor, attach it to a digital twin, and collect operational metrics.

```python
from UniMaaSDT.sensors import RandIntSensor
from UniMaaSDT.metrics import Metric
from UniMaaSDT.digitaltwins import TempPressDigitalTwin

# Create sensors
temperature_sensor = RandIntSensor(
    "temperature",
    min_r=20,
    max_r=80
)

pressure_sensor = RandIntSensor(
    "pressure",
    min_r=2,
    max_r=8
)

# Create an operational metric
operational_metric = Metric("m1")

# Instantiate the Digital Twin
digital_twin = TempPressDigitalTwin(
    tempsensor=temperature_sensor,
    presssensor=pressure_sensor,
    operationalmetric=operational_metric,
    temprange=(0, 100),
    pressrange=(1, 10)
)

# Validate the current sensor measurements
digital_twin.validate()
```

This example demonstrates the integration of two sensors with a digital twin that validates measurements against predefined operational ranges.

## Simulation

Some digital twin implementations support continuous execution through simulation methods.

For example, `TempPressDigitalTwin` provides a `livesim()` method that repeatedly reads sensor measurements, validates the system state, and logs the corresponding metric.

```python
digital_twin.livesim(every=1)
```

The `every` parameter specifies the interval between consecutive validation cycles in seconds.

The `ANV3DCPDigitalTwin` implementation also provides a `simulate()` method, which supports a configurable simulation horizon.

## Extending the Framework

The framework is designed to support application-specific extensions.

### Implementing a custom sensor

```python
from UniMaaSDT.base_components import Sensor

class CustomSensor(Sensor):

    def __init__(self, ID):
        super().__init__(ID)

    def parse(self):
        # Implement measurement acquisition
        return 0
```
### Implementing a custom metric

Custom metrics can be implemented by extending `Metric` and overriding its `log()` method to support additional storage or monitoring mechanisms.

### Implementing a custom model

```python
from UniMaaSDT.base_components import Model

class CustomModel(Model):

    def validate(self, values):
        # Implement application-specific validation
        return all(value >= 0 for value in values)
```


## License

This project is distributed under the **Apache License, Version 2.0**.

See the [LICENSE](LICENSE) file for the complete license terms.

## Project

**UniMaaS – Unified Mobility as a Service**

Repository: https://github.com/UniMaaS-project-eu/UniMaaSDT

Developed as part of the UniMaaS project.
