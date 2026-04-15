from fastapi import FastAPI, Request
import requests

app = FastAPI()

@app.get("/webhook")
async def verify_webhook(request: Request):
    params = await request.query_params
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")

    if mode == "subscribe" and token == "your_custom_verify_token":
        return int(challenge)
    else:
        return "Verification failed", 403

@app.post("/webhook")
async def handle_webhook(request: Request):
    data = await request.json()
    print("Received webhook data:", data)
    # Here you would process the incoming message and generate a response using your agent
    # For demonstration, we'll just send a simple response back to the user
    sender_id = data["entry"][0]["messaging"][0]["sender"]["id"]
    response_message = "Thanks for your message! We're processing it now."
    
    # Send the response back to the user via Facebook Messenger API
    send_message(sender_id, response_message)
    
    return "Message received", 200