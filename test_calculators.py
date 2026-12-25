import unittest

from calculators import ev_charging, water_supply, mobile_data, printing_cost, cloud_storage


class CalculatorTests(unittest.TestCase):
    def test_ev(self):
        self.assertEqual(ev_charging(80, 50, "fast")["Final amount (₹)"], 480)
        self.assertEqual(ev_charging(100, 50, "normal")["Final amount (₹)"], 550)
        self.assertEqual(ev_charging(80, 100, "ultra"), "Battery is already fully charged.")
        self.assertEqual(ev_charging(80, 101, "normal"), "Invalid charging details.")

    def test_water(self):
        self.assertEqual(water_supply(6000, 1000, "regular")["Discount (₹)"], 0)
        self.assertAlmostEqual(water_supply(6000, 0, "emergency")["Final cost (₹)"], 6480)
        self.assertEqual(water_supply(100, 100, "regular"), "No water required.")
        self.assertEqual(water_supply(100, 101, "regular"), "Invalid water level.")

    def test_mobile(self):
        self.assertEqual(mobile_data(40, "basic")["Total payable (₹)"], 399)
        self.assertEqual(mobile_data(41, "basic")["Total payable (₹)"], 509)
        self.assertEqual(mobile_data(-1, "basic"), "Invalid data usage.")

    def test_printing(self):
        self.assertEqual(printing_cost(500, 10, "pla")["Final cost (₹)"], 1300)
        self.assertAlmostEqual(printing_cost(600, 11, "abs")["Final cost (₹)"], 2114)
        self.assertEqual(printing_cost(0, 1, "pla"), "Invalid printing details.")

    def test_cloud(self):
        self.assertEqual(cloud_storage(500, "business")["Backup fee (₹)"], 0)
        self.assertEqual(cloud_storage(501, "business")["Final monthly amount (₹)"], 1249)
        self.assertEqual(cloud_storage(60, "personal")["Final monthly amount (₹)"], 129)
        self.assertEqual(cloud_storage(-1, "personal"), "Invalid storage usage.")

    def test_invalid_types(self):
        self.assertEqual(ev_charging(50, 20, "unknown"), "Invalid charging details.")
        self.assertEqual(water_supply(10, 0, "unknown"), "Invalid supply type.")
        self.assertEqual(mobile_data(10, "unknown"), "Invalid plan type.")
        self.assertEqual(printing_cost(1, 1, "unknown"), "Invalid material type.")
        self.assertEqual(cloud_storage(1, "unknown"), "Invalid subscription type.")


if __name__ == "__main__":
    unittest.main()
