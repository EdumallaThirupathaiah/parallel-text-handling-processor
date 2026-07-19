import unittest

import pandas as pd

from csv_text import extract_text_from_csv


class CsvTextTests(unittest.TestCase):
    def test_prefers_named_text_columns(self):
        dataframe = pd.DataFrame(
            {
                "Tweet Text": ["First post", "Second post"],
                "author_id": [100, 200],
                "metadata": ["ignored", "ignored"],
            }
        )

        self.assertEqual(
            extract_text_from_csv(dataframe),
            "First post\nSecond post",
        )

    def test_falls_back_to_string_columns(self):
        dataframe = pd.DataFrame(
            {
                "body": ["First review", "Second review"],
                "score": [4, 5],
            }
        )

        self.assertEqual(
            extract_text_from_csv(dataframe),
            "First review\nSecond review",
        )

    def test_returns_empty_text_for_numeric_only_csv(self):
        dataframe = pd.DataFrame({"score": [4, 5]})

        self.assertEqual(extract_text_from_csv(dataframe), "")


if __name__ == "__main__":
    unittest.main()
