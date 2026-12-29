
def weekly_summary(days, orders):
    total_orders = sum(orders)
    average_orders = round(total_orders / len(orders), 2)

    busiest_index = orders.index(max(orders))
    busiest_day = days[busiest_index]

    return total_orders, average_orders, busiest_day


def delivery_charge(distance):
    return 20 + (3.6 * distance)


def tiffin_report(days, orders, price=80, discount_rate=0.0):

    total_orders, average_orders, busiest_day = weekly_summary(days, orders)

    revenue = total_orders * price
    discounted_revenue = revenue * (1 - discount_rate)

    charge_for_5_km = delivery_charge(5)
    total_delivery_fees = total_orders * charge_for_5_km

    print("Total Orders:", total_orders)
    print("Average Orders:", average_orders)
    print("Busiest Day:", busiest_day)
    print("Revenue after discount:", discounted_revenue)
    print("Total delivery fees:", round(total_delivery_fees))

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
orders = [30, 40, 35, 50, 45, 60, 25]

print("Default report:")
tiffin_report(days, orders)

print("\nReport with 10% discount:")
tiffin_report(days, orders, discount_rate=0.1)
