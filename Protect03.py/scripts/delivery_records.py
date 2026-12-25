import csv
import random

# Origins and Destinations
Customer = ["Ahmed Raza", "Hamza Ali", "Ayesha Khan", "Bilal Ahmed", "Fatima Noor", "Hassan Malik", "Zainab Tariq", "Usman Shah", "Maryam Asif", "Saad Hussain"] 
# statuses of delivery 
Order = ["3 Water Bottles", "5 Water Bottles", "2 Water Bottles", "4 Water Bottles", "6 Water Bottles", "3 Water Bottles", "2 Water Bottles", "7 Water Bottles", "4 Water Bottles", "5 Water Bottles"]

Route = ["Lahore North", "Lahore South", "Lahore East", "Lahore West", "DHA Lahore", "Johar Town", "Model Town", "Bahria Town", "Gulberg", "Valencia Town"]


# Print Headers
print("Customer           ", "Order           ",  "Route")
# Gives new line after headers printed
print()
# Loop for printing 100 random Origins, statuses and Destinations 
for i in range(50):
    print(f"{random.choice(Customer):<15} , {random.choice(Order):<15} ,  {random.choice(Route):<15}")
    

# Loop for printing 100 random Origins, statuses and Destinations 
with open("delivery_records.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Customer", "Order", "Route"])
    
    for i in range(50):
        writer.writerow([random.choice(Customer), random.choice(Order), random.choice(Route)])

