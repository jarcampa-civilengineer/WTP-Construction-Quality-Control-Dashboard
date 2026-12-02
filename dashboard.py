import csv
import html
import os
from collections import Counter

class Dashboard:
    def __init__(self, records, output_dir="reports"):
        self.records = records
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate_csv(self):
        path = os.path.join(self.output_dir, "wtp_quality_control_register.csv")
        fields = [
            "record_id", "project", "area", "activity", "spec_reference",
            "inspection_date", "contractor", "inspector", "lot_or_location",
            "material", "test_type", "test_result", "acceptance_criteria",
            "status", "observation_count"
        ]
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for record in self.records:
                row = {key: record.get(key, "") for key in fields}
                row["observation_count"] = len(record.get("observations", []))
                writer.writerow(row)
        return path

    def generate_html(self):
        path = os.path.join(self.output_dir, "wtp_quality_control_dashboard.html")
        statuses = Counter(r.get("status", "Unknown") for r in self.records)
        activities = Counter(r.get("activity", "Unspecified") for r in self.records)
        high_obs = sum(
            1 for r in self.records for o in r.get("observations", [])
            if o.get("severity") == "High"
        )
        def items(counter):
            return "".join(f"<li>{html.escape(str(k))}: {v}</li>" for k, v in sorted(counter.items()))
        rows = []
        for r in self.records:
            cells = [
                r.get("record_id", ""), r.get("area", ""), r.get("activity", ""),
                r.get("lot_or_location", ""), r.get("inspection_date", ""),
                r.get("test_result", ""), r.get("status", ""),
                len(r.get("observations", []))
            ]
            rows.append("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in cells) + "</tr>")
        document = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>WTP Construction QC Dashboard</title>
<style>
body{{font-family:Arial,sans-serif;margin:30px;color:#202733;background:#f7f8fa}}
.card{{display:inline-block;background:white;border:1px solid #ddd;border-radius:8px;padding:16px;margin:6px;min-width:150px}}
table{{border-collapse:collapse;width:100%;background:white}}th,td{{border:1px solid #ddd;padding:8px;text-align:left}}
th{{background:#e9edf2}}h1,h2{{color:#26384a}}
</style></head><body>
<h1>Water Treatment Plant Construction Quality Control Dashboard</h1>
<div class="card"><strong>Total QC records</strong><h2>{len(self.records)}</h2></div>
<div class="card"><strong>High-severity observations</strong><h2>{high_obs}</h2></div>
<div class="card"><strong>Activities tracked</strong><h2>{len(activities)}</h2></div>
<h2>Record Status</h2><ul>{items(statuses)}</ul>
<h2>Construction Activities</h2><ul>{items(activities)}</ul>
<h2>Quality Control Register</h2>
<table><thead><tr><th>ID</th><th>Area</th><th>Activity</th><th>Location</th><th>Date</th><th>Test result</th><th>Status</th><th>Observations</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<p><small>Generated from manually entered project records. Verify all results against approved project requirements.</small></p>
</body></html>"""
        with open(path, "w", encoding="utf-8") as f:
            f.write(document)
        return path

    def generate_all(self):
        return self.generate_csv(), self.generate_html()
