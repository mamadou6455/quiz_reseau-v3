import wave
import math
import struct
import os

sr = 22050
notes = [261.63, 329.63, 392.0, 523.25, 392.0, 329.63, 261.63, 293.66, 349.23, 392.0]
frames = []

for i, freq in enumerate(notes):
    n_samples = int(sr * 0.8)
    for j in range(n_samples):
        t = (i * n_samples + j) / sr
        if j < 100:
            env = 0.8
        elif j < n_samples - 100:
            env = 0.8 - 0.8 * (j - 100) / (n_samples - 200)
        else:
            env = 0.0
        sample = 0.18 * math.sin(2 * math.pi * freq * t) * max(0.0, env)
        frames.append(struct.pack('<h', int(sample * 32767)))

with wave.open('music.wav', 'wb') as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(sr)
    wav.writeframes(b''.join(frames))

print('music.wav generated')
