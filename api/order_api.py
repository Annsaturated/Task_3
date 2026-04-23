import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"

class OrderAPI:
    @staticmethod
    def create_order_via_api(token, ingredients_ids=None):
        if ingredients_ids is None:
            resp = requests.get(f"{BASE_URL}/ingredients")
            resp.raise_for_status()
            ingredients = resp.json()["data"]
            bun_id = next((i["_id"] for i in ingredients if i["type"] == "bun"), None)
            sauce_id = next((i["_id"] for i in ingredients if i["type"] == "sauce"), None)
            if not bun_id or not sauce_id:
                bun_id = "61c0c5a71d1f82001bdaaa6d"
                sauce_id = "61c0c5a71d1f82001bdaaa6f"
            ingredients_ids = [bun_id, sauce_id]

        headers = {"Authorization": token}
        payload = {"ingredients": ingredients_ids}
        response = requests.post(f"{BASE_URL}/orders", headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return {
            "order_number": data["order"]["number"],
            "order_id": data["order"]["_id"],
        }