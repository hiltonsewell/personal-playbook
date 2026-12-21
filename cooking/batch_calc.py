#!/usr/bin/env python3
"""Batch calculator for chocolate egg white oats.

Usage:
  python batch_calc.py                       # oat version, default portions
  python batch_calc.py --version rice        # cream of rice version
  python batch_calc.py --portions 5          # change portion count
  python batch_calc.py --empty 1850 --full 6200   # portion weight from pot weights (g)
"""
import argparse

# ---- EDIT THESE (per portion, grams unless stated) ----
PORTIONS = 7

PER_PORTION = {
    "oat": {
        "Porridge oats": 36,
        "Jumbo oats": 34,
        "Egg whites": 71,
        "Kefir": 143,
        "0% Greek yoghurt": 143,
        "Almond milk (ml)": 100,
        "Cocoa powder": 10,
        "Creatine": 5,      # set to your dose
        "Chia seeds": 5,
        "Ground flax": 5,
        "Blueberries": 57,
        "Raspberries": 50,
    },
    "rice": {
        "Cream of rice": 40,
        "Egg whites": 71,
        "Kefir": 143,
        "0% Greek yoghurt": 143,
        "Almond milk (ml)": 100,
        "Cocoa powder": 10,
        "Creatine": 5,      # set to your dose
        "Chia seeds": 0,    # optional
        "Ground flax": 0,   # optional
        "Blueberries": 57,
        "Raspberries": 50,
    },
}

# ml of cooking water per gram of grain
WATER_RATIO = {"oat": 4.4, "rice": 5.0}
GRAIN = {"oat": "Porridge oats", "rice": "Cream of rice"}
# -------------------------------------------------------


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--version", choices=["oat", "rice"], default="oat")
    p.add_argument("--portions", type=int, default=PORTIONS)
    p.add_argument("--empty", type=float, help="empty pot weight (g)")
    p.add_argument("--full", type=float, help="full pot weight (g), before berries")
    a = p.parse_args()

    items = PER_PORTION[a.version]
    print(f"\n{a.version.upper()} version, {a.portions} portions\n")
    for name, qty in items.items():
        if qty:
            unit = "ml" if "(ml)" in name else "g"
            print(f"  {name.replace(' (ml)', ''):<20} {qty * a.portions:>7.0f} {unit}")

    grain_total = items[GRAIN[a.version]] * a.portions
    water = grain_total * WATER_RATIO[a.version]
    print(f"  {'Cooking water':<20} {water:>7.0f} ml  (ratio {WATER_RATIO[a.version]} ml/g)")
    print("  Salt                 pinch")

    if a.empty is not None and a.full is not None:
        mix = a.full - a.empty
        print(f"\nMix in pot: {mix:.0f} g")
        print(f"Portion weight (before berries): {mix / a.portions:.0f} g each\n")
    else:
        print("\nAdd --empty and --full (grams) to get the portion weight.\n")


if __name__ == "__main__":
    main()
