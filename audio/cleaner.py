from __future__ import annotations

import numpy as np

from numpy.typing import NDArray

def clean_audio(audio: NDArray[np.float32] | NDArray[np.float64]):
    audio = np.nan_to_num(audio)

    if audio is None or len(audio) == 0:
        return None

    if np.max(np.abs(audio)) < 0.02:
        return None

    audio = audio / (np.max(np.abs(audio)) + 1e-8)

    return audio