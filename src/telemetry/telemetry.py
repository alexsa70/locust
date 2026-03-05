from locust import task
from src.user import BaseUser
from src.config import TELEMETRY_WEIGHT, CAMERA_WEIGHT, GPS_WEIGHT, DEVICE_IMEI, GPS_START, GPS_END


class TelemetryDevice(BaseUser):
    weight = TELEMETRY_WEIGHT

    @task(TELEMETRY_WEIGHT)
    def get_device_telemetry(self):
        with self.client.get(
            f"/v2/devices/{DEVICE_IMEI}/telemetry",
            catch_response=True
        ) as response:
            self.check_response(response, "Device telemetry")

    @task(CAMERA_WEIGHT)
    def get_camera_telemetry(self):
        with self.client.get(
            f"/v2/devices/{DEVICE_IMEI}/1/telemetry",
            catch_response=True
        ) as response:
            self.check_response(response, "Camera telemetry")

    @task(GPS_WEIGHT)
    def get_gps_telemetry(self):
        with self.client.get(
            f"/v2/devices/{DEVICE_IMEI}/gps",
            params={"start": GPS_START, "end": GPS_END},
            catch_response=True
        ) as response:
            self.check_response(response, "GPS telemetry")
