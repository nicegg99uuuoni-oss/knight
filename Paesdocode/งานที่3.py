incom = float(input("รายรับจากการขายสินค้า: "))
expense = float(input("รายรับอื่น ๆ: "))
balance = float(input("รายจ่ายวัตถุดิบ: "))
other = float(input("รายจ่ายอื่น ๆ: "))

total1 = incom + expense
total2 = balance + expense

print(f"รายรับรวม: {total1:.2f}")
print(f"รายจ่ายรวม: {total2:.2f}")
print(f"รายรับรวม: {incom + expense:.2f}")
print(f"ยอดคงเหลือ: {total1 - total2:.2f}")