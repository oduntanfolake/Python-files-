class Stock:
    Hat_List=[]
    Bag_List = []
    Shoes_List = []
    Television_List = []
    Fan_List = []
    Tables_List = []
    Chairs_List = []
    Books_List = []
    Cream_List = []
    Toothpaste_List = []  
    accessories_list = []
    cutleries_list= []
    Cloth_List = []
    gadget_list = []
    item_List = [Hat_List,Bag_List,Shoes_List,Television_List,Fan_List,Tables_List,Chairs_List,Books_List,Cream_List,Toothpaste_List,Cloth_List,accessories_list,cutleries_list, gadget_list]

    def __init__ (self,item,price,o_d,d_p,n_a):
        self.item = item
        if o_d == False:
           self.price = price
        else:
            new_price = (d_p/100)*price
            price -= new_price
            self.price = price
        self.on_discount = o_d
        self.discount_percent = d_p
        self.number_available =n_a
        self.colours_available = []
        self.colour_amounts = []
        self.store = Store
        
    
    def introduce_self_item(self):
        print(f"So  this is a {self.item} product \n and there is {self.number_available} still available")
        print(f"With a price of #{self.price} Naira")
        print(f"And we have different colours which include - ")
        for colours, amount in zip(self.colours_available,self.colour_amounts):
           if amount > 0:
             print(f"{colours} but only have this {amount} left")
        if self.on_discount == True:
            print(f"and this item is on a discount \n it is {self.discount_percent}% off 🔥🔥")
        return

    def promo(self, disc):
        add_promo = input(f"Enter the name of the item, you want to add discount: ")
        get_item_promo = Store.get_item(add_promo)
        get_item_promo.on_discount = True
        new_discount_percent = disc + get_item_promo.discount_percent
        get_item_promo.discount_percent = new_discount_percent
        discount = new_discount_percent / 100
        New_price = get_item_promo.price - (discount * self.price)
        get_item_promo.price = round(New_price,2)  
        return

    def colour_available(self,colour,amount):
        if colour in self.colour_available:
            for colour, amount in zip(self.colours_available,self.colour_amounts):    
                idx = self.colours_available(colour) #getting the index where the colour is
                amount[idx] = self.colours_available.index(colour) - 1
        else:
            self.colours_available.append(colour)
            self.colour_amounts.append(amount)
            return
    
    def add_to_cart(self, item_name, colour, quantity):
     item = self.store.get_item(item_name)
     idx = item.colours_available.index(colour)
     if item.colour_amounts[idx] < quantity:
        print("Sorry, we don’t have that many left😔.")
        return
    # Deduct from stock and add to cart
     item.colour_amounts[idx] -= quantity
     item.number_available -= quantity
     self.cart.append((item, colour, quantity))
     print(f"Added {quantity} {colour} {item_name}(s) to cart🥰🥳.")

    def add_to_cart2(self,name,col,qty):
       stock = self.store.get_item(name) 
       e_shopping.cart.append((stock,col))
       new_number = self.number_available - qty
       self.number_available = new_number
       for colours, amount in zip(self.colours_available,self.colour_amounts):
           if col in colours:
               idx = self.colours_available(col) #getting the index where the colour is
               amount[idx] = self.colours_available.index(col) - qty
               print(f"{name} added to cart successfully 🥰🥳!")
               
    def remove_to_cart(self,name,col,qty):
        e_shopping.cart.append((name,col))
        new_number = self.number_available + qty
        self.number_available = new_number
        for colours, amount in zip(self.colours_available,self.colour_amounts):
           if col in colours:
               idx = self.colours_available(col) #getting the index where the colour is
               amount[idx] = self.colours_available.index(col) + qty
        print(f"{qty}{name} removed from cart successfully🥲!")

    def Sort_into_Brands(self,Hat_List,Television_List,Bag_List, Shoes_List, Fan_List, Tables_List, Chairs_List, Books_List, Cream_List,Toothpaste_List,Cloth_List,accessories_list, cutleries_list, gadget_list):
        for word in self.item:
            if "hat" in word.lower().strip() or "cap" in word.lower().strip():
              Hat_List.append(word)
              sorting = sorted(Hat_List, key = lambda x:x)
            elif "televi" in word.lower().strip():
                Television_List.append(word)
                sorting = sorted(Television_List, key = lambda x:x)
            elif "bag" in word.lower().strip():
                Bag_List.append(word)
                sorting = sorted(Bag_List, key = lambda x:x)
            elif "shoe" in word.lower() or "slipper" in word.lower().strip() or "scandal" in word.lower().strip() or "boots" in word.lower().strip() or "sneacker" in word.lower().strip() or "crocs" in word.lower().strip():
                Shoes_List.append(word)
                sorting = sorted(Shoes_List, key = lambda x:x)
            elif "fan" in word.lower():
                Fan_List.append(word)
                sorting = sorted(Fan_List, key = lambda x:x)
            elif "table" in word.lower().strip():
                Tables_List.append(word)
                sorting = sorted(Tables_List, key = lambda x:x)
            elif "chair" in word.lower().strip():
                Chairs_List.append(word)
                sorting = sorted(Chairs_List, key = lambda x:x)
            elif "book" in word.lower().strip() or "note" in word.lower().strip():
                Books_List.append(word)
                sorting = sorted(Books_List, key = lambda x:x)
            elif "cream"in word.lower().strip()  or "lotion" in word.lower():
                Cream_List.append(word)
                sorting = sorted(Cream_List, key = lambda x:x)
            elif "tooth" in word.lower().strip():
                Toothpaste_List.append(word)
                sorting = sorted(Toothpaste_List, key = lambda x:x)
            elif "hoody" in word.lower().lower().strip() or "top" in word.lower() or "gown" in word.lower() or "short"in word.lower().strip() or "skirt" in word.lower() or "joggers" in word.lower().strip() or "shirt" in word.lower():
                Cloth_List.append(word)
                sorting = sorted(Cloth_List, key = lambda x:x)
            elif "hair" in word.lower().strip() or "scrunch" in word.lower() or "pin" in word.lower().strip() or "clip" in word.lower() or "bead" in word.lower():
                accessories_list.append(word)
                sorting = sorted(accessories_list, key = lambda x:x)
            elif "spoon" in word.lower() or "fork" in word.lower() or "knife" in word.lower() or "spatula" in word.lower():
                cutleries_list.append(word)
                sorting = sorted(cutleries_list, key = lambda x:x)
            elif "phone" in word.lower() or "laptop" in word.lower() or "headphones" in word.lower() or "electronic" in word.lower().strip():
                gadget_list.append(word)
                sorting = sorted(gadget_list, key = lambda x:x)


class Store:
    def __init__ (self):
        self.items = []
        self.income = 0

    def get_item(self, name):
        """Find and return a Stock object by name."""
        for stock in self.items:
            if stock.item.lower().strip() == name.lower():
                return stock
        return None  # if not found
    
    def search_item(self, name):
        """Find and return a Stock object by name."""
        print(f"here is a list of what we have")
        for stock in self.items:
            if name.lower() in stock.item.lower().strip():
                stock.introduce_self_item()
        return None  # if not found
    
    def view_cart(self,name):
        print(f"{name}'s cart: ")
        for stock, colour in e_shopping.cart:
            print(f"- {stock.item} ({colour}) - ₦{stock.price} \n")
    
    def add_stock(self, name, price, on_discount, discount_percent, number): 
        """Add quantity or create new stock."""
        existing = self.get_item(name) # this makes existing have avaliable that is equal to the the item name (e.g item2)
        if existing:
            # Increase stock for existing product
            existing.number_available += number
            while True:
                add_colour = input(f"Enter the colour of the item, Type 'done' when done: ").lower()
                if add_colour == 'done':
                    break
                add_colour_number = int(input(f"Enter the amount of items that contains that colour: "))
                existing.colour_available(add_colour,add_colour_number)
        else:
            # Create and add new Stock item
            s = Stock(name, price, on_discount, discount_percent, number)
            if on_discount == True:
                new_price = (discount_percent/100)*price
                price -= new_price
            while True:
                add_colour = input(f"Enter the colour of the item, Type 'done' when done: ").lower()
                if add_colour == 'done':
                    break
                add_colour_number = int(input(f"Enter the amount of items that contains that colour: "))
                existing.colour_available(add_colour,add_colour_number)
            self.items.append(s)

    def checkout(self,user_name):
        total = sum(stock.price for stock, _ in e_shopping.cart)
        print(f"{user_name} your Total amount due: ₦{total}")
        # Later you can add payment logic here
        while user_paying != total:
          user_paying = int(input(f"Enter the amount for yor goods which is displayed on the screen: "))
          if user_paying == total:
            self.income += total
            e_shopping.cart.clear()
            break
        else:
           print(f"Invalid input!")
    
    def check_income(self):
       print(F"{self.income} is the amount we have been able to make")

item_1 = Stock("bucket hat", 1000, False, 0, 64)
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
item_60 = Stock("Palmer's Shea Nourish cream", 2500, False, 0, 49) 
item_4 = Stock("vaseline cream", 2999, True, 10, 70)
item_5 = Stock("I can solve It math textbook", 2780,False, 0, 23)
item_6 = Stock("kwuri - plastic chairs (size - small)", 3400, True, 29, 35)
item_61 = Stock("kwuri - plastic chairs (size - medium)", 5900, True, 15, 35)
item_62 = Stock("gracy - plastic chairs (size - small)", 4050, False, 0, 29)
item_63 = Stock("gracy - plastic chairs (size - medium)", 5900, False, 0, 29)
item_64 = Stock("dtdtfcf - plastic chairs (size - medium)", 7850, True, 50, 74)
item_65 = Stock("uinmd - plastic chairs (size - small)", 5700, True, 15, 54)
item_66 = Stock("uinmd - plastic chairs (size - medium)", 7000, True, 25, 54)
item_67 = Stock("yuti7 - plastic chairs (size - medium)", 5500, True, 15, 42)
item_68 = Stock("gracy - plastic chairs & tables (size - small)", 12000, False, 0, 45)
item_69 = Stock("gracy - plastic chairs & tables (size - Medium)", 25000, True, 30, 45)
item_70 = Stock("ythse - plastic tables (size - medium)", 8700, False, 0, 13)
item_71 = Stock("ythse - plastic tables (size - Large)", 16050, False, 0, 43)
item_72 = Stock("ythse - plastic chairs&tables (size - small)", 10050, False, 0, 58)
item_73 = Stock("ythse - plastic chairs&tables (size - medium)", 21050, False, 0, 58)
item_74 = Stock("cylindric Glass table", 50000, False, 0, 48)
item_75 = Stock("retangular Glass table", 50000, True, 6, 65)
item_7 = Stock("cyli Glass table (size - small)", 34000, False, 0, 48)
item_90 = Stock("cyli Glass table (size - medium)", 49000, False, 0, 48)
item_76 = Stock("yhte Manual fan", 950, True, 15, 32)
item_77 = Stock("fytyf Manual fan", 1500, False, 0, 7)
item_78 = Stock("TaigeXin Standing fan (size - small) ", 7630, False, 0, 35)
item_79 = Stock("TaigeXin Standing fan (size - medium)", 13200, False, 0, 32)
item_8 = Stock("kftfty Standing fan(size - small)", 7300, False, 0, 43)
item_80 = Stock("kftfty Standing fan(size - medium)", 13500, True, 15, 56)
item_92 = Stock("hp - school bags", 39500, False, 0, 56)
item_91 = Stock("dtug - school bags (size - small)", 15500, False, 0, 69)
item_93 = Stock("dtug - school bags (size - medium)", 40050, False, 0, 69)
item_94 = Stock("dfef - school bags (size - small)", 17400, False, 0, 28)
item_9 = Stock("dfef - school bags (size - medium)", 45200, True, 45, 74)
item_81 = Stock("Gucci flappy slippers (size - 37)",18300, False, 0, 47)
item_82 = Stock("Gucci flappy slippers (size - 38)",19500, False, 0, 47)
item_10 = Stock("Gucci flappy slippers (size - 39)",20600, False, 0, 47)
item_83 = Stock("Gucci flappy slippers (size - 40)",21300, False, 0, 47)
item_84 = Stock("Gucci flappy slippers (size - 41)",22100, False, 0, 47)
item_85 = Stock("Gucci flappy slippers (size - 42)",22900, False, 0, 47)
item_86 = Stock("Gucci flappy slippers (size - 43)",23400, False, 0, 47)
item_87 = Stock("Gucci flappy slippers (size - 44)",24000, False, 0, 47)
item_88 = Stock("Gucci flappy slippers (size - 45)",24800, False, 0, 47)
item_89 = Stock("Gucci flappy slippers (size - 46)",25200, False, 0, 47)
item11 = Stock("OLG - television (size - medium)", 105400, False,0, 8)
item18 = Stock("OLG - television(size - large)", 132000, False,0, 8)
item19 = Stock("SSW - television(size - large)", 142000, True,0, 8)
item20 = Stock("SSW - television(size - medium)", 115400, True,0, 8)
item12 = Stock("Face cap", 750, False, 0, 91)
item21 = Stock("Oral-B toothpaste (size - medium)", 2300, False, 0, 52)
item13 = Stock("Oral-B toothpaste (size - large)", 4200, False, 0, 52)
item22 = Stock("Louis Vitton - hoody (size - medium)", 5300, True, 20, 66)
item23 = Stock("Louis Vitton - hoody (size - large)", 9970, True, 20, 66)
item24 = Stock("Louis Vitton - hoody (size - very large)", 12200, True, 20, 66)
item25 = Stock("Prada - hoody (size - medium)", 4259, False, 0, 34)
item14 = Stock("Prada - hoody (size - large)", 6400, False, 0, 34)
item26 = Stock("Prada - hoody (size - small)", 3540, False, 0, 34)
item15 = Stock("dswe long, flowery gown (size - Large)", 6870, True, 37, 36)
item27 = Stock("dswe long, flowery gown (size - very Large)", 10200, True, 37, 36)
item28 = Stock("dswe long, flowery gown (size - very very Large)", 15400, True, 37, 36)
item29 = Stock("Sparkling Glass chair", 85740, False, 0, 24)
item16 = Stock("qkwn - squarical Glass chair (size - small)", 53000, False, 0, 24)
item30 = Stock("qkwn - squarical Glass chair (size - medium)", 85740, False, 0, 24)
item31 = Stock("gtytf - circular Glass chair (size - medium)", 90300, True, 29, 35)
item32 = Stock("gtytf - circular Glass chair (size - large)", 14390, False, 0, 34)
item17 = Stock("Ace Traveling Bags (size - very large)", 100060, True, 23, 59)
item33 = Stock("Ace Traveling Bags (size - Large)", 88750, False, 0, 59)
item34 = Stock("weol Traveling Bags (size - medium)", 37060, False, 0, 47)
item_11 = Stock("mic iron spoon (medium-size) ",3400,True , 30, 102)
item_12 = Stock("Itel A70", 140000 ,True ,10,13)
item_13 = Stock("TVS - television (size - large)",204700,False ,0 ,49 )
item_14 = Stock("taigeXin - electronic  (size - small)", 5000,False ,0 ,34)
item_15 = Stock("oraimo - powerbank (20000mha - medium)",21000 , False,0 , 26)
item_16 = Stock("Plastic Cup (size - small)",530, False,0 ,57 )
item_17 = Stock("Gucci handbag (size- big)",32000 ,False ,0 ,26)
item_18 = Stock("Sony Headphones",30000 ,True ,30 , 13)
item_19 = Stock("weiu Headphone",23000 ,False ,0 ,25 )
item_20 = Stock("sali Glass Tables (size - very large)",300000 ,False ,0 ,6 )
item_21 = Stock("oijo Glass chairs (size - small)",25000 ,False ,0 , 19)
item_22 = Stock(" UIHD Ceramic plates (size- medium)",4200, True,50 ,48 )
item_23 = Stock("seifj Iron butter-knife",1340, False,0 ,43)
item_24 = Stock("rjks Iron butter-knife",1000 ,False ,0, 21 )
item_25 = Stock("djao kitchen knife (size -small)",2300 ,True ,5 ,67 )
item_26 = Stock("sik Iron fork",1100 ,False ,0 ,14 )
item_27 = Stock("asjr Top (size-small)",2100, False ,0 ,45)
item_28 = Stock("asjr shirt (size - medium)",4500,False , 0,78 , )
item_29 = Stock("asjr Gown (size - large)",7800, False ,0 ,34 )
item_30 = Stock("huyg Floral-gown (size - small)",2800, False ,0 ,75 )
item_31 = Stock("kgkyu skirt",7000,True ,35 ,93 )
item_32 = Stock("big-big scrunchies (size - medium)",200, False,0 , 209)
item_33 = Stock("ytfj Hairclip (size - very small)",50,False ,0 ,15 )
item_34 = Stock("ytfj dresspin ",500, False ,0 ,53 )
item_35 = Stock("ajknd crystalbeads ", 300,False ,0 ,37 )
item_36 = Stock("Nike Air sneackers (size - 32)",2400 ,False ,0 ,21 )
item_37 = Stock("Adidas sneackers (size - 40)",30000 ,True ,20 ,58 )
item_38 = Stock("PUMA hoody & joggers set (size - very large)",100000 ,True ,25 ,18 )
item_39 = Stock("UGG slippers (size - 45)", 5600,False , 0,5)
item_40 = Stock("Saint Laurent(teva,Keen) scandal (size - 39)",4000 ,True , 50, 101)
item_41 = Stock("Classic (Echo,Crush,Brooklyn) crocs (size - 50)",7000 ,False ,0 ,20 )
item_42 = Stock("Hidden Fact Math textbook",6540 ,False ,0 ,28 )
item_43 = Stock("New school Physics",4300 ,False ,0 ,43 )
item_44 = Stock("Macboook laptop, corei7 ",302050 ,True ,34 ,56 )

colour_list = ["black","white","red", "brown", "yellow","orange", "green","blue","pink"]
my_store = Store()
for itemes in my_store.items:
    Store.items.append(itemes)
    itemes.colours_available.append("black","white","red", "brown", "yellow","orange", "green","blue","pink")
    for numb in itemes.number_available:
        if numb < 10:
            itemes.colour_amounts.append(0,0,0,0,0,0,0,0,0)
            i = 4
            while i > numb:
                itemes.colour_amounts[0] += 1
            i_i = 6
            while i_i > numb > i:
                itemes.colour_amounts[1] += 1
            while 10> numb > i:
                itemes.colour_amounts[5] += 1
        elif 25 < numb >= 10:
            itemes.colour_amounts.append(1,1,1,1,1,1,1,1,1)
            i = 14
            while i > numb:
                itemes.colour_amounts[0] += 1
            i_i = 17
            while i_i > numb > i:
                itemes.colour_amounts[1] += 1
            i_a = 20
            while i_a > numb > i_i:
                itemes.colour_amounts[-2] += 1
            i_b = 23
            while i_b > numb > i_a:
                itemes.colour_amounts[4] += 1
            i_c = 25
            while i_c > numb > i_b:
                itemes.colour_amounts[3] += 1
        elif 50 < numb >= 25:
            itemes.colour_amounts.append(5,3,2,2,1,4,2,4,1)
            i = 29
            while i > numb:
                itemes.colour_amounts[2] += 1
            i_i = 34
            while i_i > numb >= i:
                itemes.colour_amounts[3] += 1
            i_e = 37
            while i_e > numb >= i_i:
                itemes.colour_amounts[3] += 1
            i_b = 41
            while i_b > numb >= i_e:
                itemes.colour_amounts[4] += 1
            i_c = 45
            while i_c > numb >= i_b:
                itemes.colour_amounts[1] += 1
            i_d = 50
            while i_d > numb >= i_c:
                itemes.colour_amounts[-1] += 1
        elif 75 < numb >= 50:
            itemes.colour_amounts.append(2,5,6,8,3,5,4,7,9)
            i = 49
            while i < numb:
                itemes.colour_amounts[0] += 1
            i_i = 58
            while i_i > numb > i:
                itemes.colour_amounts[-3] += 1
            i_a = 62
            while i_a > numb >= i_i:
                itemes.colour_amounts[1] += 1
            i_b = 66
            while i_b > numb >= i_a:
                itemes.colour_amounts[-4] += 1
            i_c = 70
            while i_c > numb >= i_b:
                itemes.colour_amounts[2] += 1
            i_d = 75
            while i_d > numb >= i_c:
                itemes.colour_amounts[4] += 1 
        elif 100 > numb>=75:
            itemes.colour_amounts.append(6,6,5,4,5,7,12,13,14)
            i = 79
            while i > numb:
                itemes.colour_amounts[0] += 1
            i_i = 84
            while i_i > numb >= i:
                itemes.colour_amounts[3] += 1
            i_e = 87
            while i_e > numb >= i_i:
                itemes.colour_amounts[5] += 1
            i_b = 91
            while i_b > numb >= i_e:
                itemes.colour_amounts[4] += 1
            i_c = 95
            while i_c > numb >= i_b:
                itemes.colour_amounts[1] += 1
            i_d = 100
            while i_d > numb >= i_c:
                itemes.colour_amounts[2] += 1
        elif numb>= 100:
            itemes.colour_amounts.append(11,11,11,11,11,11,11,11,11)
            i = 125
            while i > numb:
                itemes.colour_amounts[0] += 1
            i_i = 150
            while i_i > numb >= i:
                itemes.colour_amounts[2] += 1
            i_e = 175
            while i_e > numb >= i_i:
                itemes.colour_amounts[6] += 1
            i_b = 200
            while i_b > numb >= i_e:
                itemes.colour_amounts[4] += 1 
            while numb > i_b:
                itemes.colour_amounts[7] += 1 


class e_shopping:
    def __init__(self):
      self.cart = []
        
    def buy_item(self, item_name):
        # add to the cart list that lives inside Stock
        Stock.Cart.append(item_name)
        print(f"{item_name} added to cart successfully!")
    
    def view_cart(self,name):
        print(f"{name}'s cart: ")
        for stock, colour in self.cart:
            print(f"- {stock.item} ({colour}) - ₦{stock.price} \n")

    def process_buying(username):
     import random
     stock = Stock()
     stock.Sort_into_Brands()
     stock.colours_available
     stock.item
     stock.discount_percent
     stock.number_available
     stock.add_to_cart()
     stock.colour_available()
     stock.introduce_self_item()
     stock.remove_to_cart()
     store = Store()
     store.items
     store.get_item()
     store.search_item()
     store.checkout()
     store.view_cart()
     while True:
      main = input(f"Hi {username}\n Welcome to FBonlineSHOP, where you can get the cheaper goods ever🤩 \nshould we show you the list of items we sell \nor you want to search what you are longing to buy (type 'search' to search) \ntype 'show me' and we would do the need full \nor type 'exit' if u don't want to leave \n:").lower()
      if main == "search":
          looking_item = input(f"Enter the name of the correct spelling of the item you are looking for: ")
          store.search_item(looking_item)
          item_searching = input(f"Which of this would you love to buy,write the brand name correctly and specify the size with it \n:").lower()
          item_getting = store.get_item(item_searching)
          while item_getting != None:
            add_search_item = input(f"Do you want to go back to HOME PAGE (for this type 'home page')\n or add to cart (for this type 'add to cart')").lower()
            if add_search_item.lower().strp() == 'home page':
               break
            elif add_search_item.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item_getting.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item_getting.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item_getting.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item_getting.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item_getting.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item_getting.colours_available:
                               item_getting.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item_getting.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item_getting.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or you want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item_getting.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item_getting.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item_getting.add_to_cart(buy,rand,1)
                                item_getting.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
          else:
              break
      elif main.lower() == 'show me':
        while True:
          print("Hats  - press 1 and we would show you the different brands we have,\nBags  - press 2 and we would show you the different brands we have,\nShoes  - press 3 and we would show you the different brands we have,\nTelevision  - press 4 and we would show you the different brands we have,\nFans  - press 5 and we would show you the different brands we have,\nTables  - press 6 and we would show you the different brands we have,\nChairs  - press 7 and we would show you the different brands we have,\nBooks  - press 8 and we would show you the different brands we have,\nCream  - press 9 and we would show you the different brands we have,\nToothpaste  - press 10 and we would show you the different brands we have,\nCloth  - press 11 and we would show you the different brands we have\nHair accessories  - press 12 and we would show you the different brands we have\nCutleries  - press 13 and we would show you the different brands we have\nGadgets  - press 14 and we would show you the different brands we have")
          choice_number = input(f": ")
          if choice_number == '1':
              print(f"This are the various hats we have")
              for hat in stock.Hat_List:
                  print(f"{hat}")
              print(f"Which of this would you love to buy,write the brand name correctly and specify the size with it")
              buy = input(": ").lower().strip()
              item = store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the various hats we have")
                      for hat in Stock.Hat_List:
                         print(f"{hat}")
                      print(f"Which of this would you love to buy,write the brand name correctly and specify the size with it ")
                      buy = input(": ").lower()
                      item = store.get_item(buy)
                      item.introduce_self_item()
                      back_to_list = input(f"Do you want to go back to the list (for this type 'go back')\n or add to cart (for this type 'add to cart')\n or exit this place (for this type 'exit')")
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
                
          elif choice_number == '2':
              print(f"This are the various bags we have")   
              for bags in Stock.Bag_List:
                  print(f"{bags}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the various hats we have")
                      for bags in Stock.Bag_List:
                         print (f"{bags}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      back_to_list = input(f"Do you want to go back to the list (for this type 'go back')\n or add to cart (for this type 'add to cart')\n or exit this place (for this type 'exit')")
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '3':
              print(f"This are the various shoes we have") 
              for shoes in Stock.Shoes_List:
                  print(f"{shoes}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for shoes in Stock.Shoes_List:
                         print (f"{shoes}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      back_to_list = input(f"Do you want to go back to the list (for this type 'go back')\n or add to cart (for this type 'add to cart')\n or exit this place (for this type 'exit')")
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '4':
              print(f"This are the varous  Televisions we have") 
              for tele in Stock.Television_List:
                  print(f"{tele}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for tele in Stock.Television_List:
                         print(f"{tele}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '5':
              print(f"This are the varous fans we have")
              for fans in Stock.Fan_List:
                  print(f"{fans}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for fans in Stock.Fan_List:
                         print (f"{fans}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
                # Shoes  e,\nTelevision ,\nFans  ,\nTables,\nChairs,\nBooks,\nCream,\nToothpaste ,\nCloth 
          elif choice_number == '6':
              print(f"This are the various Tables we have")
              for tables in Stock.Tables_List:
                  print(f"{tables}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      for tables in Stock.Tables_List:
                          print(f"{tables}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '7':
              print(f"This are the various chairs we have")
              for chairs in Stock.Chairs_List:
                  print(f"{chairs}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for chairs in Stock.Chairs_List:
                         print (f"{chairs}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
               
          elif choice_number == '8':
              print(f"This are the various book we have")
              for books in Stock.Books_List:
                  print(f"{books}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for books in Stock.Books_List:
                         print(f"{books}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
                    
          elif choice_number == '10':
              print(f"This are the various toothpaste we have")
              for t_P in Stock.Toothpaste_List:
                  print(f"{t_P}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for t_P in Stock.Toothpaste_List:
                         print(f"{t_P}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '11':
              print(f"This are the various clothes, tops , dresses, etc. we have")
              for cloth in Stock.Cloth_List:
                  print(f"{cloth}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for cloth in Stock.Cloth_List:
                         print(f"{cloth}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '12':
              print(f"This are the various clothes, tops , dresses, etc. we have")
              for acc in Stock.accessories_list:
                  print(f"{acc}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for acc in Stock.accessories_list:
                         print(f"{acc}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '13':
              print(f"This are the various fork,spoon,knife etc. we have")
              for cut in Stock.cutleries_list:
                  print(f"{cut}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for cut in Stock.cutleries_list:
                         print(f"{cut}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")
          elif choice_number == '14':
              print(f"This are the various phones,laptops,headphones, etc. we have")
              for gadget in Stock.gadget_list:
                  print(f"{gadget}")
              print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
              buy = input(": ").lower()
              item = Store.get_item(buy)
              item.introduce_self_item()
              back_to_list = input(f"Do you want to go back to the list (for this type 'go back') or add to cart (for this type 'add to cart')")
              if back_to_list.lower().strip() == 'go back':
                   while back_to_list == 'go back':
                      print(f"This are the varous hats we have")
                      for cloth in Stock.Cloth_List:
                         print(f"{cloth}")
                      print(f"Which of this would you love to buy, write the brand name correctly and specify the size with it")
                      buy = input(": ").lower()
                      item = Store.get_item(buy)
                      item.introduce_self_item()
                      if back_to_list.lower() == 'exit':
                         break
                   else:
                      break
              elif back_to_list.lower().strip() == 'add to cart':
               print(f"Which colour do you want to buy")
               buy_colour = input(": ").lower()
               while True:
                 if buy_colour in item.colours_available:
                   amount_buy = int(input(f"How many do you want to buy: "))
                   if amount_buy.isdigit():
                     while amount_buy > 1:
                       print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                       same_different = input(": ").lower()
                       if same_different == 'same':
                         item.add_to_cart(buy,buy_colour,amount_buy)
                         break
                       elif same_different == 'different':
                          different_colour = input(f"Enter another colour you want: ").lower()
                          item.add_to_cart(buy,buy_colour,1)
                          if different_colour in item.colours_available:
                             item.add_to_cart(buy,different_colour,1)
                             break
                          else:
                             print(f"Sorry {username} 😔, we don't have the colour you are looking for   ")
                             print(f"Here is a reminder of what colours we have")
                             for colours in item.colour_available:
                                print(f"{colours}")
                             different_colour = input(f"Enter another colour you want: ").lower()
                             if different_colour in item.colours_available:
                               item.add_to_cart(buy,different_colour,1)
                               while True:
                                 see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                 if see_cart == 'yes':
                                    Store.view_cart(username)
                                 elif see_cart == 'no':
                                    break
                                 else:
                                    print(f"you entered another thing, Please Enter yes or no")
                     else:
                        item.add_to_cart(buy,buy_colour,amount_buy)
                        print(f"{amount_buy}{buy} with all {buy_colour} has been added to the cart successfully🥰🥳")
                        see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                        if see_cart == 'yes':
                                    Store.view_cart(username)
                        elif see_cart == 'no':
                                    break
                        else:
                                    print(f"you entered another thing, Please Enter yes or no")
                   else:
                      print(f"Enter in digit (e.g '10','1')")
                 else:
                      print(f"Sorry we don't have the colour you are looking for   ")
                      print(f"Here is a reminder of what colours we have")
                      for colours in item.colour_available:
                          print(f"{colours}")
                      buy_colour = input("Which colour do you want to buy or want any colour (type 'any colour' to get it): ")
                      if buy_colour.lower().strip() == 'any colour':
                         rand = random.choice(item.colour_available)
                         amount_buy = int(input(f"How many do you want to buy: ")).lower()
                         if amount_buy.isdigit():
                           i = 0
                           while i < amount_buy:
                             print(f"Do you want the same colour (type 'same') or different colours (type 'different)")
                             same_different = input(": ").lower()
                             if same_different == 'same':
                                item.add_to_cart(buy,rand,amount_buy)
                             elif same_different == 'different':
                                rando = random.choice(item.colour_available)
                                item.add_to_cart(buy,rand,1)
                                item.add_to_cart(buy,rando,1)
                                see_cart = input(f"Do you want to see your cart, 'yes' or 'no'").lower()
                                if see_cart == 'yes':
                                    Store.view_cart(username)
                                elif see_cart == 'no':
                                    break
                                else:
                                    print(f"you entered another thing, Please Enter yes or no")
                           break
                         else:
                          print(f"Enter in digit (e.g '10','1')")
              else:
                print(f"Invalid input!")

          else:
            go=input(f"Enter a correct number or do you want to go back to the home page (type 'home page' to go back t home page")
            if go.lower().strip() == 'home page':
                break
      else:
          wrong_input = input(f"You enter the wrong input, do you want to  exit the FB_online shop 😔(type 'exit' to exit)")
          if wrong_input.lower().split() == 'exit':
              break
    
              
    name = input(f"PLEASE what's your name☺️: ")
    print(f"Welcome 😁\n Nice to meet you, {name}")
    process_buying(name)
    while True:
      home_page = input(f"Do you want to go back to the homepage (yes/no): ").lower()
      if home_page =='yes':
         process_buying(name)
      elif home_page =='no':
         print(f"Do you want to check out ('yes' or 'no')")
         CHECKING_out = input(f": ").lower()
         if CHECKING_out == 'yes':
            Store.checkout(name)
            break
         elif CHECKING_out == 'no':
            process_buying(name)
         else:
            print(f"You enter the wrong input!")
      else:
       print(f"You enter the wrong input!") 