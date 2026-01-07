string1 = "nahIDA"
string2 = "NADO"

#string is convert in UPPER
print(string1.upper())
#string is convert in LOWER
print(string1.lower())

#Check string is upper/lower or not -> True/False
print(string2.isupper())
print(string2.islower())

#Capitalize first character 
print(string1.capitalize())

#title() -> for fisrt letter of every words
print("hello world".title()) 

#isalpha() -> Only alphabets A-z a-z
print("Python".isalpha()) 

# isalnum() -> Alphabets + numbers A-Za-z0-9
print("Python123".isalnum())  

#isdigit() -> Only digits
print("123".isdigit())  # True

#isspace() -> check Only spaces
print("   ".isspace())

#strip() removes any white spaces before and after the string
print("  Rashu ".strip())

#lstrip() -> remove left side white space 
print("  Purva ".lstrip())

#rstrip() -> removes right side white space. 
print("Purva!!!".rstrip("!"))

#replace all occurances of string with another string 
str3 = "Nahida Athanikar"
print(str3.replace("Na", "ZA"))
print(str3.replace("Nahida", "Rashida"))

#split is Converts string to list
print(str3.split()) 

#Join() -> list into string
list1 = ['Nado', 'Attar']
print(" ".join(list1))

# find()
# ➡ Finds index of first occurrence
# ➡ Returns -1 if not found
print("hello".find("e")) 

#Same as find but gives error if not found
print("hello".index("l"))

#Counts occurrences
print("banana".count("a")) 

#startswith() -> Checks starting characters
print("python".startswith("py"))

print("python".endswith("n"))




