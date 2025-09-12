from locust import HttpUser, task, constant
import random

class CoretaxUser(HttpUser):
    wait_time = constant(0)  # Tidak ada jeda antar request — stress test murni

    @task(3)
    def test_login(self):
        """Simulasi login"""
        npwp_list = [
            "123456789012345",
            "987654321098765",
            "112233445566778",
            "887766554433221"
        ]
        payload = {
            "npwp": random.choice(npwp_list),
            "password": "password" + str(random.randint(100, 999))
        }
        self.client.post("/login", json=payload)

    @task(5)
    def test_submit_spt(self):
        """Simulasi submit SPT"""
        payload = {
            "npwp": "123456789012345",
            "masa_pajak": f"2025-{random.randint(1,12):02d}",
            "nilai_pajak": random.randint(1000000, 100000000)
        }
        self.client.post("/submit-spt", json=payload)

    @task(2)
    def test_generate_faktur(self):
        """Simulasi generate faktur"""
        npwp_list = [
            "123456789012345",
            "987654321098765",
            "112233445566778"
        ]
        params = {
            "npwp": random.choice(npwp_list)
        }
        self.client.get("/generate-faktur", params=params)

    def on_start(self):
        pass