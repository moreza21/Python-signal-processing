def __add__(self, other): 
        if not isinstance(other, Signal):
            return NotImplemented
        if (self.sample_rate != other.sample_rate or
                len(self.samples) != len(other.samples)):
            raise ValueError("Signals must have the same sampling grid.")
        return self._new_signal(self.samples + other.samples)

# add : designed to allow us to add two signal objects with "+" operator . It checks whether both signals have the same sampling rate and number of samples
# then combines their samples and returns a new signal object        

    def __mul__(self, factor):
        if not np.isscalar(factor) or not np.isrealobj(factor):
            return NotImplemented
        return self._new_signal(self.samples * factor)

# mul : allows us to multiply a signal object by a numerical value .
# It multiplies all signal samples by the given factor and return a new signal object and changing its amplitude without
#modifying the original signal

    def __rmul__(self, factor):
        return self * factor

# rmul : allow us to multiply a signal object by a number on its left side to work correctly in code .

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

# spectrum: convert signal from time domain to the frequency domain using fft (fast fourier transform) 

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

# add noise : add Gaussian noise to a signal based on a specified SNR (Signal noise ratio) value
# adjusts the noise power to achieve the requested SNR and returns a new noisy signal object without modifying the original signal