import datetime
import unittest

from bot import runtime
from bot.memory import user


class BirthYearTests(unittest.TestCase):
    def test_place_before_birth_year(self):
        memory = {}
        runtime.reply("i was born in a village in 1990", memory)
        self.assertEqual(memory.get("born_year"), 1990)
        age = datetime.date.today().year - 1990
        self.assertEqual(int(user(memory)["age"]), age)
        self.assertIn(str(age), runtime.reply("how old am i", memory))

    def test_explicit_age_takes_precedence(self):
        memory = {}
        runtime.reply("i was born in New York City in 1990 and im 35", memory)
        self.assertEqual(memory.get("born_year"), 1990)
        self.assertEqual(int(user(memory)["age"]), 35)

    def test_other_dates_are_not_my_birth_year(self):
        for text in ("my son was born in a village in 2015",
                     "i was born in Rome and moved in 1990",
                     "i was born in Rome then moved in 1990",
                     "i was born in a village. In 1990 I left."):
            with self.subTest(text=text):
                memory = {}
                runtime.reply(text, memory)
                self.assertNotIn("born_year", memory)
