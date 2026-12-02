from quality_manager import QualityManager
from dashboard import Dashboard

def ask(label, default=""):
    value = input(f"{label}" + (f" [{default}]" if default else "") + ": ").strip()
    return value or default

def main():
    manager = QualityManager()
    while True:
        print("\n=== WTP Construction Quality Control Dashboard ===")
        print("1. Add quality control record")
        print("2. List records")
        print("3. Add inspection observation")
        print("4. Update record status")
        print("5. Generate dashboard and reports")
        print("0. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            data = {
                "project": ask("Project name"),
                "area": ask("Plant area / structure"),
                "activity": ask("Construction activity"),
                "spec_reference": ask("Specification / drawing reference", "N/A"),
                "inspection_date": ask("Inspection date (YYYY-MM-DD)"),
                "contractor": ask("Contractor"),
                "inspector": ask("Inspector"),
                "lot_or_location": ask("Lot / grid / station / location"),
                "material": ask("Material / mix / product", "N/A"),
                "test_type": ask("Test type", "Visual inspection"),
                "test_result": ask("Test result / measured value", "N/A"),
                "acceptance_criteria": ask("Acceptance criteria reference", "See approved documents"),
                "status": "Pending Review"
            }
            try:
                record = manager.add_record(data)
                print(f"Record added: {record['record_id']}")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "2":
            records = manager.list_records()
            if not records:
                print("No QC records found.")
            for r in records:
                print(f"{r['record_id']} | {r['activity']} | {r['area']} | {r['inspection_date']} | {r['status']}")
        elif choice == "3":
            record_id = ask("QC record ID")
            observation = {
                "date": ask("Observation date (YYYY-MM-DD)"),
                "category": ask("Category (workmanship, material, dimensional, testing, safety, documentation, other)"),
                "severity": ask("Severity (Low, Medium, High)"),
                "description": ask("Observation / deficiency description"),
                "corrective_action": ask("Required corrective action", "To be determined"),
                "responsible_party": ask("Responsible party", "TBD"),
                "due_date": ask("Target completion date (YYYY-MM-DD)", "N/A")
            }
            try:
                manager.add_observation(record_id, observation)
                print("Observation recorded.")
            except (ValueError, KeyError) as exc:
                print(f"Error: {exc}")
        elif choice == "4":
            record_id = ask("QC record ID")
            status = ask("Status (Pending Review, Accepted, Rejected, Deficient, Corrective Action, Closed)")
            try:
                manager.update_status(record_id, status)
                print("Status updated.")
            except (ValueError, KeyError) as exc:
                print(f"Error: {exc}")
        elif choice == "5":
            dashboard = Dashboard(manager.list_records())
            csv_path, html_path = dashboard.generate_all()
            print(f"CSV register: {csv_path}")
            print(f"HTML dashboard: {html_path}")
        elif choice == "0":
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()
