import unittest

import dcspider


class DCSpiderTestCase(unittest.TestCase):
    def test_get_posts(self):
        for post in dcspider.get_posts("pjsekaikr", 1):
            assert post


if __name__ == "__main__":
    unittest.main()
