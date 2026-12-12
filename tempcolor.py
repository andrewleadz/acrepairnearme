"""Maps a temperature (or a 0-1 position) onto the site's cold-to-hot spectrum."""
STOPS = [(0.0, (0x2B, 0x6B, 0xFF)), (0.28, (0x5B, 0x63, 0xF7)), (0.45, (0x8A, 0x5C, 0xF6)),
         (0.72, (0xFF, 0x7A, 0x2F)), (1.0, (0xF0, 0x35, 0x2B))]


def spectrum(x):
    x = max(0.0, min(1.0, x))
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if x <= b:
            t = (x - a) / (b - a)
            return "#%02X%02X%02X" % tuple(round(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))
    return "#F0352B"


def temp_color(f):
    """0°F = coldest blue, 110°F = hottest red."""
    return spectrum(f / 110)


def city_tone(c):
    """Average of July high and January low: ~45 reads cold, ~75 reads hot."""
    return spectrum(((c["jh"] + c["wl"]) / 2 - 45) / 30)
