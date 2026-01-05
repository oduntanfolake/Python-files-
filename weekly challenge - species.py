
Genus_dictionary = {
   "fish": 0, 
    "dolphin": 0, 
    "shark": 0, 
    "whale":0, 
    "sea turtle": 0, 
    "seals": 0, 
    "octopus": 0, 
    "jelly fish": 0, 
    "crabs": 0, 
    "star fish": 0,
    "sea bird": 0}
while True:
   genus = input("which type of sea animal is it (is it fish, octopu,etc.), if there is no more sea animal type 'done': ")
   genus = genus.lower().strip()
   if genus == "done":
      break
   
   if genus in Genus_dictionary:
      Genus_dictionary[genus] += 1
      print(f"We have {Genus_dictionary[genus]} {genus} genuses ")
   else:
      print("please enter a correct sea animal.")

for genuses, amount in Genus_dictionary.items():
   print (f"{genuses} :- {amount}")

print("")
