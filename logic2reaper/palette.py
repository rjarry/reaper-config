"""
Region colors of Logic Pro X.

The values come from the screenshots that Logic stores in its songs. Colors that
were not in any of them (hues 6 to 8, 11 and 15 to 23) are interpolated, and so
is the brightness of most of the first and last rows.
"""

MIDI = 0x01832D
AUDIO = 0x2A5683
RED = 0x851616  # only seen on a selected region, which has a lighter shade
# second row of the palette, the other rows are lighter and darker
HUES = (
    *(0x852F16, 0x854217, 0x855517, 0x7E6D15, 0x7A8117, 0x528220),
    *(0x2A8225, 0x15822A, 0x01832D, 0x008344, 0x00825A, 0x008169),
    *(0x017F7E, 0x006B7F, 0x156181, 0x2A5683, 0x2A4583, 0x2C3583),
    *(0x3A2A83, 0x4B2483, 0x5C1C80, 0x6C127A, 0x7A0972, 0x88016A),
)
ROWS = (1.3, 1.0, 0.72)


def region_color(index: int) -> int:
    """
    Return the RGB color of a MIDI region.
    """
    if index == 127:
        return RED
    row, hue = divmod(index - 1, len(HUES))
    if not 0 <= row < len(ROWS):
        return MIDI
    channels = HUES[hue].to_bytes(3, "big")
    return int.from_bytes(bytes(round(c * ROWS[row]) for c in channels), "big")
