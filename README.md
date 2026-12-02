# WTP Construction Quality Control Dashboard

A small Python application for organizing construction quality-control records on water treatment plant (WTP) projects.

## Features

- Track QC activities by project, plant area, structure, lot, grid, station, or location.
- Record inspections for concrete placement, reinforcing steel, formwork, masonry, coatings, piping, equipment foundations, and other construction activities.
- Capture specification and drawing references, contractor, inspector, material, test type, measured result, and acceptance-criteria reference.
- Add observations with severity, corrective action, responsible party, and target completion date.
- Track record statuses: Pending Review, Accepted, Rejected, Deficient, Corrective Action, and Closed.
- Automatically flag a record as Deficient when a High-severity observation is entered.
- Store records locally in JSON and generate CSV and HTML reports.

## Project structure

```text
wtp_construction_quality_control_dashboard/
├── main.py
├── models.py
├── validators.py
├── storage.py
├── quality_manager.py
├── dashboard.py
├── README.md
├── data/
└── reports/
```

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Run the application

```bash
python main.py
```

The application creates `data/wtp_qc_records.json` automatically.

Choose **Generate dashboard and reports** to create:

- `reports/wtp_quality_control_register.csv`
- `reports/wtp_quality_control_dashboard.html`

Open the HTML file in a web browser to view the summary dashboard.

## Suggested WTP QC activities

- Concrete placement and pre-pour inspections
- Reinforcing steel and embedment inspections
- Formwork dimensions and alignment
- Concrete slump, temperature, air content, and compressive-strength sample tracking
- Masonry installation and grout inspections
- Protective coating and waterproofing inspections
- Pipe installation, jointing, and pressure/leakage testing records
- Equipment foundation dimensions, anchor bolts, and grout inspections
- Basin, channel, clearwell, and sludge-handling structure inspections

## Engineering and quality-control note

This program is an administrative recordkeeping aid, not an acceptance engine. Enter measured results and cite the governing approved specification, drawing, inspection and test plan, and applicable standard. Do not treat a record as accepted solely because it has been entered or because a dashboard status says "Accepted." Formal acceptance must follow the contract documents, approved procedures, qualified inspection/testing, and authorized project personnel.
