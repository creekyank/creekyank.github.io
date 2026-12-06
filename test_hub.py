import unittest
from pathlib import Path


class TestToolsHub(unittest.TestCase):
    def test_all_seven_tools_and_kofi_linked(self):
        html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
        for url in (
            "https://creekyank.github.io/bilingual-invoice-studio/",
            "https://creekyank.github.io/messy-csv-excel-cleaner/",
            "https://creekyank.github.io/json-csv-sql-offline-studio/",
            "https://creekyank.github.io/ecommerce-profit-margin-calculator/",
            "https://creekyank.github.io/image-compress-resize-offline/",
            "https://creekyank.github.io/markdown-resume-pdf-offline/",
            "https://creekyank.github.io/regex-cron-jwt-dev-toolbox/",
            "https://ko-fi.com/creekyank/shop",
            "https://ko-fi.com/creekyank",
        ):
            self.assertIn(url, html)


if __name__ == "__main__":
    unittest.main()
