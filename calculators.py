"""Five interactive cost calculators. Run with python calculators.py."""

import math


def ev_charging(capacity, percentage, station):
    rates = {"normal": 8, "fast": 12, "ultra": 16}
    if capacity <= 0 or not 0 <= percentage <= 100 or station not in rates:
        return "Invalid charging details."
    if percentage == 100:
        return "Battery is already fully charged."
    energy = capacity * (100 - percentage) / 100
    cost = energy * rates[station]
    service = 150 if energy > 40 else 0
    return {"Energy required (kWh)": energy, "Charging cost (₹)": cost,
            "Service charge (₹)": service, "Final amount (₹)": cost + service}


def water_supply(capacity, level, supply):
    rates = {"regular": 0.50, "emergency": 1.20}
    if level > capacity or level < 0 or capacity <= 0:
        return "Invalid water level."
    if level == capacity:
        return "No water required."
    if supply not in rates:
        return "Invalid supply type."
    quantity = capacity - level
    cost = quantity * rates[supply]
    discount = cost * 0.10 if quantity > 5000 else 0
    return {"Water required (litres)": quantity, "Original cost (₹)": cost,
            "Discount (₹)": discount, "Final cost (₹)": cost - discount}


def mobile_data(usage, plan):
    plans = {"basic": (20, 199), "standard": (50, 399), "premium": (100, 699)}
    if not isinstance(usage, int) or usage < 0:
        return "Invalid data usage."
    if plan not in plans:
        return "Invalid plan type."
    included, charge = plans[plan]
    extra_gb = max(0, usage - included)
    extra_charge = extra_gb * 10
    penalty = 100 if extra_gb > 20 else 0
    return {"Plan charge (₹)": charge, "Extra data charge (₹)": extra_charge,
            "Penalty (₹)": penalty, "Total payable (₹)": charge + extra_charge + penalty}


def printing_cost(weight, hours, material):
    rates = {"pla": 2, "abs": 3, "resin": 5}
    if weight <= 0 or hours <= 0:
        return "Invalid printing details."
    if material not in rates:
        return "Invalid material type."
    cost = weight * rates[material]
    discount = cost * 0.12 if weight > 500 else 0
    machine = hours * 30
    maintenance = 200 if hours > 10 else 0
    return {"Material cost (₹)": cost, "Discount (₹)": discount,
            "Machine charge (₹)": machine, "Maintenance fee (₹)": maintenance,
            "Final cost (₹)": cost - discount + machine + maintenance}


def cloud_storage(usage, subscription):
    plans = {"personal": (50, 99), "professional": (200, 299), "business": (1000, 999)}
    if usage < 0:
        return "Invalid storage usage."
    if subscription not in plans:
        return "Invalid subscription type."
    included, charge = plans[subscription]
    extra = max(0, usage - included) * 3
    backup = 250 if usage > 500 else 0
    return {"Subscription charge (₹)": charge, "Extra storage charge (₹)": extra,
            "Backup fee (₹)": backup, "Final monthly amount (₹)": charge + extra + backup}


def read_number(prompt, whole=False):
    """Read a finite number; mobile usage must be a whole number."""
    raw = input(prompt).strip()
    value = int(raw) if whole else float(raw)
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    return value


def read_type(prompt):
    return input(prompt).strip().lower()


def main():
    print("1. EV Charging Station Calculator")
    print("2. Water Tank Supply Management")
    print("3. Mobile Data Plan Calculator")
    print("4. 3D Printing Cost Estimator")
    print("5. Cloud Storage Cost Calculator")
    choice = input("Choose a calculator (1-5): ").strip()
    try:
        if choice == "1":
            result = ev_charging(read_number("Battery capacity (kWh): "),
                                 read_number("Current battery percentage: "),
                                 read_type("Station (Normal/Fast/Ultra): "))
        elif choice == "2":
            result = water_supply(read_number("Tank capacity (litres): "),
                                  read_number("Current water level (litres): "),
                                  read_type("Supply (Regular/Emergency): "))
        elif choice == "3":
            result = mobile_data(read_number("Monthly usage (whole GB): ", whole=True),
                                 read_type("Plan (Basic/Standard/Premium): "))
        elif choice == "4":
            result = printing_cost(read_number("Material weight (grams): "),
                                   read_number("Printing time (hours): "),
                                   read_type("Material (PLA/ABS/Resin): "))
        elif choice == "5":
            result = cloud_storage(read_number("Storage usage (GB): "),
                                   read_type("Subscription (Personal/Professional/Business): "))
        else:
            print("Invalid choice.")
            return
    except ValueError:
        print("Invalid number. Enter a whole number for mobile data usage.")
        return
    if isinstance(result, str):
        print(result)
    else:
        for label, value in result.items():
            print(f"{label}: {value:,.2f}")


if __name__ == "__main__":
    main()
