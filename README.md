# Battery Simulator Backend

A FastAPI-based battery simulation backend built with PyBaMM, providing configurable lithium-ion battery simulations through a REST API.

## Features

* FastAPI REST API
* PyBaMM-powered battery simulations
* Configurable battery design parameters
* Configurable experiment protocols
* Dynamic output variable selection
* Automatic API documentation (Swagger & ReDoc)
* Input validation and error handling

## Technology Stack

* Python 3.11+
* FastAPI
* PyBaMM
* Uvicorn
* Pydantic
* NumPy
* SciPy

## Project Structure

```text
backend/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── utils/
│
├── requirements.txt
├── run.py
└── .gitignore
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/battery-simulator-backend.git
cd battery-simulator-backend
```

### Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server:

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

## Available Endpoints

### POST /simulate

Runs a battery simulation based on user-specified parameters.

### GET /outputs/all

Returns all available output variables that can be requested from a simulation.

## Example Request

```json
{
  "design_parameters": {
    "negative_particle_radius": 1e-5,
    "positive_particle_radius": 1e-5
  },
  "experiment_protocol": {
    "discharge_rate": 1.0,
    "temperature": 25,
    "cutoff_voltage": 3.0
  },
  "output_selection": {
    "variables": [
      "Time [s]",
      "Terminal voltage [V]"
    ]
  }
}
```

## Example Response

```json
{
  "success": true,
  "data": {
    "Time [s]": [...],
    "Terminal voltage [V]": [...]
  }
}
```

## Supported Battery Models

* Single Particle Model (SPM)

## Planned Enhancements

* Single Particle Model with Electrolyte (SPMe)
* Doyle-Fuller-Newman (DFN) Model
* Thermal Models
* Parameter Sweeps
* Advanced Visualization Support
* Model Comparison Tools
* Export Results to CSV/Excel

## License

This project is intended for educational, research, and learning purposes.

## Author

Developed by Chany.
