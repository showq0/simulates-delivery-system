from fastapi import FastAPI, WebSocket
import asyncio
import time

app = FastAPI()

# -----------------------
# Phase 1: Create Order
# -----------------------
@app.post("/api/orders")
async def create_order(order_data: dict):
    # Run main tasks concurrently
    charge_payment(order_data),

    results = await asyncio.gather(
        save_to_database(order_data),
        send_email_async(order_data),
        notify_restaurant(order_data),
        return_exceptions=True
    )
    for r in results:
            if isinstance(r, Exception):
                return {"status": "failed", "reason": str(r)}
    order_data = {"order_id": "abc123", "status": "confirmed"}
    # Background processing (non-blocking)
    asyncio.create_task(process_order_background(order_data))

    return order_data


# -----------------------
# Phase 2: Background Processing
# -----------------------
async def process_order_background(order_data: dict):
    driver = await find_available_driver()
    order_id = order_data["order_id"]
    # Update order status
    async for status in update_order_status(order_id):
        print(f"Order {order_id} status updated to {status['status']}")
    # Notify customer
    await push_notification_to_customer(order_data["order_id"], "Order ready!")


# -----------------------
# Phase 3: Live Updates (WebSocket Push)
# -----------------------
@app.websocket("/ws/orders/{order_id}")
async def order_updates(websocket: WebSocket, order_id: str):
    await websocket.accept()
    # Wait for order status changes
    # wait for 
    async for status in update_order_status(order_id):
        await websocket.send_json({
            "order_id": order_id,
            "status": status["status"],
        })
    await websocket.close()


# -----------------------
# Phase 4: Driver Tracking
# -----------------------
@app.post("/api/driver/location")
async def update_driver_location(driver_id: str, location: dict):
    # Save driver location
    await save_driver_location(driver_id, location)

    # Find all customers waiting for this driver
    customers = await get_customers_for_driver(driver_id)

    # Push location updates asynchronously
    tasks = [push_location_update(customer_id, location) for customer_id in customers]
    asyncio.create_task(asyncio.gather(*tasks))

    return {"status": "updated"}


# -----------------------
# -----------------------
async def save_to_database(order_data):
    raise NotImplementedError("Database not implemented")
    await asyncio.sleep(0.1)

async def notify_restaurant(order_data):
    await asyncio.sleep(0.1)

async def find_available_driver():
    await asyncio.sleep(0.1)
    return "driver123"

async def update_order_status(order_id):
    yield {"status": "Preparing"}
    await asyncio.sleep(2)
    yield {"status": "Ready"}
    await asyncio.sleep(2)
    yield {"status": "Picked up"}
    await asyncio.sleep(2)
    yield {"status": "Delivered"}
    await asyncio.sleep(2)

async def push_notification_to_customer(order_id, message):
    await asyncio.sleep(0.1)

async def save_driver_location(driver_id, location):
    await asyncio.sleep(0.1)

async def get_customers_for_driver(driver_id):
    await asyncio.sleep(0.1)
    return ["customer1", "customer2"]

async def push_location_update(customer_id, location):
    await asyncio.sleep(0.1)

def charge_payment(order_data):
    print("Processing payment...")
    time.sleep(2) 
    print("Payment done")
    return True

async def send_email_async(order_data):
    await asyncio.sleep(1) 
    print(f"Email sent for order {order_data}")