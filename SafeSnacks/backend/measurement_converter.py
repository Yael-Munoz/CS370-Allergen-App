VOLUME_UNITS = {
    "ml": 1,
    "tsp": 4.929,
    "tbsp": 14.787,
    "cups": 236.588,
    "fl oz": 29.574,
    "pints": 473.176,
    "quarts": 946.353,
    "liters": 1000,
    "gallons": 3785.41,
}


def convert_measurement(amount, from_unit, to_unit):

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in VOLUME_UNITS or to_unit not in VOLUME_UNITS:
        return None

    # converts original unit into milliliters
    milliliters = amount * VOLUME_UNITS[from_unit]

    # converts milliliters into wanted unit
    converted = milliliters / VOLUME_UNITS[to_unit]

    return round(converted, 2)
