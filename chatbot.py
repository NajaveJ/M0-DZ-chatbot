def calculate_price(base_price):
    tax_rate = 0.07
    shipping = 25
    discount = 0.10

    discount_amount = base_price * discount
    discounted_price = base_price - discount_amount

    tax_amount = discounted_price * tax_rate
    final_price = discounted_price + tax_amount + shipping

    return round(final_price, 2)

def chatbot():
    print("Welcome to M0$DZ Designer Store!")
    print("Luxury Fashion for Men, Women, and kids\n")

    name = input("before we start, what is your name?")
    age = input(" Great! and how old are you?")

    print ("f\nNice to meet you, {name}! How can I help you today?\n")

while True:
    print("===== M0$DZ Menu =====")
    print("1. View clothing categories")
    print("2. View price estimates")
    print("3. Calculate final price after tax, shipping and discount")
    print("4. Store information")
    print("5. Exit chatbot")
    print("======================")

    choice = input("\nChoose an option (1-5): ")

if choice == "1":
   print("\nClothing Categories at M0$DZ")
   print("- Men: XS-XXXL (designer tops, bottoms, jackets, accessories, jewelry)")
   print("- Women: XS-XXXL (designer dresses, tops, shoes, accessories, jewelry)")
   print("- Kids: All sizes (designer sets, shoes, jackets)")
   print("\nAll items are exclusive M0$DZ originals.\n")

elif choice == "2":
    print("\nPrice Estimates at M0$DZ:")
    print("- Women's designer clothing $1,500 and higher")
    print("- Men's designer clothing: 1,800 and higher")
    print("- Kids designer clothing: 800 and higher")
    print("-\nAccessories and jewelry vary by collection.\n")

elif choice == "3":
        print("\nPrice Calculator")
        item_type = input("Is this for Men, Women, or Kids? ").lower()

        if item_type == "women":
            base = 1,500
        elif item_type == "men":
            base = 1,800
        elif item_type == "kids":
              base = 800
        else:
            print("Invalid category. Please pick Men, Women, or kids.\n")

            print(f"Base starting price for {item_type.title()}> ${base}")
            final = calculate_price(base)
            print(f"Final Price After Tax, Shipping and 10% Off: ${final}\n")

elif choice == "4":
    print("\nAbout M0$DZ Designer Store")
    print("We are a top of the line desinger brand offering:")
    print("- Luxury Men's clothing")
    print("- High-end Womens fashion")
    print("- Exclusive Kids designer wear")
    print("- Accessories, jewelry, and seasonal releases, sales, discounts")
    print("\nAll sizes XS-XXXL (Men and Women). Worldwide shipping available.\n")

elif choice == "5":
    print("\nThank you For shopping with M0$DZ Designer Store.")
    print("GoodBye, see you next time!")