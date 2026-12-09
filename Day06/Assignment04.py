email = "  ARUN.KUMAR@GMAIL.COM  "

clean_email = email.strip()

print("lowercase email", clean_email.lower())
if(clean_email.lower().endswith(".com")):
    print("Correct email ID")

print("Domain used is",clean_email[clean_email.lower().find("@")+1:].lower())

updated_email=clean_email.lower().replace("gmail.com","outlook.com")
print("Updated email is",updated_email)