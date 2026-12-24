"""Exercise 1: order arithmetic, control flow, functions, and collections."""
order = {"customer": "C-101", "items": [12.5, 8.0, 4.5], "member": True}
subtotal = sum(order["items"]); discount = 0.10 if order["member"] and subtotal >= 20 else 0.0
total = subtotal * (1-discount)
for i, price in enumerate(order["items"],1): print(f"Item {i}: £{price:.2f}")
def summary(customer, amount): return f"{customer} owes £{amount:.2f}"
print(summary(order["customer"],total))
# Actual output: Item 1: £12.50; Item 2: £8.00; Item 3: £4.50; C-101 owes £22.50
