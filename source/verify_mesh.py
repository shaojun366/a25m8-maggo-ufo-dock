"""Compare printed-mesh thread vertices with the nominal panel profile in mm."""
from geometry import mesh
import numpy as np

def profile(u):
    t = u % 2.8
    return 4.8 + 0.26 + np.clip((np.minimum(t, 2.8 - t) - .16) / 1.08, 0, 1)

def test():
    for grade, expected in [('R', .26), ('M', .19), ('T', .16)]:
        vertices = mesh('05_Rear_' + grade)[0].astype(float)
        # Omit the chamfered end and the junction at the knob head.
        x, y, z = vertices[(vertices[:, 2] > 6.55) & (vertices[:, 2] < 20.5)].T
        phase = np.arctan2(y, x) * 2.8 / (2 * np.pi) - (z - 6.4) - .05
        gap = profile(phase) - np.hypot(x, y)
        assert len(gap) > 1000 and np.abs(gap - expected).max() < .002
        print(f'{grade} | {len(gap)} thread vertices vs nominal hole, radial gap {gap.min():.4f} to {gap.max():.4f} mm')
    # Test all four holes on the unmodified V6.1 panel, in its bed coordinates.
    deck = mesh('01_Deck')[0].astype(float)
    for cx, cy in [(-50,29), (50,29), (-21.5,-30.5), (21.5,-30.5)]:
        x, y, z = deck.T
        x, y = x + 2.5 - cx, y - cy
        r = np.hypot(x, y)
        keep = (r < 6.2) & (z > 1.6) & (z < 10.8)
        phase = np.arctan2(y[keep], x[keep]) * 2.8 / (2 * np.pi) - z[keep] - .4
        dev = np.abs(profile(phase) - r[keep])
        print(f'Hole at ({cx}, {cy}) | {len(dev)} flank vertices, max profile deviation {dev.max():.5f} mm')
        assert len(dev) > 500 and dev.max() < .005
    print('PASS | Nominal vertex checks only. No physical process or friction model.')

if __name__ == '__main__':
    test()
