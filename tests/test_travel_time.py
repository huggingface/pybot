import unittest
from unittest.mock import patch

from bot.knowledge import travel


class ExplicitTimeConversion(unittest.TestCase):
    def test_half_hour_offset_carries_into_the_next_hour(self):
        cases = (
            ("3:29pm", "8.59pm"),
            ("3:30pm", "9pm"),
            ("3:45pm", "9.15pm"),
            ("6:45am", "12.15pm"),
            ("6:45pm", "12.15am"),
        )
        with patch.object(travel, "_uk_summer", return_value=False):
            for given, expected in cases:
                with self.subTest(given=given):
                    text = f"what time is it in delhi when it's {given} here?"
                    reply = travel._time_zone({}, {"clean": text})
                    self.assertEqual(reply, f"{given} here is {expected} in Delhi.")

    def test_half_hour_offset_in_uk_summer(self):
        with patch.object(travel, "_uk_summer", return_value=True):
            text = "what time is it in delhi when it's 3:45pm here?"
            reply = travel._time_zone({}, {"clean": text})
            self.assertEqual(reply, "3:45pm here is 8.15pm in Delhi.")
