"""Long-form venue stories for the 30 NFL stadiums in nfl_seed.STADIUMS."""

from _nfl_venue_compact import DETAILS as _D1  # noqa: F401
from nfl_venue_compact_b import DETAILS as _D2
from nfl_venue_compact_c import DETAILS as _D3

DETAILS = {**_D1, **_D2, **_D3}