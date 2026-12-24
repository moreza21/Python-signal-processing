import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from signals import SineSignal, SquareSignal, ChirpSignal, FMSignal, NoiseSignal


def main():
    parser = argparse.ArgumentParser(description="OOP Signal Generator & Visualizer")
    parser.add_argument("--save", action="store_true", help="Save plots instead of showing them")
    args = parser.parse_args()

    # Sprint 1: basic signals
    sine = SineSignal(frequency=10)
    square = SquareSignal(frequency=20)

    # Sprint 2: chirp, FM and noise
    chirp = ChirpSignal(start_freq=5, end_freq=100)
    fm = FMSignal(carrier_freq=60, mod_freq=3, deviation=15)
    noise = NoiseSignal(seed=42)

    # Sprint 3: scale and combine signals, then add noise
    combined = 2 * sine + 0.5 * square
    target_snr = 10
    noisy = combined.add_noise(target_snr, seed=42)

    noise_power = np.mean((noisy.samples - combined.samples) ** 2)
    actual_snr = 10 * np.log10(np.mean(combined.samples ** 2) / noise_power)
    print(f"Target SNR: {target_snr} dB")
    print(f"Measured SNR: {actual_snr:.2f} dB")

    examples = [
        ("01_sine", "Sine signal (10 Hz)", sine),
        ("02_square", "Square signal (20 Hz)", square),
        ("03_chirp", "Linear chirp (5 to 100 Hz)", chirp),
        ("04_fm", "FM signal (60 Hz carrier)", fm),
        ("05_noise", "White Gaussian noise", noise),
        ("06_combined", "Combined: 2 x sine + 0.5 x square", combined),
        ("07_noisy", f"Combined signal with {target_snr} dB SNR", noisy),
    ]

    if args.save:
        output = Path(__file__).resolve().parent / "plots"
        output.mkdir(exist_ok=True)

    for filename, title, signal in examples:
        fig = signal.plot(title)
        if args.save:
            fig.savefig(output / (filename + ".png"), dpi=140)
            plt.close(fig)

    if args.save:
        print(f"Plots saved in {output}")
    else:
        plt.show()


if __name__ == "__main__":
    main()
