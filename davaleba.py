# ============================================
# დავალება 1: ფაქტორიალის გამოთვლა
# ============================================
print("=" * 50)
print("დავალება 1: ფაქტორიალი")
print("=" * 50)

number = int(input("შეიყვანეთ რიცხვი ფაქტორიალის გამოსათვლელად: "))
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print(f"{number}! = {factorial}")


# ============================================
# დავალება 2: გამრავლების ტაბულა
# ============================================
print("\n" + "=" * 50)
print("დავალება 2: გამრავლების ტაბულა")
print("=" * 50 + "\n")

for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} * {j} = {i * j}")


# ============================================
# დავალება 3: გადასახადის სისტემა
# ============================================
print("\n" + "=" * 50)
print("დავალება 3: გადასახადის სისტემა")
print("=" * 50)

service_cost = 50
remaining_payment = service_cost
valid_notes = [5, 10, 20]

print(f"\nგადასახადი: {service_cost} ლარი")
print(f"მიღებული კუპიურები: {valid_notes}")

while remaining_payment > 0:
    note = int(input(f"\nModalobით, შეიტანეთ კუპიურა (დარჩენილი: {remaining_payment} ლარი): "))
    
    if note not in valid_notes:
        print(f"⚠️  შეიტანეთ ვალიდური კუპიურა (5, 10 ან 20 ლარი)!")
        continue
    
    remaining_payment -= note
    
    if remaining_payment > 0:
        print(f"✓ კუპიურა მიიღეს! დარჩენილი გადასახდელი: {remaining_payment} ლარი")
    else:
        change = abs(remaining_payment)
        print(f"✓ აღიქვა! გადასახადი დაფარულია!")
        if change > 0:
            print(f"ხურდა: {change} ლარი")
        else:
            print("ხურდა არ არის")

print("\nשיום დასრულდა!")
