
plt.plot(t, y, marker='o')
plt.title(f"Sine Wave (f={f}Hz), sr={sr}Hz, ts={ts:.4f}s")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()
