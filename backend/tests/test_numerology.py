import unittest
from app.engines.numerology import (
    birth_and_destiny, chaldean_name, house_number, lo_shu_grid,
    mobile_analysis, personal_year, reduce_number,
)

class NumerologyTests(unittest.TestCase):
    def test_birth_destiny_known_example(self):
        self.assertEqual(birth_and_destiny("1987-10-14"),
                         {"birth_number": 5, "destiny_number": 4})

    def test_lo_shu_counts_include_full_year_digits(self):
        grid = lo_shu_grid("1987-05-14")
        self.assertEqual(grid["counts"]["1"], 2)
        self.assertEqual(grid["counts"]["8"], 1)

    def test_chaldean_mapping(self):
        self.assertEqual(chaldean_name("ABC")["compound_number"], 6)

    def test_house_number(self):
        self.assertEqual(house_number("24A")["root_number"], 6)

    def test_personal_year(self):
        self.assertEqual(personal_year("1987-10-14", 2027)["year"], 2027)

    def test_mobile_rejects_non_ten_digit(self):
        with self.assertRaises(ValueError):
            mobile_analysis("12345", "1987-10-14")

    def test_mobile_pair_classification(self):
        result = mobile_analysis("9123679312", "1987-10-14")
        self.assertEqual(result["pairs"][0], {"pair": "91", "status": "neutral"})

    def test_master_reduction_is_explicit(self):
        self.assertEqual(reduce_number(33, preserve_master=True), 33)
        self.assertEqual(reduce_number(33), 6)

if __name__ == "__main__":
    unittest.main()
