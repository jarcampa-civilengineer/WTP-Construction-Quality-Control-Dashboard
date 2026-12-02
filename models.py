from dataclasses import dataclass, asdict, field
from datetime import datetime
from typing import List, Dict, Any
import uuid

@dataclass
class QCRecord:
    project: str
    area: str
    activity: str
    spec_reference: str
    inspection_date: str
    contractor: str
    inspector: str
    lot_or_location: str
    material: str = "N/A"
    test_type: str = "Visual inspection"
    test_result: str = "N/A"
    acceptance_criteria: str = "See approved documents"
    status: str = "Pending Review"
    record_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8].upper())
    observations: List[Dict[str, Any]] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def to_dict(self):
        return asdict(self)
