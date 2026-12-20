import requests

webhook_url = "http://localhost:5678/webhook-test/9677565d-1003-412b-806f-fb2bf4277836"

event_baru = {
    "event": "pesanan_baru",
    "nama": "Fikram",
    "produk": "Paket AI Automation",
    "total": 500000
}

response = requests.post(webhook_url, json=event_baru)
print(f"Status code: {response.status_code}")
print(response.json())

if response.status_code == 200:
    print("Event berhasil dikirim ke Webhook!")