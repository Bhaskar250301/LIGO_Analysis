# LIGO GW150914 Analysis Pipeline

A Python-based computational pipeline for signal extraction and time-frequency analysis of the first gravitational wave event, **GW150914**, using open data from the LIGO Hanford Observatory (H1).

## 🔬 Project Overview
This project processes raw strain data from the Laser Interferometer Gravitational-Wave Observatory (LIGO) to isolate the binary black hole inspiral signal from the dominant background noise.

The analysis focuses on two key aspects:
1.  **Noise Characterization:** Estimating the Amplitude Spectral Density (ASD) to identify seismic limits and spectral lines.
2.  **Signal Extraction:** Implementing spectral whitening and Q-transforms to visualize the "chirp" morphology of the merger.

## 📊 Key Results

### 1. The Chirp (Time-Frequency Spectrogram)
This Q-transform visualizes the characteristic frequency evolution of the binary black hole merger.
![H-H1_LOSC_16_V2-1126259446-32._chirp.png](https://github.com/Bhaskar250301/LIGO_Analysis/blob/main/Results/H-H1_LOSC_16_V2-1126259446-32._chirp.png))
*Figure 1: Time-frequency representation of the GW150914 event. The signal sweeps from ~35Hz to ~250Hz in <0.2 seconds, characteristic of a compact binary coalescence.*

### 2. Detector Noise Floor (ASD)
An analysis of the background noise during the O1 observation run.
![LIGO Noise ASD](https://github.com/Bhaskar250301/LIGO_Analysis/blob/main/Results/H-H1_LOSC_16_V2-1126259446-32._ASD.png)
*Figure 2: Amplitude Spectral Density of the LIGO Hanford detector. Note the seismic wall below 20Hz and the 60Hz power mains harmonics.*

---

## ⚙️ Methodology

### Signal Processing Pipeline
The raw strain data is dominated by low-frequency seismic noise and high-frequency quantum shot noise. To extract the signal, the following processing steps were applied:

1.  **Spectral Whitening:**
    * The data is normalized by the Amplitude Spectral Density (ASD) to flatten the noise floor.
    * ASD estimated using Welch's method (4-second Hanning windows, 50% overlap).
2.  **Bandpass Filtering:**
    * **Lower Cutoff (30 Hz):** Removes dominant seismic noise and control loops.
    * **Upper Cutoff (400 Hz):** Suppresses high-frequency photon shot noise, isolating the inspiral bandwidth.
3.  **Q-Transform:**
    * A constant-Q transform is applied to maximize time-frequency resolution.
    * **Q-Range (4-8):** Optimized for short-duration transient signals like stellar-mass BBH mergers.

## 🚀 Usage

### Dependencies
The analysis relies on the `gwpy` library for handling standard gravitational wave frame formats.
```bash
pip install -r requirements.txt
