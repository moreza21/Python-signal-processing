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