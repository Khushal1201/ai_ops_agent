import pandas as pd

try:
    orders = pd.read_csv("orders.csv")
    inventory = pd.read_csv("inventory.csv")
except Exception as e:
    print("ERROR loading CSV files:", e)
    exit()

print(f"Orders loaded: {len(orders)}")
print(f"Inventory loaded: {len(inventory)}")


MAX_DAILY_CAPACITY = 200
daily_capacity = {}


log_file = open("output.log", "w")

def log(message):
    print(message)
    log_file.write(message + "\n")


inventory_dict = dict(zip(inventory["ProductCode"], inventory["AvailableStock"]))


orders["PriorityRank"] = orders["Priority"].map({"Urgent": 0, "Normal": 1})
orders = orders.sort_values(by=["OrderDate", "PriorityRank"])

log("\n--- Processing Orders ---\n")


for _, order in orders.iterrows():
    order_id = order["OrderID"]
    product = order["ProductCode"]
    qty = int(order["Quantity"])
    date = order["OrderDate"]

    log(f"Processing {order_id}")

    
    if date not in daily_capacity:
        daily_capacity[date] = MAX_DAILY_CAPACITY

    available_stock = inventory_dict.get(product, 0)
    available_capacity = daily_capacity[date]

    
    if available_stock <= 0:
        decision = "ESCALATE"
        reason = "No inventory available"

    elif available_capacity <= 0:
        decision = "DELAY"
        reason = "Daily production capacity exhausted"

    elif qty <= available_stock and qty <= available_capacity:
        decision = "APPROVE"
        reason = "Stock and capacity available"
        inventory_dict[product] -= qty
        daily_capacity[date] -= qty

    elif available_stock > 0 and available_capacity > 0:
        decision = "SPLIT"
        possible_qty = min(available_stock, available_capacity)
        reason = f"Partial fulfillment possible: {possible_qty} units"
        inventory_dict[product] -= possible_qty
        daily_capacity[date] -= possible_qty

    else:
        decision = "DELAY"
        reason = "Cannot fulfill today"

    log(f"{order_id} | {decision} | {reason}\n")

log("--- Processing Completed ---")
log_file.close()

print("=== AI Ops Assistant Finished ===")
