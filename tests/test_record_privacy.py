"""The experience record never states a money amount. A dollar figure can disclose the revenue of a client."""
import json
import re
import unittest

import context

RECORD = context.REPO_ROOT / "data" / "experiences.json"
MONEY = re.compile(r"[$€£]\s?\d|\d\s?(?:usd|dollars)\b", re.IGNORECASE)


def strings(node) -> list[str]:
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        return [text for value in node.values() for text in strings(value)]
    if isinstance(node, list):
        return [text for value in node for text in strings(value)]
    return []


def money_strings(node) -> list[str]:
    return [text for text in strings(node) if MONEY.search(text)]


class RecordPrivacyTest(unittest.TestCase):
    def test_finds_money_in_nested_strings(self):
        self.assertEqual(money_strings({"a": [{"b": "tracks **$5k** a year"}, "none"]}), ["tracks **$5k** a year"])

    def test_ignores_plain_numbers(self):
        self.assertEqual(money_strings(["10k downloads", "3 agents"]), [])

    def test_record_states_no_money_amount(self):
        self.assertEqual(money_strings(json.loads(RECORD.read_text())), [])


if __name__ == "__main__":
    unittest.main()
