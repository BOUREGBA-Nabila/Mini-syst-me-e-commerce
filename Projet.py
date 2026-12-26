import json

# LOAD DATA
def load_data(filename) -> list:
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except:
        return []



# SAVE DATA
def save_data(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)




# INITIALIZE PRODUCTS
def initialize_products():

    products = load_data("products.json")

    if products == []:
        products = [
            {"id": 1, "name": "laptop", "prix": 800},
            {"id": 2, "name": "Phone", "prix": 400},
            {"id": 3, "name": "Headphone", "prix": 100},
            {"id": 4, "name": "Keyboard", "prix": 50},
            {"id": 5, "name": "Mouse", "prix": 30}
        ]
        save_data("products.json", products)
    return load_data("products.json")




# INITIALIZE CART
def initialize_cart():

    cart = load_data("cart.json")

    if cart == []:
        save_data("cart.json", [])

    return load_data("cart.json")




# DISPLAY PRODUCTS

def display_products(products):
    print("\n=== PRODUCTS ===")
    for p in products:
        print(f"{p['id']} - {p['name']} - ${p['prix']}")




# ADD PRODUCT (ADMIN)

def add_product(products):

    name = input("Nom produit: ")

    try:
        prix = float(input("Prix produit: "))
    except:
        return "Invalid price"

    if len(products) == 0:
        new_id = 1
    else:
        new_id = products[-1]["id"] + 1

    products.append({
        "id": new_id,
        "name": name,
        "prix": prix
    })

    save_data("products.json", products)
    return "Produit ajouté"


# ADD TO CART

def add_to_cart(cart, product_id, qty):

    for c in cart:
        if c["id"] == product_id:
            c["qty"] += qty
            save_data("cart.json", cart)
            return "Quantité mise à jour"

    cart.append({
        "id": product_id,
        "qty": qty
    })

    save_data("cart.json", cart)
    return "Added to cart."


# DISPLAY CART

def display_cart(cart, products):

    if len(cart) == 0:
        return "Panier vide"

    total = 0
    result = "\n=== YOUR CART ===\n"

    for c in cart:
        for p in products:
            if p["id"] == c["id"]:
                n = p["prix"] * c["qty"]
                total += n
                result += f"{p['name']} x{c['qty']} = ${n}\n"

    result += f"TOTAL = ${total}"
    return result


# REMOVE FROM CART

def remove_from_cart(cart, product_id):

    for c in cart:
        if c["id"] == product_id:
            cart.remove(c)
            save_data("cart.json", cart)
            return "Produit supprimé"

    return "Produit introuvable"


# CHECKOUT

def checkout(cart, products):

    if len(cart) == 0:
        return "Panier vide"

    print(display_cart(cart, products))

    choice = input("Confirmer commande ? (oui/non): ")

    if choice == "oui":
        cart.clear()
        save_data("cart.json", cart)
        return "Commande validée"
    else:
        return "Commande annulée"



# MENU

def Menu_principal():
    print("\n====== MINI E-COMMERCE ======")
    print("1. Show Products")
    print("2. Add Product to Cart")
    print("3. Show cart")
    print("4. Remove Product From Cart")
    print("5. Checkout")
    print("6. Add new product(Admin)")
    print("7. Exit")




# LOAD INITIAL DATA

products = initialize_products()
cart = initialize_cart()



# MAIN PROGRAM

while True:

    Menu_principal()

    try:
        choice = int(input("Choose an option : "))
    except:
        print("Invalid input")
        continue

    if choice == 1:
        display_products(products)

    elif choice == 2:

        try:
            product_id = int(input("Product ID: "))
            qty = int(input("Quantity: "))
            print(add_to_cart(cart, product_id, qty))
        except:
            print("Invalid input")

    elif choice == 3:
        print(display_cart(cart, products))

    elif choice == 4:

        try:
            product_id = int(input("ID to remove: "))
            print(remove_from_cart(cart, product_id))
        except:
            print("Invalid input")

    elif choice == 5:
        print(checkout(cart, products))

    elif choice == 6:
        print(add_product(products))

    elif choice == 7:
        break

    else:
        print("Invalid choice")