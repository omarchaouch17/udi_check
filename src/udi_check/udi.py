"""Phase 2: parse a GS1 UDI string into its parts.

Application identifiers (AI) used in UDI:
    (01) GTIN / device identifier, 14 digits
    (11) production date, YYMMDD
    (17) expiry date, YYMMDD
    (10) batch / lot number, variable length
    (21) serial number, variable length
"""


def parse_udi(udi: str) -> dict:
    """Return a dict like {"gtin": ..., "expiry": ..., "lot": ..., "serial": ...}."""
    # TODO (Phase 2)
    raise NotImplementedError
