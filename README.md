This project simulates a **delivery backend system** built using **FastAPI** and **WebSockets**.  
It demonstrates how to handle **asynchronous tasks**, **real-time updates**, and **background processing** efficiently.

## Key Concepts

- **Concurrent Execution:**  
  Using `asyncio.gather()` to run multiple I/O tasks at once (database, email, notification).

- **Non-Blocking Background Tasks:**  
  `asyncio.create_task()` lets background tasks run without delaying responses.

- **WebSocket Streaming:**  
  Allows real-time status updates to be pushed to clients instantly.

## Tech Stack

FastAPI

Python 3.9+

asyncio

WebSocket

---

## 🧪 How to Run

### 1. Clone the repository install dependencies

```bash
git clone https://github.com/showq0/simulates-delivery-system.git
pip install -r requirements.txt
```

3. Run the application

```bash
uvicorn main:app --reload
#to see websocket simulation
puthon3 client.py
```

---

**Create Order**: POST /api/orders

request Body Example:

```bash
{
  "restaurant_id": 123,
  "items": ["burger", "fries"],
  "delivery_address": "123 Main St"
}
```
