"""Phase 1: GTIN check-digit validation.

A GTIN (8, 12, 13 or 14 digits) ends with a check digit.
GS1 algorithm, starting from the rightmost digit *before* the check digit:
multiply the digits alternately by 3 and 1, add everything up,
and the check digit is the amount needed to reach the next multiple of 10.
"""


def calculate_check_digit(digits_without_check: str) -> int:
    """Return the GS1 check digit for the given digits."""
    # TODO (Phase 1): implement the weights 3, 1, 3, 1 ... from the right
    raise NotImplementedError


def gtin_is_valid(gtin: str) -> bool:
    """Return True if the GTIN has a valid length, only digits, and a correct check digit."""
    # TODO (Phase 1): check length, digits only, then compare the check digit
    raise NotImplementedError
