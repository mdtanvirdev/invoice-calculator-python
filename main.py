print("=" * 40)
print("      Smart Invoice Calculator")
print("=" * 40)

customer = input("Customer Name: ")
amount = float(input("Invoice Amount: $"))

gst = amount * 0.10
total = amount + gst

print("\nInvoice Summary")
print("-" * 30)
print(f"Customer : {customer}")
print(f"Amount   : ${amount:.2f}")
print(f"GST 10%  : ${gst:.2f}")
print(f"Total    : ${total:.2f}")

print("\nThank you for using Smart Invoice Calculator!")