prices = (1200,1500,1600,1800)
total_price = sum(prices)
print("The total sum is:", total_price)
#Password analyser

def analyze_password(password):
    uppercase = sum(1 for c in password if c.isupper())
    lowercase = sum(1 for c in password if c.islower())
    digits = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if not c.isalnum())

    return {
        "Total Length": len(password),
        "Uppercase": uppercase,
        "Lowercase": lowercase,
        "Digits": digits,
        "Special Characters": special,
    }


# Input Password
pwd = "bPBhavitesh@8143465150#"
analysis = analyze_password(pwd)

print(f"--- Password Analysis for: {pwd} ---")
for category, count in analysis.items():
    print(f"{category}: {count}")
