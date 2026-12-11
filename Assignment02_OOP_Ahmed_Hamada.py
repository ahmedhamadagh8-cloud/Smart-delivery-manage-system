"""
OOP Assignment 02 - Smart Delivery Management System
Student: Ahmed Hamada Saif Eleslam Elgharbawy
Code: 24020025
Benha National University
"""

class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    @property
    def tracking_code(self):
        return self._tracking_code

    @tracking_code.setter
    def tracking_code(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Tracking code cannot be empty.")
        self._tracking_code = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description cannot be empty.")
        self._description = value.strip()

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self._delivery_fee = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination cannot be empty.")
        self._destination = value.strip()

    @property
    def delivery_address(self):
        return self._delivery_address

    @delivery_address.setter
    def delivery_address(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Delivery address cannot be empty.")
        self._delivery_address = value.strip()

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5

    def update_delivery_fee(self, new_fee):
        self.delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description   : {self.description}")
        print(f"Weight        : {self.weight:g} KG")
        print(f"Delivery Fee  : {self.delivery_fee:g} EGP")
        print(f"Destination   : {self.destination}")
        print(f"Address       : {self.delivery_address}")
        print(f"Estimated Cost: {self.estimated_cost:g} EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("\n--- Standard Shipment ---")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, *args, extra_fee, **kwargs):
        super().__init__(*args, **kwargs)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Extra fee cannot be negative.")
        self._extra_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.extra_fee

    def print_shipment(self):
        print("\n--- Express Shipment ---")
        super().print_shipment()
        print(f"Extra Fee     : {self.extra_fee:g} EGP")
        print(f"Estimated Cost: {self.estimated_cost:g} EGP")


class InternationalShipment(Shipment):
    def __init__(self, *args, destination_country, customs_fee, **kwargs):
        super().__init__(*args, **kwargs)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination country cannot be empty.")
        self._destination_country = value.strip()

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Customs fee cannot be negative.")
        self._customs_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.customs_fee

    def print_shipment(self):
        print("\n--- International Shipment ---")
        super().print_shipment()
        print(f"Destination Country: {self.destination_country}")
        print(f"Customs Fee        : {self.customs_fee:g} EGP")
        print(f"Estimated Cost     : {self.estimated_cost:g} EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        if not isinstance(center_name, str) or not center_name.strip():
            raise ValueError("Center name cannot be empty.")
        self.center_name = center_name.strip()
        self.__shipments = []

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.__shipments[key]
        if isinstance(key, str):
            for shipment in self.__shipments:
                if shipment.tracking_code == key:
                    return shipment
            return None
        raise TypeError("Use an index or tracking code.")

    def add_shipment(self, shipment):
        if not isinstance(shipment, Shipment) or len(self.__shipments) >= 20:
            return False
        if self[shipment.tracking_code] is not None:
            return False
        self.__shipments.append(shipment)
        return True

    def remove_shipment(self, tracking_code):
        for i, shipment in enumerate(self.__shipments):
            if shipment.tracking_code == tracking_code:
                del self.__shipments[i]
                return True
        return False

    def print_all_shipments(self):
        print("\n" + "=" * 40)
        print(f"Delivery Center: {self.center_name}")
        print("=" * 40)
        if not self.__shipments:
            print("No shipments in this center.")
        for shipment in self.__shipments:
            shipment.print_shipment()
            print("-" * 40)


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Value cannot be empty.")


def read_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0 if allow_zero else value > 0:
                return value
        except ValueError:
            pass
        print("Invalid number. Please try again.")


def read_common_data(kind):
    print(f"\nEnter {kind} shipment data:")
    return {
        "tracking_code": read_text("Tracking code: "),
        "description": read_text("Description: "),
        "weight": read_number("Weight (KG): "),
        "delivery_fee": read_number("Delivery fee (EGP): "),
        "destination": read_text("Destination: "),
        "delivery_address": read_text("Delivery address: ")
    }


def main():
    print("SMART DELIVERY MANAGEMENT SYSTEM")
    center = DeliveryCenter(read_text("Enter Delivery Center Name: "))

    data = read_common_data("Standard")
    standard = StandardShipment(**data)
    print("Shipment Added Successfully." if center.add_shipment(standard)
          else "Could not add shipment.")

    data = read_common_data("Express")
    express = ExpressShipment(**data, extra_fee=read_number("Extra fee: ", True))
    print("Shipment Added Successfully." if center.add_shipment(express)
          else "Could not add shipment.")

    data = read_common_data("International")
    international = InternationalShipment(
        **data,
        destination_country=read_text("Destination country: "),
        customs_fee=read_number("Customs fee: ", True)
    )
    print("Shipment Added Successfully." if center.add_shipment(international)
          else "Could not add shipment.")

    center.print_all_shipments()

    search_code = read_text("\nEnter tracking code to search: ")
    found = center[search_code]
    if found:
        print("Shipment Found:")
        found.print_shipment()
    else:
        print("Shipment Not Found.")

    remove_code = read_text("\nEnter tracking code to remove: ")
    print("Shipment Removed Successfully." if center.remove_shipment(remove_code)
          else "Shipment Not Found.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()
