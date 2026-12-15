import unittest

from devops_bot import bot_status


class TestBotStatus(unittest.TestCase):
    def test_normal_energy_stays_unchanged(self):
        self.assertEqual(
            bot_status("HolbieBot", 50),
            "HolbieBot is online with 50% energy",
        )

    def test_negative_energy_becomes_zero(self):
        self.assertEqual(
            bot_status("HolbieBot", -20),
            "HolbieBot is online with 0% energy",
        )

    def test_energy_above_100_becomes_100(self):
        self.assertEqual(
            bot_status("HolbieBot", 150),
            "HolbieBot is online with 100% energy",
        )
