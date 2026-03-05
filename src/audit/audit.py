from locust import task
from src.user import BaseUser
from src.config import AUDIT_WEIGHT, DEVICE_IMEI, AUDIT_START, AUDIT_END, AUDIT_LIMIT


class AuditUser(BaseUser):
    weight = AUDIT_WEIGHT

    @task
    def get_audit_logs(self):
        params = {
            "start": AUDIT_START,
            "end": AUDIT_END,
            "limit": AUDIT_LIMIT,
            "imei": DEVICE_IMEI,
            "entityId": DEVICE_IMEI,
            "entityType": "device"
        }
        self.client.get("/v2/audit-logs", params=params)
