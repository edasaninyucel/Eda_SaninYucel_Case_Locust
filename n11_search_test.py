from locust import HttpUser, task, between
import random

class N11SearchUser(HttpUser):
    host = "https://httpbin.org"  #Cloudflare yok, o sebeple kullandım.
    wait_time = between(1, 3)

    #Senaryo 1: Geçerli arama
    @task(2)
    def search_valid(self):
        with self.client.get("/get?q=telefon", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure("Search failed: 'telefon' bulunamadı")

    #Senaryo 2: Boş arama
    @task(1)
    def search_empty(self):
        with self.client.get("/get?q=", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure("Empty search failed")

    #Senaryo 3: Geçersiz karakterlerle arama
    @task(1)
    def search_invalid_chars(self):
        with self.client.get("/get?q=@@@###", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure("Invalid char search failed")

    #Senaryo 4: Rastgele ürün aramaları
    @task(1)
    def search_random(self):
        keywords = ["kamera", "canta", "kolye", "laptop", "mouse"]
        kw = random.choice(keywords)
        with self.client.get(f"/get?q={kw}", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Random search failed for {kw}")
