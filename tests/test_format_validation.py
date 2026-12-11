"""Regression tests for JSON Schema format validation."""

import unittest

from jsonschema import Draft202012Validator, FormatChecker


class DateTimeFormatValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = FormatChecker()
        self.validator = Draft202012Validator(
            {"type": "string", "format": "date-time"},
            format_checker=self.checker,
        )

    def test_date_time_checker_is_registered(self) -> None:
        self.assertIn(
            "date-time",
            self.checker.checkers,
            "Install rfc3339-validator so date-time formats are actually checked.",
        )

    def test_malformed_date_times_are_rejected(self) -> None:
        for value in ("not-a-timestamp", "yesterday-ish", "whenever"):
            with self.subTest(value=value):
                self.assertFalse(self.validator.is_valid(value))

    def test_rfc3339_timestamp_is_accepted(self) -> None:
        self.assertTrue(self.validator.is_valid("2026-12-11T18:30:00Z"))


if __name__ == "__main__":
    unittest.main()
