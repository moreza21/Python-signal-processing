# AA — OOP Signal Generator & Visualizer

**Programme:** RF, Radar & Wireless

A Python-based educational project focused on generating, combining, analyzing, and visualizing different types of signals using Object-Oriented Programming (OOP).

## 1. Project Overview

This project implements a signal generation and visualization toolkit using Python.

It demonstrates how different signal types can be generated through individual classes, combined using operator overloading, analyzed in the frequency domain, and affected by controlled noise.

The project was developed across three development sprints.

## 2. Project Objectives

- Generate different types of signals.
- Apply Object-Oriented Programming principles.
- Visualize signals in the time and frequency domains.
- Calculate frequency spectra using Fast Fourier Transform (FFT).
- Combine and scale signals using operator overloading.
- Add Gaussian noise at a selected Signal-to-Noise Ratio (SNR).
- Analyze the effect of noise on signal quality.

## 3. Signal Types

The project implements five signal classes:

| Class | Description |
|---|---|
| `SineSignal` | Generates sinusoidal signals. |
| `SquareSignal` | Generates square waves with a 50% duty cycle. |
| `ChirpSignal` | Generates signals with linearly changing frequency. |
| `FMSignal` | Generates frequency-modulated signals. |
| `NoiseSignal` | Generates Gaussian white noise. |

All five classes inherit common functionality from the base `Signal` class.

## 4. Main Features

### Signal Generation
Generation of sine, square, chirp, FM, and Gaussian noise signals.

### Signal Combination and Scaling
The project supports signal addition and amplitude scaling through operator overloading.

Example:

```python
combined = 2 * sine + 0.5 * square
```

### Frequency Analysis
The project uses NumPy's real Fast Fourier Transform (`rfft`) to calculate and visualize the frequency spectrum.

### Noise Generation
Gaussian noise can be added to a signal at a selected SNR level.

The default demonstration uses a target SNR of 10 dB.

### Visualization
Each signal can be displayed using two plots:

- Time Domain
- Frequency Domain

## 5. Project Development Sprints

| Sprint | Implemented Features |
|---|---|
| Sprint 1 | Base Signal class, sine and square waves, plotting |
| Sprint 2 | Chirp, FM, Gaussian noise and FFT spectrum |
| Sprint 3 | Signal addition, scaling, noise at selected SNR and final demonstration |

## 6. Technologies Used

- Python 3.10+
- NumPy
- Matplotlib
- Object-Oriented Programming
- Fast Fourier Transform (FFT)

## 7. Project Structure

```text
Python-Signal-Processing/
│
├── main.py
├── signals.py
├── requirements.txt
├── README.md
├── presentation.pptx
│
└── plots/
    ├── 01_sine.png
    ├── 02_square.png
    ├── 03_chirp.png
    ├── 04_fm.png
    ├── 05_noise.png
    ├── 06_combined.png
    └── 07_noisy.png
```

## 8. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/moreza21/Python-signal-processing-.git
```

### Step 2: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the Project

```bash
python main.py
```

### Step 4: Save the Generated Plots

```bash
python main.py --save
```

The generated figures will be saved in the `plots` directory.

## 9. Example Results

The default demonstration includes:

- 10 Hz Sine Signal
- 20 Hz Square Signal
- Linear Chirp Signal (5–100 Hz)
- FM Signal (60 Hz Carrier)
- White Gaussian Noise
- Combined Signal
- Combined Signal with 10 dB SNR

The default combined signal is:

```python
combined = 2 * sine + 0.5 * square
```

The measured SNR in the default demonstration is approximately 10 dB.

## 10. Team Members

This project was developed collaboratively by:

- Mohammad Reza Mirzaei
- Mohammad Mansouri
- Kayra Eldem
- Abdulkader Labban

Individual contributions are documented through project files and GitHub commit history.

## 11. Academic Context

**Programme:** RF, Radar & Wireless

**Project:** Object-Oriented Signal Generator & Visualizer

**Language:** Python

This project demonstrates practical applications of signal generation, digital signal analysis, Object-Oriented Programming, and data visualization.
