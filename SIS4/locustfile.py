import random
from locust import HttpUser, between, task


class CatalogUser(HttpUser):
    host = "http://127.0.0.1:8000"
    wait_time = between(0.4, 0.6)

    @task(7)
    def items(self):
        self.client.get("/items", name="/items")

    @task(3)
    def detail(self):
        self.client.get(f"/items/{random.randrange(100)}", name="/items/[id]")
