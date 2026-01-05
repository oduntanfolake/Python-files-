import random

# =====================================================
# 🎁 ITEM CLASS
# =====================================================
class Item:
    """
    Represents an item in the store, handling its name, stock, colours, 
    sizes, and prices (including discount logic).
    """
    
    def __init__(self, name, number_available, colours_with_amounts,
                 sizes_with_prices, on_discount=False, discount_percent=0):

        self.name = name.strip()
        self.number_available = number_available

        # Store colours and how many of each are in stock
        # List of clean, lowercase colour names (e.g., ['black', 'brown'])
        self.colours_available = [c[0].lower().strip() for c in colours_with_amounts]
        # List of stock amounts, corresponding to colours_available (e.g., [40, 24])
        self.colour_amounts = [c[1] for c in colours_with_amounts]

        # Store sizes and corresponding prices
        # List of clean, lowercase size names (e.g., ['small', 'medium'])
        self.sizes_available = [s[0].lower().strip() for s in sizes_with_prices]
        # List of prices, corresponding to sizes_available (e.g., [3500, 4000])
        self.size_prices = [s[1] for s in sizes_with_prices]

        self.on_discount = on_discount
        self.discount_percent = discount_percent

    # 🎲 Choose a random colour if the user types "random"
    def choose_random_colour(self):
        if not self.colours_available:
            return None
        return random.choice(self.colours_available)

    # 🎨 Check if colour exists and return its index
    def has_colour_available(self, colour):
        colour = colour.lower().strip()
        if colour in self.colours_available:
            return self.colours_available.index(colour)
        return -1

    # 📏 Find size (supports fuzzy matching like "smal" → "small")
    def find_size(self, size_query):
        size_query = size_query.lower().strip()
        matches = []
        
        # Look for exact or fuzzy match
        for i in range(len(self.sizes_available)):
            # If the user's query is contained within the size name (e.g., 'm' in 'medium')
            if size_query in self.sizes_available[i]:
                # We return the size name and the corresponding price as a tuple
                matches.append((self.sizes_available[i], self.size_prices[i]))

        # We need to ensure that if there are multiple matches, the exact one comes first
        # But for simplicity and the existing logic, we rely on the purchasing flow 
        # to handle multiple matches.
        return matches

    # 💸 Get price with discount if applied
    def get_price(self, price):
        if self.on_discount:
            return price - (price * (self.discount_percent / 100))
        return price

    # 📦 Deduct stock after purchase
    def remove_stock(self, colour, qty):
        idx = self.colours_available.index(colour)
        self.colour_amounts[idx] -= qty
        self.number_available -= qty

    # 📝 Show details of the item
    def introduce_self(self):
        print("\n===============================")
        print(f"🛍️  ITEM: {self.name}")
        if self.on_discount:
            print(f"💸  DISCOUNT: {self.discount_percent}% OFF!🔥🔥")
        print(f"📦  TOTAL AVAILABLE: {self.number_available}\n")

        print("🎨  COLOURS & STOCK:")
        for c, amt in zip(self.colours_available, self.colour_amounts):
            print(f"  • {c.title()} — {amt} in stock")

    def introduce_self_sizes(self):    
        print("\n📏  SIZES & PRICES:")
        for size, price in zip(self.sizes_available, self.size_prices):
            final_price = self.get_price(price)
            label = f"💥 (discounted)" if final_price != price else ""
            print(f"  • {size.title()} — ₦{final_price:.0f} {label}")
        print("===============================\n")

    def introduce_self_colour(self):
        print("🎨  COLOURS & STOCK:")
        for c, amt in zip(self.colours_available, self.colour_amounts):
            print(f"  • {c.title()} — {amt} in stock")

# =====================================================
# 🏪 STORE CLASS
# =====================================================
class Store:
    def __init__(self):
        self.items = []
        self.cart = []
        self.income = 0

    # ⭐ CRITICAL FIX: The *items syntax allows the function to accept 
    # any number of item arguments, resolving the TypeError.
    def add_item(self, *items):
        for item in items:
            self.items.append(item)

    def list_items(self):
        print("\n✨ AVAILABLE ITEMS IN STORE ✨")
        for i, item in enumerate(self.items, start=1):
            # Find the minimum price for display
            if not item.size_prices:
                 min_price = 0
            else:
                 min_price = min(item.size_prices) 

            if item.on_discount:
                price_display = item.get_price(min_price)
                print(f"{i}. {item.name} — NOW ON {item.discount_percent}% 💥DISCOUNT!💥 to a cheaper amount - ₦{int(price_display)}")
            else:
                print(f"{i}. {item.name} — starting from ₦{min_price}")
        print("\n")

    def search_items(self, keyword):
        keyword = keyword.lower()
        return [item for item in self.items if keyword in item.name.lower()]

    def add_to_cart(self, username, item, colour, size, qty, price):
        total = price * qty
        self.cart.append([username, item, colour, size, qty, price, total])
        print(f"\n✅ Added {qty} x {item.name} ({size.title()}, {colour.title()}) to cart!")

    def view_cart(self, username):
        print("\n🛒 YOUR CART:")
        entries = [e for e in self.cart if e[0].lower() == username.lower()]
        if not entries:
            print("🪹 Cart is empty.\n")
            return
        for user, item, colour, size, qty, price, total in entries:
            print(f"• {qty} x {item.name} ({size}, {colour}) — ₦{total}")
        print("\n")

    def checkout(self, username):
        entries = [e for e in self.cart if e[0].lower() == username.lower()]
        if not entries:
            print("❌ No items to checkout.")
            return
        total = sum(e[6] for e in entries)
        print(f"\n🧾 Checkout Total: ₦{total}")
        paid = input("💳 Enter payment amount: ")
        # Using a safer conversion for payment amount check
        try:
            paid_amount = int(paid)
        except ValueError:
            print("❌ Invalid payment amount. Please enter a number.\n")
            return

        if paid_amount != total:
            print("❌ Payment failed. Amount entered must exactly match total.\n")
            return
            
        for _, item, colour, _, qty, _, _ in entries:
            item.remove_stock(colour, qty)
            
        self.cart = [e for e in self.cart if e[0].lower() != username.lower()]
        self.income += total
        print("✅ Payment complete — Thank you! 🥰\n")

# =====================================================
# 🛒 BUYING PROCESS
# =====================================================
def adding_to_cart(username):
    store.list_items()
    keyword = input("\n--- 🛒 STEP 1: SELECT ITEM ---\n(Type part of name): ").lower()
    matches = store.search_items(keyword)

    if not matches:
        print("❌ No matching items.\n")
        return

    if len(matches) > 1:
        print(f"\nWe found {len(matches)} items:")
        for i, item in enumerate(matches, start=1):
            # FIX 2: Added logic to handle empty size_prices just in case
            min_price = min(item.size_prices) if item.size_prices else 0
            
            print(f"{i}. {item.name} (min ₦{min_price})")
        
        pick = input("Choose number: ")
        if not pick.isdigit() or not (1 <= int(pick) <= len(matches)):
            print("❌ Invalid choice.\n")
            return
        item = matches[int(pick) - 1]
    else:
        item = matches[0]

    item.introduce_self()

    colour = input("🎨 Choose a colour (or type 'random'): ").lower().strip()
    # Check if a random colour was chosen
    if colour in ["any", "random", ""]:
        colour = item.choose_random_colour()
        if colour:
            print(f"🎲 Random colour chosen: **{colour.title()}**")
        else:
            print("❌ No colours available for this item.\n")
            return

    idx = item.has_colour_available(colour)
    if idx == -1:
        print("❌ Colour unavailable.\n")
        return
    
    item.introduce_self_sizes()
    size_query = input("📏 Enter size (short form allowed): ").lower().strip()
    matches = item.find_size(size_query)

    if not matches:
        print("❌ Size not recognized. Check the size list and try again.\n")
        return

    # User input validation and selection for sizes
    if len(matches) > 1:
        print("\nMultiple sizes found:")
        for i, (sz, pr) in enumerate(matches, start=1):
            print(f"{i}. {sz.title()} — ₦{item.get_price(pr):.0f}")
        
        pick = input("Choose number: ")
        if not pick.isdigit() or not (1 <= int(pick) <= len(matches)):
             print("❌ Invalid choice.\n")
             return
             
        size, price = matches[int(pick) - 1]
    else:
        size, price = matches[0]

    qty = input("🧮 How many: ")
    if not qty.isdigit():
        print("❌ Invalid quantity.")
        return
    qty = int(qty)

    if item.colour_amounts[idx] < qty:
        print(f"⚠️ Not enough stock. Only {item.colour_amounts[idx]} available.\n")
        return

    store.add_to_cart(username, item, colour, size, qty, item.get_price(price))

def removing_from_cart(username):
    keyword = input("\n--- 🛒 STEP 1: SELECT ITEM ---\n(Type part of name of the item you want to remove): ").lower()
    matches = store.search_items(keyword)

    if not matches:
        print("❌ No matching items.\n")
        return

    if len(matches) > 1:
        print(f"\nWe found {len(matches)} items:")
        for i, item in enumerate(matches, start=1):
            # FIX 2: Added logic to handle empty size_prices just in case
            min_price = min(item.size_prices) if item.size_prices else 0
            
            print(f"{i}. {item.name} (min ₦{min_price})")
        
        pick = input("Choose number: ")
        if not pick.isdigit() or not (1 <= int(pick) <= len(matches)):
            print("❌ Invalid choice.\n")
            return
        item = matches[int(pick) - 1]
    else:
        item = matches[0]

    item.introduce_self()

    colour = input("🎨 Choose a colour (or type 'random'): ").lower().strip()
    # Check if a random colour was chosen
    if colour in ["any", "random", ""]:
        colour = item.choose_random_colour()
        if colour:
            print(f"🎲 Random colour chosen: **{colour.title()}**")
        else:
            print("❌ No colours available for this item.\n")
            return

    idx = item.has_colour_available(colour)
    if idx == -1:
        print("❌ Colour unavailable.\n")
        return
    
    item.introduce_self_sizes()
    size_query = input("📏 Enter size (short form allowed): ").lower().strip()
    matches = item.find_size(size_query)

    if not matches:
        print("❌ Size not recognized. Check the size list and try again.\n")
        return

    # User input validation and selection for sizes
    if len(matches) > 1:
        print("\nMultiple sizes found:")
        for i, (sz, pr) in enumerate(matches, start=1):
            print(f"{i}. {sz.title()} — ₦{item.get_price(pr):.0f}")
        
        pick = input("Choose number: ")
        if not pick.isdigit() or not (1 <= int(pick) <= len(matches)):
             print("❌ Invalid choice.\n")
             return
             
        size, price = matches[int(pick) - 1]
    else:
        size, price = matches[0]

    qty = input("🧮 How many: ")
    if not qty.isdigit():
        print("❌ Invalid quantity.")
        return
    qty = int(qty)

    if item.colour_amounts[idx] < qty:
        print(f"⚠️ Not enough stock. Only {item.colour_amounts[idx]} available.\n")
        return

    store.add_to_cart(username, item, colour, size, qty, item.get_price(price))


def process_buying(username):
    print(f"\n👋 Hello {username.title()}! Welcome to FB Online Shop 🛍️\n")

    while True:
        print("\nMAIN MENU 🧭")
        print("1️⃣  Show all items")
        print("2️⃣  View item details and good purchasement")
        print("3️⃣  View my cart")
        print("4️⃣  Remove from my cart")
        print("5️⃣  Checkout")
        print("6️⃣  Exit\n")
        choice = input("Pick an option (1-5): ").strip()

        if choice == "1":
            store.list_items()
        elif choice == "2":
            adding_to_cart(username)
        elif choice == "3":
            store.view_cart(username)
        elif choice == "4":
            choice

        elif choice == "5":
            store.checkout(username)
        elif choice == "6":
            print("👋 Goodbye — see you next time! 💖")
            break
        else:
            print("⚠️ Invalid option. Try again.\n")


# =====================================================
# 🧾 DEFINE ITEMS (WITH SIZE PRICES)
# =====================================================

HP_school_bags = Item(
    name="HP - school shoes",
    number_available=64,
    colours_with_amounts=[["black", 40], ["brown", 24],],
    sizes_with_prices=[["small", 3500], ["medium", 4000], ["large", 4200]],
    on_discount=False,
    discount_percent=0,
    )

PLpower_school_bags = Item(
    name="PLpower - school shoes",
    number_available=64,
    colours_with_amounts=[["brown", 24],["black", 6], ["white", 8],["green", 6],["orange",6 ], ["yellow", 6],["pink", 6],["grey",6 ]],
    sizes_with_prices=[["very large", 4800], ["medium", 4000], ["large", 4200]],
    on_discount=True,
    discount_percent=19
)

ADIDAS_sneakers = Item(
    name="Adidas sneakers",
    number_available=47,
    colours_with_amounts=[["white", 15], ["black", 20], ["red", 12]],
    sizes_with_prices=[["38", 6000], ["39", 6200], ["40", 6500], ["41", 6700], ["42", 7000]],
    on_discount=False,
    discount_percent=0
)


Nike_Air_sneakers = Item(
    name="Nike Air sneakers",
    number_available=63,
    colours_with_amounts=[["green", 6], ["black", 20], ["red", 10], ["white", 20], ["orange", 7]],
    sizes_with_prices=[["39", 6400], ["41", 7000], ["42", 7150], ["44", 7400], ["45", 7650], ["46", 7750],["50", 8000],["52", 8300]],
    on_discount=True,
    discount_percent=8
)

hp_laptop = Item(
    name="hp laptop",
    number_available=13,
    colours_with_amounts=[["gray", 5], ["black", 8]],
    sizes_with_prices=[["14-inch", 130000], ["16-inch", 145000]],
    on_discount=True,
    discount_percent=10
)

Mac_laptop = Item(
    name="Macbook laptop",
    number_available=46,
    colours_with_amounts=[["gray", 15], ["black", 31]],
    sizes_with_prices=[["14-inch", 845000], ["16-inch", 9123000]],
    on_discount=True,
    discount_percent=25
)

Dell_laptop = Item(
    name="Dell laptop",
    number_available=16,
    colours_with_amounts=[["gray", 6], ["black", 10]],
    sizes_with_prices=[["14-inch", 125000], ["16-inch", 132000]],
    on_discount=True,
    discount_percent=10
)

iphone9 = Item(
    name="iphone9",
    number_available=20,
    colours_with_amounts=[["black", 8], ["white", 7], ["blue", 5]],
    sizes_with_prices=[["128gb", 112700], ["256gb", 120000], ["512gb", 132400]],
    on_discount=True,
    discount_percent=15
)

iphone10 = Item(
    name="iphone10",
    number_available=45,
    colours_with_amounts=[["black", 10], ["white", 12], ["blue", 11],["red", 12]],
    sizes_with_prices=[["64gb", 210000], ["256gb", 234000], ["512gb", 241700]],
    on_discount=False,
    discount_percent=0
)

iphone13 = Item(
    name="iphone13",
    number_available=29,
    colours_with_amounts=[["grey", 10], ["blue", 15],["red", 4]],
    sizes_with_prices=[["64gb", 360550], ["256gb", 394500], ["512gb", 410400]],
    on_discount=False,
    discount_percent=0
)

iphone16 = Item(
    name="iphone16",
    number_available=34,
    colours_with_amounts=[["pink", 6],["green", 15 ],["orange", 9], ["yellow", 4]],
    sizes_with_prices=[["256gb", 540070], ["512gb", 612400]],
    on_discount=False,
    discount_percent=0
)

iphone16_ProMax = Item(
    name="iphone16 Promax",
    number_available=34,
    colours_with_amounts=[["pink", 6],["green", 15],["orange", 9], ["yellow", 4]],
    sizes_with_prices=[["256gb", 654300], ["512gb", 726150]],
    on_discount=True,
    discount_percent=5
)

iphone17_promax = Item(
    name="iphone17 Promax",
    number_available=17,
    colours_with_amounts=[["white", 7],["pink", 3],["green",2 ],["orange", 4], ["grey", 3]],
    sizes_with_prices=[["64gb",924200 ],["128gb",943080 ],["256gb", 967400], ["512gb", 995300]],
    on_discount=True,
    discount_percent=20
)

itel_A70 = Item(
    name="itel A70",
    number_available=26,
    colours_with_amounts=[["black", 9], ["blue", 5],["green", 7],["gold", 5]],
    sizes_with_prices=[["64gb",99980 ],["128gb", 106400]],
    on_discount=False,
    discount_percent=0
)

itel_P70 = Item(
    name="itel P70",
    number_available=15,
    colours_with_amounts=[["black", 6], ["white", 3],["red", 3],["orange", 2],["grey", 1]],
    sizes_with_prices=[["128gb",130000],["256gb", 154000]],
    on_discount=True,
    discount_percent=10
)

infinix_Hot8 = Item(
    name="infinix HOT8",
    number_available=9,
    colours_with_amounts=[["white", 2], ["blue", 3],["red", 1],["orange", 1], ["yellow", 1],["grey",1 ]],
    sizes_with_prices=[["128gb",97400 ],["256gb", 100300], ["512gb", 120640]],
    on_discount=False,
    discount_percent=0
)

infinix_HOT40 = Item(
    name="infinx HOT40",
    number_available=44,
    colours_with_amounts=[["black", 6], ["white", 8],["green", 6],["orange",6 ], ["yellow", 6],["pink", 6],["grey",6 ]],
    sizes_with_prices=[["64gb",103450],["128gb",112080 ],["256gb", 122740], ["512gb", 134800]],
    on_discount=True,
    discount_percent=12
)

inifinix_POP10 = Item(
    name="infinix POP10",
    number_available=25,
    colours_with_amounts=[["black", 10], ["white", 5], ["blue", 4],["red", 2],["grey", 4]],
    sizes_with_prices=[["128gb",98300]],
    on_discount=False,
    discount_percent=0
)

tecno_CAMON19 = Item(
    name="Tecno Camon19",
    number_available=31,
    colours_with_amounts=[["black", 10], ["white", 2], ["blue", 1],["red", 12],["green", 1],["orange", 1], ["yellow", 1],["pink", 1],["grey", 1]],
    sizes_with_prices=[["64gb",113500],["128gb",123080 ],["256gb", 137400], ["512gb", 145300]],
    on_discount=False,
    discount_percent=0
)

tecno_SPARK9 = Item(
    name="Tecno Spark9",
    number_available=19,
    colours_with_amounts=[["black", 7],["red", 5],["green", 3],["grey", 4]],
    sizes_with_prices=[["64gb",924200 ]],
    on_discount=False,
    discount_percent=0
)

toothpaste_type1 = Item(
    name="closeup toothpaste",
    number_available=36,
    colours_with_amounts=[["white", 36]],
    sizes_with_prices=[["small", 3000], ["medium", 3700]],
)

toothpaste_type3 = Item(
    name="oral-B toothpaste",
    number_available=50,
    colours_with_amounts=[["white", 36],["red", 14]],
    sizes_with_prices=[["small", 3100], ["medium", 3650],["big", 4000]],
    on_discount=True,
    discount_percent=5
)

toothpaste_type2 = Item(
    name="pepsodent toothpaste",
    number_available=23,
    colours_with_amounts=[["white", 1], ["blue", 15], ["orange", 7]],
    sizes_with_prices=[["medium", 3600],["big", 4100]],
    on_discount=False,
    discount_percent=0
)

Versace_tops = Item(
        name = "Versace Tops",
        number_available = 72,
        colours_with_amounts = [["black",10 ], ["white",5 ], ["blue",15],["red", 7],["green", 7],["orange", 12], ["yellow", 5],["pink", 10], ["purple", 8]],
        sizes_with_prices = [["small", 1300],["medium", 2640],["large", 3320 ],["very large", 3900]],
        on_discount = True,
        discount_percent = 29
    )
Versace_shirts = Item(
        name = "Versace T-shirts",
        number_available = 34,
        colours_with_amounts = [["black",7 ], ["white",5 ], ["blue",4],["red", 4],["green", 3],["orange", 1], ["yellow", 3],["pink", 2], ["purple", 5]],
        sizes_with_prices = [["small", 2160],["medium", 2930],["large", 3590 ],["very large", 4280]],
        on_discount = False,
        discount_percent = 0
    )
Versace_sleeveless_tops = Item(
        name = "Versace Sleeveless Tops",
        number_available = 57,
        colours_with_amounts = [["black",13 ], ["blue",9],["red", 9],["orange", 12], ["yellow", 6],["purple", 8]],
        sizes_with_prices = [["medium", 1090],["large", 2450]],
        on_discount = True,
        discount_percent = 29
    )
Prada_tops= Item(
        name = "Prada Tops",
        number_available = 47,
        colours_with_amounts = [["blue", 13],["green",11 ],["orange", 9], ["silver", 4], ["purple", 10]],
        sizes_with_prices = [["very small", 930],["medium", 2870 ],["very large",3690 ]],
        on_discount = False,
        discount_percent = 0
    )
Chanel_Tops = Item(
        name = "Chanel Tops",
        number_available = 63,
        colours_with_amounts = [["black", 20],["red",9 ], ["yellow",11 ],["pink", 11],["grey",6 ], ["silver",6]],
        sizes_with_prices = [["very small", 1010],["small", 1190],["large",3140 ]],
        on_discount = False,
        discount_percent = 0
    )

TVS_television = Item(
        name = "TVS Television",
        number_available = 31,
        colours_with_amounts = [["black", 15 ], ["white",6 ],["grey",9 ], ["silver",1]],
        sizes_with_prices = [["small",50300 ],["medium", 97200],["large",132000 ],["very large",204000 ]],
        on_discount = False,
        discount_percent = 0
)

Polystar_television = Item(
        name = "Polystar Television",
        number_available = 24,
        colours_with_amounts = [["black", 15 ], ["white",6 ],["silver",3]],
        sizes_with_prices = [["very small", 34900 ],["medium", 101800],["large",129900 ],["very large",211000 ]],
        on_discount = False,
        discount_percent = 0
)

Nexus_television = Item(
        name = "Nexus Television",
        number_available = 66,
        colours_with_amounts = [["black", 30 ], ["white", 20 ],["grey",9 ], ["silver",7]],
        sizes_with_prices = [["very small",37300 ],["small",54200 ],["medium", 113000],["large",127800 ],["very large",198700 ]],
        on_discount = True,
        discount_percent = 20
)


TaigeXin_Standingfan= Item(
        name = "Taigexin Standing Fan",
        number_available = 17,
        colours_with_amounts = [["black",6 ], ["white", 5],["red", 2],["silver", 4]],
        sizes_with_prices = [["very small",15400 ],["small",21500 ],["medium", 28400],["large",33600 ],["very large",39980 ]],
        on_discount = True ,
        discount_percent = 17
)

Binatone_Standingfan= Item(
        name = "Binatone Standing Fan",
        number_available = 17,
        colours_with_amounts = [["black",6 ], ["white", 5],["red", 2],["silver", 4]],
        sizes_with_prices = [["very small",14200 ],["small",23000 ],["medium", 26900],["large",31700 ],["very large",41060 ]],
        on_discount = False ,
        discount_percent = 0
)

NewAge_Powerbank = Item(
        name = "NewAge Powerbank",
        number_available = 102,
        colours_with_amounts = [["black", 6 ], ["white",30 ],["orange",2 ],["green", 2],["grey", 3], ["silver", 5],],
        sizes_with_prices = [["10000mhA", 10200 ],["15000mhA",18400 ],["20000mhA",22300 ],["25000mhA", 28600 ],["30000mhA",29300 ],["50000mhA",58200 ],["500000mhA",532000 ]],
        on_discount = True,
        discount_percent =35
)

Oraimo_Powerbank = Item(
        name = "Oraimo Powerbank",
        number_available = 24,
        colours_with_amounts = [["black",14 ], ["white",7 ],["grey", 3]],
        sizes_with_prices = [["10000mhA", 10200 ],["15000mhA",18400 ],["20000mhA",22300 ],["25000mhA", 28600 ],["30000mhA",29300 ],["50000mhA",58200 ],["500000mhA",532000 ]],
        on_discount = False,
        discount_percent =0
)


# =====================================================
# 🚀 RUN APP
# =====================================================
store = Store()

# This method call now works because Store.add_item accepts *items (multiple arguments)
store.add_item(
    hp_laptop, Mac_laptop, toothpaste_type1, toothpaste_type2, toothpaste_type3, 
    tecno_CAMON19, tecno_SPARK9, iphone9, iphone16_ProMax, iphone10, 
    iphone13, iphone16, iphone17_promax, itel_A70, itel_P70, infinix_Hot8, 
    infinix_HOT40, inifinix_POP10, Prada_tops, Chanel_Tops, Versace_tops, 
    Versace_shirts, Versace_sleeveless_tops, PLpower_school_bags, NewAge_Powerbank, 
    Oraimo_Powerbank, Polystar_television, TVS_television, Nexus_television, 
    TaigeXin_Standingfan, Binatone_Standingfan, ADIDAS_sneakers, Nike_Air_sneakers, 
    Dell_laptop, HP_school_bags
)

print("🎉 Welcome to FB ONLINE SHOP 🎉")
name = input("Please enter your name: ")
process_buying(name)


'''= Item()
        name = "",
        number_available = ,
        colours_with_amount = [["black", ], ["white", ], ["blue", ],["red", ],["green", ],["orange", ], ["yellow", ],["pink", ],["grey", ], ["silver"], ["purple", ]],
        size_with_prices = [["very small", ],["small", ],["medium", ],["large", ],["very large", ]],
        on_discount = 
        discount_percent = 0
 = Item(
        name = "",
        number_available = ,
        colours_with_amount = [["black", ], ["white", ], ["blue", ],["red", ],["green", ],["orange", ], ["yellow", ],["pink", ],["grey", ], ["silver"], ["purple", ]],
        size_with_prices = [["very small", ],["small", ],["medium", ],["large", ],["very large", ]],
        on_discount = 
        discount_percent = 0
    )

    = item(
        name = "",
        number_available = ,
        colours_with_amount =  [["black", ], ["white", ], ["blue", ],["red", ],["green", ],["orange", ], ["yellow", ],["pink", ],["grey", ], ["silver"], ["purple", ]]
        size_with_prices = [["26", ], ["27", ], ["28", ],["29", ],["30", ],["31", ]["32", ],["33", ],["34", ],["35", ],["36"],["37", ],["38", ],["39", ], ["40", ],["41", ],["42", ],["43", ],["44", ],["45", ],["46", ],["47", ],["48", ],["49", ],["50", ],["51", ],["52", ],["53", ],["54", ],["55", ]]
    )
 [["black", ], ["white", ], ["blue", ],["red", ],["green", ],["orange", ], ["yellow", ],["pink", ],["grey", ], ["silver"], ["purple", ]],'''

''' item_1 = Stock("bucket hat", 1000, False, 0, 64)
item_2 = Stock("sjeiw sleeveless top (size - small)", 1500, False, 0, 15 )
item_45 = Stock("Adidas sleeveless top (size - medium)", 3000, False, 0, 40)
item_46 = Stock("jkefw sleeveless top (size - small)", 2500, True, 45, 94 )
item_48 = Stock("sjeiw sleeveless top (size - medium)", 4000, False, 0, 39 )
item_47 = Stock("sjeiw sleeveless top (size - large)", 7500, False, 0, 45 )
item_49 = Stock("sjeiw sleeveless top (size - very large)", 10500, True, 67, 39 )
item_50 = Stock("Adidas sleeveless top (size - small)", 2000, False, 0, 40)
item_51 = Stock("Adidas sleeveless top (size - very large)", 7000, False, 0, 40)
item_52 = Stock("jkefw sleeveless top (size - medium)", 3500, False, 0, 24 )
item_53 = Stock("jkefw sleeveless top (size - large)", 5002, True, 5, 64 )
item_54 = Stock("jkefw sleeveless top (size - very very large)", 15000, True, 45, 79 )
item_55 = Stock("heksd sleeveless top (size - very small)", 1200, False, 0, 21 )
item_56 = Stock("heksd sleeveless top (size - small)", 2600, False, 0, 21 )
item_57 = Stock("heksd sleeveless top (size - large)", 6800, False, 0, 21 )
item_58 = Stock("CloseUp toothpaste (size - medium)", 3700, False, 0, 36)
item_3 = Stock("CloseUp toothpaste (size - large)", 5900, False, 0, 36)
item_59 = Stock("Nivea anit-aging lotion", 3400, True, 10, 61)
item_61 = Stock("Nivea skin firming lotion", 4999, True, 10, 70)
item_61 = Stock("Nivea Essentially Enriched lotion", 6400, True, 10, 70)
item_60 = Stock("Palmer's Intense healing cream", 2500, False, 0, 49)
item_60 = Stock("Palmer's cherry blossom cream", 4300, False, 0, 49)
item_60 = Stock("Palmer's Shea Nourish cream", 2500, False, 0, 49)   '''
