from models import QCRecord
from storage import load_records, save_records
from validators import require_fields, validate_date, validate_status, validate_severity

REQUIRED = [
    "project", "area", "activity", "spec_reference", "inspection_date",
    "contractor", "inspector", "lot_or_location"
]

class QualityManager:
    def __init__(self):
        self.records = load_records()

    def _save(self):
        save_records(self.records)

    def add_record(self, data):
        require_fields(data, REQUIRED)
        validate_date(data["inspection_date"], "inspection_date")
        record = QCRecord(**{k: v for k, v in data.items() if k in QCRecord.__dataclass_fields__})
        self.records.append(record.to_dict())
        self._save()
        return record.to_dict()

    def list_records(self):
        return sorted(self.records, key=lambda r: (r["inspection_date"], r["area"], r["activity"]))

    def find_record(self, record_id):
        for record in self.records:
            if record["record_id"].lower() == record_id.lower():
                return record
        raise KeyError(f"No QC record found with ID {record_id}.")

    def update_status(self, record_id, status):
        validate_status(status)
        self.find_record(record_id)["status"] = status
        self._save()

    def add_observation(self, record_id, observation):
        require_fields(observation, ["date", "category", "severity", "description"])
        validate_date(observation["date"], "observation date")
        validate_severity(observation["severity"])
        if observation.get("due_date") and observation["due_date"] != "N/A":
            validate_date(observation["due_date"], "due_date")
        record = self.find_record(record_id)
        record.setdefault("observations", []).append(observation)
        if observation["severity"] == "High":
            record["status"] = "Deficient"
        elif record["status"] == "Pending Review":
            record["status"] = "Corrective Action"
        self._save()
