# Farm harvest calculator
# Assignment operator

# Store the harvest in kg from each of the five fields
field1_harvest = 100
field2_harvest = 150
field3_harvest = 200
field4_harvest = 120
field5_harvest = 180

# Calculate the total and average harvest
total = field1_harvest + field2_harvest + field3_harvest + field4_harvest + field5_harvest
average = total / 5

print("Total harvest:", total, "kg")
print("Average harvest:", average, "kg")

# Price per kg of harvest -- calculate total earnings
price_per_kg = 15  # Price in naira
earnings = total * price_per_kg
print("Total earnings:", earnings, "naira")

# Floor division (//) and modulus (%)
# Pack the harvest into bag of 25 kg each
bags = total // 25
leftover = total % 25

print("full bags packed:", bags)
print("leftover harvest:", leftover, "kg")

# Comparison operators (>, < , >=, <=, ==, !=)
# compare this year's harvest with last year's harvest
last_year_harvest = 500
print("is this years harvest better than last year? :", total > last_year_harvest)
print("is this years harvest the same as last year? :", total == last_year_harvest)
print("is this this years harvest greater than or equal to last year? :", total >= last_year_harvest)

# Assignment operators (+=, -=, *=, /=, %=)
# Add a bonus to the total
total += 30  # Add 30 kg bonus
print("after adding bonus, total harvest:", total, "kg")

# Subtract 15kg as seed for next season
total -= 15  # Subtract 15 kg for seeds
print("after subtracting seeds, total harvest:", total, "kg")

# our final bag count after all ajustments
final_bags = total // 25
print("final bag count:", final_bags)