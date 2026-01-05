from stores_inbulit import e_shopping

e_shopping()
print(f"Do you want to shop again")
decision = input(": ").lower()
if decision == 'yes':
   e_shopping() 