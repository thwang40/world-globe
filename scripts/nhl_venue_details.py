"""Compact venue stories for the 32 NHL arenas in nhl_seed.STADIUMS."""

from _nhl_venue_compact import DETAILS as _D1
from nhl_venue_compact_b import DETAILS as _D2
from nhl_venue_compact_c import DETAILS as _D3

DETAILS = {**_D1, **_D2, **_D3}
