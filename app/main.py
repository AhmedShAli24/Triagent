from fastapi import FastAPI  

app = FastAPI()

@app.post("/webhook")
async def receive_aler(alert: dict):
     description = alert["rule"].get('description')

     src_ip = alert.get("data",{}).get("srcip")

     print(f"[ALERT] {description}  |  source IP: {src_ip}")
     return {"status": "received"}
