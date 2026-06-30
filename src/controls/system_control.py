import numpy as np
from pycaw.pycaw import AudioUtilities
import screen_brightness_control as sbc


class SystemControl:
    def __init__(self):
        device = AudioUtilities.GetSpeakers()
        self.volume = device.EndpointVolume

        vol_range = self.volume.GetVolumeRange()
        self.min_vol = vol_range[0]
        self.max_vol = vol_range[1]

    def set_volume(self, level):
        # level is expected in range 0-100
        scalar = np.clip(level / 100, 0.0, 1.0)
        self.volume.SetMasterVolumeLevelScalar(scalar, None)
        
    def set_brightness(self, level):
        # level is expected in range 0-100
        level = int(np.clip(level, 0, 100))
        sbc.set_brightness(level)