import numpy as np
import matplotlib.pyplot as plt


class Signal:
    """Base class for all signals, including combined signals."""

    def __init__(self, sample_rate=1000, duration=1.0):
        if sample_rate <= 0 or duration <= 0:
            raise ValueError("Sample rate and duration must be positive.")

        n = int(round(sample_rate * duration))
        if n < 2:
            raise ValueError("A signal needs at least two samples.")

        self.sample_rate = sample_rate
        self.duration = n / sample_rate
        self.time = np.arange(n) / sample_rate
        self.samples = np.zeros(n)

    def check_frequency(self, frequency):
        if not 0 <= frequency < self.sample_rate / 2:
            raise ValueError("Frequency must be below half the sample rate.")

    def _new_signal(self, samples):
        result = Signal(self.sample_rate, self.duration)
        result.samples = samples
        return result

    def __add__(self, other):
        if not isinstance(other, Signal):
            return NotImplemented
        if (self.sample_rate != other.sample_rate or
                len(self.samples) != len(other.samples)):
            raise ValueError("Signals must have the same sampling grid.")
        return self._new_signal(self.samples + other.samples)

    def __mul__(self, factor):
        if not np.isscalar(factor) or not np.isrealobj(factor):
            return NotImplemented
        return self._new_signal(self.samples * factor)

    def __rmul__(self, factor):
        return self * factor

    def spectrum(self):
        n = len(self.samples)
        frequencies = np.fft.rfftfreq(n, d=1 / self.sample_rate)
        magnitude = np.abs(np.fft.rfft(self.samples)) / n

        # Double the positive frequencies, except DC and the Nyquist bin.
        if n % 2 == 0:
            magnitude[1:-1] *= 2
        else:
            magnitude[1:] *= 2
        return frequencies, magnitude

    def add_noise(self, snr_db, seed=None):
        signal_power = np.mean(self.samples ** 2)
        if signal_power == 0:
            raise ValueError("SNR is undefined for a zero-power signal.")
        if not np.isfinite(snr_db):
            raise ValueError("SNR must be a finite number.")

        # Scale the generated noise to the requested power.
        noise_power = signal_power * 10.0 ** (-snr_db / 10.0)
        noise = NoiseSignal(self.sample_rate, self.duration, seed=seed)
        noise.samples -= np.mean(noise.samples)
        current_power = np.mean(noise.samples ** 2)
        noise.samples *= np.sqrt(noise_power / current_power)
        return self + noise

    def plot(self, title="Signal"):
        frequencies, magnitude = self.spectrum()
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 5.5))
        fig.suptitle(title)

        ax1.plot(self.time, self.samples, linewidth=1)
        ax1.set_title("Time domain")
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Amplitude")
        ax1.grid(True, alpha=0.3)

        ax2.plot(frequencies, magnitude, linewidth=1)
        ax2.set_title("Frequency domain")
        ax2.set_xlabel("Frequency (Hz)")
        ax2.set_ylabel("Magnitude")
        ax2.grid(True, alpha=0.3)

        fig.tight_layout()
        return fig


class SineSignal(Signal):
    def __init__(self, frequency, amplitude=1.0, sample_rate=1000,
                 duration=1.0, phase=0.0):
        super().__init__(sample_rate, duration)
        self.check_frequency(frequency)
        self.samples = amplitude * np.sin(2 * np.pi * frequency * self.time + phase)


class SquareSignal(Signal):
    def __init__(self, frequency, amplitude=1.0, sample_rate=1000,
                 duration=1.0, phase=0.0):
        super().__init__(sample_rate, duration)
        self.check_frequency(frequency)
        cycle = (frequency * self.time + phase / (2 * np.pi)) % 1
        self.samples = np.where(cycle < 0.5, amplitude, -amplitude)


class ChirpSignal(Signal):
    def __init__(self, start_freq, end_freq, amplitude=1.0,
                 sample_rate=1000, duration=1.0):
        super().__init__(sample_rate, duration)
        self.check_frequency(start_freq)
        self.check_frequency(end_freq)
        rate = (end_freq - start_freq) / self.duration
        phase = 2 * np.pi * (start_freq * self.time + 0.5 * rate * self.time ** 2)
        self.samples = amplitude * np.sin(phase)


class FMSignal(Signal):
    def __init__(self, carrier_freq, mod_freq, deviation, amplitude=1.0,
                 sample_rate=1000, duration=1.0):
        super().__init__(sample_rate, duration)
        self.check_frequency(carrier_freq)
        self.check_frequency(mod_freq)
        if mod_freq == 0 or deviation < 0:
            raise ValueError("FM needs a positive modulating frequency and nonnegative deviation.")
        beta = deviation / mod_freq
        phase = 2 * np.pi * carrier_freq * self.time
        phase += beta * np.sin(2 * np.pi * mod_freq * self.time)
        self.samples = amplitude * np.sin(phase)


class NoiseSignal(Signal):
    def __init__(self, sample_rate=1000, duration=1.0, amplitude=1.0, seed=None):
        super().__init__(sample_rate, duration)
        if amplitude < 0:
            raise ValueError("Noise amplitude (standard deviation) cannot be negative.")
        rng = np.random.default_rng(seed)
        self.samples = rng.normal(0, amplitude, len(self.time))
