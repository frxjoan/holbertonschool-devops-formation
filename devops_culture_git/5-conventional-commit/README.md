# HolbieBot

HolbieBot is a small Python maintenance bot for the Conventional Commits exercise. It displays the bot's status and simulates starting a deployment by returning `Deployment started`. It does not deploy anything.

## Run the bot

Python 3 is the only requirement. From this directory, run:

```bash
python3 devops_bot.py
```

Expected output:

```text
HolbieBot is online with 100% energy
Deployment started
HolbieBot is online with 100% energy
HolbieBot is online with 0% energy
```

## Energy validation and tests

`bot_status(name, energy)` uses `validate_energy(energy)` to clamp the energy to the inclusive range 0–100. Values in range stay unchanged, values below zero become 0, and values above 100 become 100.

From this directory, run the three unit tests with Python's built-in `unittest` module:

```bash
python3 -m unittest
```

The tests in [`test_devops_bot.py`](test_devops_bot.py) cover an in-range value (`50`), a negative value (`-20`), and a value above 100 (`150`).
