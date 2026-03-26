class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_item(self, item, price, quantity):
        if item in self.cart:
            self.cart[item]['quantity'] += quantity
        else:
            self.cart[item] = {'price': price, 'quantity': quantity}
        print(f"{item} added to cart!\n")

    def remove_item(self, item):
        if item in self.cart:
            del self.cart[item]
            print(f"{item} removed!\n")
        else:
            print("Item not found!\n")

    def calculate_total(self):
        total = 0
        for item, details in self.cart.items():
            total += details['price'] * details['quantity']
        return total

    def view_cart(self):
        if not self.cart:
            print("Cart is empty.\n")
            return
        
        print("\n--- Shopping Cart ---")
        for item, details in self.cart.items():
            print(f"{item} - ₹{details['price']} x {details['quantity']}")
        
        print(f"Total: ₹{self.calculate_total()}\n")



class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(" Insufficient balance!")
            return False
        else:
            self.balance -= amount
            print(f"Payment successful! Remaining balance: ₹{self.balance}")
            return True



cart = ShoppingCart()
account = BankAccount(1000)   

while True:
    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. View Cart")
    print("4. Deposit Money")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        item = input("Enter item name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        cart.add_item(item, price, quantity)

    elif choice == '2':
        item = input("Enter item to remove: ")
        cart.remove_item(item)

    elif choice == '3':
        cart.view_cart()

    elif choice == '4':
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)

    elif choice == '5':
        total = cart.calculate_total()
        print(f"Total amount to pay: ₹{total}")
        
        if account.withdraw(total):
            print("Order placed successfully!")
            cart.cart.clear()   # empty cart after payment

    elif choice == '6':
        print("Thank you! ")
        break

    else:
        print("Invalid choice!")