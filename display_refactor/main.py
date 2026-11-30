import asyncio
from core.app import App
import argparse
import hardware.generic_hardware
import hardware.simulator
import hardware.inky_impression

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--simulate", action="store_true")
    parser.add_argument("--headless", action="store_true")
    args = parser.parse_args()
    if args.headless:
        display = hardware.generic_hardware.Hardware()
    elif args.simulate:
        display = hardware.simulator.Hardware()
    else:
        display = hardware.inky_impression.Hardware()
    app = App(display)
    app.start()

if __name__ == "__main__":
    main()