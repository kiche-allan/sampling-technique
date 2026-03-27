# Week 2 Formative Assessment — FFT Sampling Analysis

**Module:** DS-7001 Data Ecology
**Topic:** Sampling Rates, the Nyquist Theorem, and Aliasing

## Overview

`fft_sampling.py` samples the composite signal **F(t) = sin(2π·5t) + sin(2π·12t)** at three different rates, computes the FFT for each, and visualises how sampling rate affects frequency recovery.

| True frequency | Value |
|---|---|
| f1 | 5 Hz |
| f2 | 12 Hz |
| Nyquist minimum | > 24 Hz |

## Sampling Rates Compared

| Rate | Relative to Nyquist | Expected outcome |
|---|---|---|
| 100 Hz | Well above | Both frequencies recovered cleanly |
| 25 Hz | Just above | Marginal recovery |
| 15 Hz | **Below** | Aliasing — 12 Hz component folds to 3 Hz |

## Output

- **Plot** — saved to `outputs/fft_sampling_analysis.png` (3 rows × 2 columns: time domain + FFT magnitude spectrum per sampling rate)
- **Console summary** — detected peaks and aliasing report for each rate

## Requirements

```
numpy
matplotlib
```

Install with:

```bash
pip install numpy matplotlib
```

## Usage

```bash
python fft_sampling.py
```

## Key Concepts

- **Nyquist–Shannon theorem** — a signal must be sampled at more than twice its highest frequency to be recovered without error.
- **Aliasing** — when fs ≤ 2·fmax, high-frequency components fold back into the spectrum at a false (alias) frequency: `f_alias = |f - fs|`.
- **FFT** — the Fast Fourier Transform decomposes a sampled signal into its constituent frequencies. Single-sided magnitude is computed as `(2/N) * |FFT|`.
