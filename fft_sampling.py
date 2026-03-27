"""
DS-7001 Data Ecology - Week 2 Formative Assessment
Practice Question A & B: Sampling F(t) = sin(at) + sin(bt) at different
sampling rates, performing FFT, and identifying frequency components.

Signal: F(t) = sin(2*pi*5*t) + sin(2*pi*12*t)
True frequencies: f1 = 5 Hz, f2 = 12 Hz
Nyquist minimum: fs > 2 * 12 = 24 Hz
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ── Signal parameters ──────────────────────────────────────────────────────────
f1 = 5        # Hz  (a = 2*pi*5)
f2 = 12       # Hz  (b = 2*pi*12)
duration = 1  # second

# Sampling rates to compare
sampling_rates = {
    "fs = 100 Hz\n(Well above Nyquist — clean recovery)": 100,
    "fs = 25 Hz\n(Just above Nyquist — marginal)":         25,
    "fs = 15 Hz\n(Below Nyquist — aliasing expected)":     15,
}

# ── Reference signal (very high rate for "true" waveform) ─────────────────────
t_ref = np.linspace(0, duration, 10000, endpoint=False)
F_ref = np.sin(2 * np.pi * f1 * t_ref) + np.sin(2 * np.pi * f2 * t_ref)

# ── Plot setup ─────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(16, 14))
fig.suptitle(
    "F(t) = sin(2π·5t) + sin(2π·12t)  —  FFT at Different Sampling Rates\n"
    "DS-7001 Data Ecology | Week 2 Formative Assessment",
    fontsize=13, fontweight="bold", y=0.98
)

gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.55, wspace=0.35)

results = {}  # store for printed summary

for row, (label, fs) in enumerate(sampling_rates.items()):

    # ── Sample the signal ──────────────────────────────────────────────────────
    t = np.arange(0, duration, 1 / fs)
    F = np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t)

    # ── Compute FFT ────────────────────────────────────────────────────────────
    N = len(t)
    fft_vals = np.fft.fft(F)
    fft_mag  = (2 / N) * np.abs(fft_vals[:N // 2])   # single-sided magnitude
    freqs    = np.fft.fftfreq(N, d=1 / fs)[:N // 2]  # positive frequencies

    # ── Identify dominant peaks ────────────────────────────────────────────────
    threshold = 0.2  # ignore noise below this amplitude
    peak_idx  = np.where(fft_mag > threshold)[0]
    detected  = freqs[peak_idx]
    results[fs] = detected

    # ── Time-domain subplot ────────────────────────────────────────────────────
    ax_t = fig.add_subplot(gs[row, 0])
    ax_t.plot(t_ref, F_ref, color="lightgrey", linewidth=1, label="True signal")
    ax_t.stem(t, F, linefmt="C0-", markerfmt="C0o", basefmt=" ", label="Samples")
    ax_t.set_title(f"Time Domain  |  {label}", fontsize=9, fontweight="bold")
    ax_t.set_xlabel("Time (s)")
    ax_t.set_ylabel("Amplitude")
    ax_t.set_xlim(0, 0.5)   # show first half-second for clarity
    ax_t.legend(fontsize=7)
    ax_t.grid(True, alpha=0.3)

    # ── Frequency-domain subplot (FFT) ─────────────────────────────────────────
    ax_f = fig.add_subplot(gs[row, 1])
    ax_f.bar(freqs, fft_mag, width=fs / N, color="steelblue", alpha=0.8)
    ax_f.axvline(f1,  color="red",   linestyle="--", linewidth=1.2,
                 label=f"True f1 = {f1} Hz")
    ax_f.axvline(f2,  color="green", linestyle="--", linewidth=1.2,
                 label=f"True f2 = {f2} Hz")
    ax_f.set_title(f"FFT Magnitude Spectrum  |  fs = {fs} Hz", fontsize=9,
                   fontweight="bold")
    ax_f.set_xlabel("Frequency (Hz)")
    ax_f.set_ylabel("Magnitude")
    ax_f.set_xlim(0, fs / 2)
    ax_f.legend(fontsize=7)
    ax_f.grid(True, alpha=0.3)

    # Annotate detected peaks
    for idx in peak_idx:
        ax_f.annotate(
            f"{freqs[idx]:.1f} Hz",
            xy=(freqs[idx], fft_mag[idx]),
            xytext=(freqs[idx] + 0.3, fft_mag[idx] + 0.05),
            fontsize=7, color="darkred"
        )

plt.savefig("/mnt/user-data/outputs/fft_sampling_analysis.png",
            dpi=150, bbox_inches="tight")
plt.close()

# ── Printed summary ────────────────────────────────────────────────────────────
print("=" * 60)
print("DS-7001 Week 2 — FFT Sampling Analysis Summary")
print("Signal: F(t) = sin(2π·5t) + sin(2π·12t)")
print(f"True frequencies: f1 = {f1} Hz, f2 = {f2} Hz")
print(f"Nyquist minimum sampling rate: {2 * f2} Hz")
print("=" * 60)

for fs, detected in results.items():
    nyquist = fs / 2
    status = "✓ Above Nyquist" if fs > 2 * f2 else "✗ Below Nyquist (aliasing)"
    print(f"\nSampling rate: {fs} Hz  [{status}]")
    print(f"  Nyquist limit:      {nyquist} Hz")
    print(f"  Detected peaks:     {[round(f, 1) for f in detected]} Hz")
    if fs <= 2 * f2:
        # Show which alias frequency the 12 Hz component maps to
        alias = abs(f2 - fs)
        print(f"  Expected alias of {f2} Hz component: {alias} Hz")
print("\nPlot saved to outputs/fft_sampling_analysis.png")