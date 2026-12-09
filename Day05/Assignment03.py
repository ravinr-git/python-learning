customers = ["arun", "MEERA", "john", "PRIYA", "karthik"]

upcase = [names.upper() for names in customers]
print("Names of all the customers in Uppercase",upcase)

lowcase = [names.lower() for names in customers]
print("Names of all the customers in Lowercase",lowcase)

more_than_4ch = [names for names in customers if len(names)>4]
print("Displaying names that have more than 4 characters",more_than_4ch)

first_letter = [names[0] for names in customers ]
print("First letter of each name",first_letter)