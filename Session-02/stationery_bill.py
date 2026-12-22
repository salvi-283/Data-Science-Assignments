
"""
Name: Salvi Patel
Date: 22 December 2026
Stationery Shop: Smart Stationery Store
"""


notebook_qty = 5
notebook_rate = 62
notebook_amount = notebook_qty * notebook_rate

print("Notebook Amount:", notebook_amount)

pen_box_qty = 2
pen_box_rate = 148
pen_box_amount = pen_box_qty * pen_box_rate
print("Pen Box Amount:", pen_box_amount)

file_qty = 1
file_rate = 165
file_amount = file_qty * file_rate

print("File Amount:", file_amount)


subtotal = notebook_amount + pen_box_amount + file_amount
print("Subtotal:", subtotal)

discount_rate = 0.05
discount_amount = subtotal * discount_rate
print("Discount Amount:", discount_amount)

discounted_amount = subtotal - discount_amount

gst_rate = 0.05
gst_amount = discounted_amount * gst_rate
print("GST Amount:", gst_amount)

final_bill = discounted_amount + gst_amount
print("Final Bill:", final_bill)

notebook_rate = 64
notebook_amount = notebook_qty * notebook_rate

subtotal = notebook_amount + pen_box_amount + file_amount

discount_amount = subtotal * discount_rate
discounted_amount = subtotal - discount_amount

gst_amount = discounted_amount * gst_rate

# Recalculate final bill
final_bill = discounted_amount + gst_amount
print("Updated Final Bill:", final_bill)

bill_status = 0
print("Bill Status:", bill_status)

bill_status = "PAID"
print("Updated Bill Status:", bill_status)

