import threading
import random
import time

# ===================== LOGGER =====================
logs = []

def log(msg):
    entry = f"[{time.strftime('%H:%M:%S')}] {msg}"
    logs.append(entry)
    print(entry)


# ===================== MODELS =====================
class Product:
    def __init__(self, pid, name, price, stock):
        self.pid = pid
        self.name = name
        self.price = price
        self.stock = stock
        self.reserved = 0
        self.lock = threading.Lock()


class CartItem:
    def __init__(self, product, qty):
        self.product = product
        self.qty = qty


class Order:
    def __init__(self, oid, user, items, total):
        self.oid = oid
        self.user = user
        self.items = items
        self.total = total
        self.status = "CREATED"


# ===================== DATABASE =====================
products = {}
carts = {}
orders = {}

order_counter = 1


# ===================== PRODUCT SERVICE =====================
def add_product():
    pid = input("Enter Product ID: ")

    if pid in products:
        print("❌ Product ID already exists")
        return

    name = input("Enter Name: ")
    price = float(input("Enter Price: "))
    stock = int(input("Enter Stock: "))

    if stock < 0:
        print("❌ Stock cannot be negative")
        return

    products[pid] = Product(pid, name, price, stock)
    log(f"Product {pid} added")


def view_products():
    for p in products.values():
        print(f"{p.pid} | {p.name} | ₹{p.price} | Stock: {p.stock} | Reserved: {p.reserved}")


# ===================== CART SERVICE =====================
def get_cart(user):
    if user not in carts:
        carts[user] = []
    return carts[user]


def add_to_cart():
    user = input("Enter User ID: ")
    pid = input("Enter Product ID: ")
    qty = int(input("Enter Quantity: "))

    if pid not in products:
        print("❌ Product not found")
        return

    product = products[pid]

    with product.lock:
        available = product.stock - product.reserved
        if qty > available:
            print("❌ Not enough stock")
            return

        product.reserved += qty

    cart = get_cart(user)
    cart.append(CartItem(product, qty))

    log(f"{user} added {pid} qty={qty}")


def remove_from_cart():
    user = input("Enter User ID: ")
    pid = input("Enter Product ID: ")

    cart = get_cart(user)

    for item in cart:
        if item.product.pid == pid:
            with item.product.lock:
                item.product.reserved -= item.qty

            cart.remove(item)
            log(f"{user} removed {pid}")
            return

    print("❌ Item not in cart")


def view_cart():
    user = input("Enter User ID: ")
    cart = get_cart(user)

    total = 0
    for item in cart:
        subtotal = item.qty * item.product.price
        total += subtotal
        print(f"{item.product.name} x {item.qty} = ₹{subtotal}")

    print(f"Total: ₹{total}")


# ===================== PAYMENT =====================
def process_payment(amount):
    print("Processing payment...")
    time.sleep(1)

    if random.choice([True, False]):
        print("✅ Payment Success")
        return True
    else:
        print("❌ Payment Failed")
        return False


# ===================== ORDER SERVICE =====================
def place_order():
    global order_counter

    user = input("Enter User ID: ")
    cart = get_cart(user)

    if not cart:
        print("❌ Cart is empty")
        return

    # Step 1: Calculate total
    total = sum(item.qty * item.product.price for item in cart)

    # Step 2: Lock stock
    locked_items = []
    try:
        for item in cart:
            product = item.product
            product.lock.acquire()

            if item.qty > product.stock:
                raise Exception("Stock changed, aborting")

            product.stock -= item.qty
            product.reserved -= item.qty
            locked_items.append(product)

        # Step 3: Create order
        oid = f"O{order_counter}"
        order_counter += 1

        order = Order(oid, user, cart.copy(), total)
        orders[oid] = order

        log(f"Order {oid} created")

        # Step 4: Payment
        if not process_payment(total):
            raise Exception("Payment failed")

        order.status = "PAID"

        # Step 5: Clear cart
        carts[user] = []

        print(f"✅ Order {oid} placed successfully")

    except Exception as e:
        print("⚠️ Rolling back...", str(e))

        # Rollback
        for item in cart:
            p = item.product
            p.stock += item.qty
            p.reserved += item.qty

        if 'oid' in locals():
            orders.pop(oid, None)

        log("Transaction rolled back")

    finally:
        for item in cart:
            try:
                item.product.lock.release()
            except:
                pass


# ===================== ORDER MANAGEMENT =====================
def view_orders():
    for o in orders.values():
        print(f"{o.oid} | User: {o.user} | ₹{o.total} | {o.status}")


def cancel_order():
    oid = input("Enter Order ID: ")

    if oid not in orders:
        print("❌ Order not found")
        return

    order = orders[oid]

    if order.status == "CANCELLED":
        print("❌ Already cancelled")
        return

    for item in order.items:
        item.product.stock += item.qty

    order.status = "CANCELLED"
    log(f"Order {oid} cancelled")


# ===================== CONCURRENCY TEST =====================
def simulate_concurrent_users():
    def user_task(user, pid, qty):
        product = products[pid]

        with product.lock:
            if product.stock - product.reserved >= qty:
                product.reserved += qty
                print(f"{user} SUCCESS")
            else:
                print(f"{user} FAILED")

    pid = input("Enter Product ID: ")

    t1 = threading.Thread(target=user_task, args=("UserA", pid, 5))
    t2 = threading.Thread(target=user_task, args=("UserB", pid, 5))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


# ===================== LOW STOCK =====================
def low_stock():
    for p in products.values():
        if p.stock <= 2:
            print(f"⚠️ Low stock: {p.name}")


# ===================== LOG VIEW =====================
def view_logs():
    for l in logs:
        print(l)


# ===================== MENU =====================
def menu():
    while True:
        print("\n===== E-COMMERCE ENGINE =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Add to Cart")
        print("4. Remove from Cart")
        print("5. View Cart")
        print("6. Place Order")
        print("7. Cancel Order")
        print("8. View Orders")
        print("9. Low Stock Alert")
        print("10. Simulate Concurrent Users")
        print("11. View Logs")
        print("12. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            add_to_cart()
        elif choice == "4":
            remove_from_cart()
        elif choice == "5":
            view_cart()
        elif choice == "6":
            place_order()
        elif choice == "7":
            cancel_order()
        elif choice == "8":
            view_orders()
        elif choice == "9":
            low_stock()
        elif choice == "10":
            simulate_concurrent_users()
        elif choice == "11":
            view_logs()
        elif choice == "12":
            break
        else:
            print("Invalid choice")


# ===================== RUN =====================
if __name__ == "__main__":
    menu()
