# IoT Vehicle Tracking & Theft Prevention System (Virtual Simulation)

## Overview

The IoT Vehicle Tracking & Theft Prevention System is a virtual simulation project that demonstrates how modern vehicle tracking and security solutions work in real-world transportation, logistics, and fleet management systems.

This project simulates GPS-based vehicle movement, location tracking, geofencing, theft detection, alert generation, dashboard visualization, and report generation without requiring any physical IoT hardware.

The system is built using Python, Streamlit, Pandas, Plotly, and ReportLab, making it suitable for students, academic projects, GitHub portfolios, internships, and placement preparation.

---

## Problem Statement

Vehicle theft and lack of real-time monitoring remain major challenges for vehicle owners and fleet operators.

Traditional tracking systems require hardware such as GPS modules, GSM modules, and microcontrollers. However, many students do not have access to such hardware.

This project provides a software-based simulation of a complete IoT vehicle tracking ecosystem that demonstrates the same concepts and workflows used in industry-grade solutions.

---

## Objectives

* Simulate real-time vehicle movement
* Track vehicle locations using virtual GPS coordinates
* Implement geofencing for secure zones
* Detect suspicious vehicle movement
* Generate theft alerts
* Store location history
* Visualize data using an interactive dashboard
* Generate tracking reports
* Demonstrate IoT architecture without hardware

---

## Key Features

### Vehicle Tracking

* Virtual GPS coordinate generation
* Real-time location updates
* Route monitoring

### Geofence Monitoring

* Define safe operational zones
* Detect entry and exit events
* Generate geofence alerts

### Theft Detection

* Detect movement outside authorized boundaries
* Trigger theft alerts
* Monitor suspicious activity

### Dashboard Analytics

* Vehicle status monitoring
* Route visualization
* Alert statistics
* Tracking history

### Reporting

* CSV data logging
* PDF report generation
* Historical movement records

---

## Industry Applications

### Logistics and Transportation

* Fleet monitoring
* Route optimization
* Asset tracking

### Ride Sharing Services

* Vehicle monitoring
* Driver tracking
* Real-time location updates

### School Transportation

* School bus tracking
* Parent monitoring systems
* Safety management

### Personal Vehicles

* Theft prevention
* Vehicle monitoring
* Travel history analysis

---

## System Architecture

```text
Virtual GPS Simulator
          |
          v
Vehicle Tracking Engine
          |
          v
Geofence Detection Module
          |
          v
Theft Detection Engine
          |
          v
Alert Management System
          |
          v
CSV Data Storage
          |
          v
PDF Report Generator
          |
          v
Streamlit Dashboard
```

---

## Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System/

│
├── app.py
├── README.md
├── requirements.txt
│
├── simulator/
│   └── gps_simulator.py
│
├── core/
│   ├── geofence.py
│   ├── theft_detector.py
│   ├── logger.py
│   └── report_generator.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── vehicle_logs.csv
│
├── reports/
│   └── vehicle_report.pdf
│
├── outputs/
│
├── images/
│
└── docs/
```

---

## Technology Stack

### Programming Language

* Python

### Data Processing

* Pandas
* NumPy

### Dashboard Development

* Streamlit

### Data Visualization

* Plotly

### Report Generation

* ReportLab

### Storage

* CSV Files

---

## Working Flow

### Step 1

The GPS Simulator generates virtual latitude and longitude coordinates.

### Step 2

The tracking engine processes the coordinates.

### Step 3

The geofence module checks whether the vehicle is inside the authorized zone.

### Step 4

The theft detection module evaluates vehicle behavior.

### Step 5

Alerts are generated if suspicious movement is detected.

### Step 6

Tracking information is stored in CSV files.

### Step 7

Dashboard visualizes vehicle activity and alerts.

### Step 8

PDF reports can be generated for analysis.

---

## Simulation Modes

### Normal Movement

Simulates a vehicle moving within the allowed geographical region.

Expected Result:

```text
Status: SAFE
```

### Vehicle Theft

Simulates unauthorized vehicle movement outside the geofence.

Expected Result:

```text
Status: THEFT ALERT
```

---

## Dashboard Features

### KPI Metrics

* Total Records
* Safe Events
* Alert Events
* Theft Alerts
* Current Vehicle Status

### Vehicle Location

* Current Latitude
* Current Longitude
* Google Maps Link

### Route Visualization

* Vehicle movement map
* Route tracking

### Analytics

* Latitude trend chart
* Longitude trend chart
* Speed trend chart
* Alert distribution chart

### Historical Logs

* Timestamp
* Coordinates
* Status
* Maps URL

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/IoT-Vehicle-Tracking-Theft-Prevention-System.git
```

### Navigate to Project Folder

```bash
cd IoT-Vehicle-Tracking-Theft-Prevention-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser.

---

## Sample Output

### Normal Tracking

```text
Latitude: 18.5215
Longitude: 73.8574

Status: SAFE
```

### Theft Detection

```text
Latitude: 18.5788
Longitude: 73.9103

Status: THEFT ALERT
```

---

## Report Generation

The system automatically stores tracking records in:

```text
data/vehicle_logs.csv
```

Generated reports are stored in:

```text
reports/vehicle_report.pdf
```

---

## Learning Outcomes

This project demonstrates:

* IoT System Design
* GPS Tracking Concepts
* Geofencing Logic
* Vehicle Monitoring Systems
* Theft Detection Algorithms
* Dashboard Development
* Data Visualization
* Report Generation
* Python Application Development

---


---


---


