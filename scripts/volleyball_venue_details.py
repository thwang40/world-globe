#!/usr/bin/env python3
"""Venue detail stories for every volleyball arena, grouped by country."""

from volleyball_venues_brazil import DETAILS as _BRAZIL
from volleyball_venues_italy import DETAILS as _ITALY
from volleyball_venues_japan import DETAILS as _JAPAN
from volleyball_venues_korea import DETAILS as _KOREA
from volleyball_venues_poland import DETAILS as _POLAND
from volleyball_venues_taiwan import DETAILS as _TAIWAN
from volleyball_venues_turkey import DETAILS as _TURKEY

_GROUPS = (_TAIWAN, _JAPAN, _ITALY, _TURKEY, _POLAND, _BRAZIL, _KOREA)

DETAILS = {sid: rec for group in _GROUPS for sid, rec in group.items()}

assert len(DETAILS) == sum(len(group) for group in _GROUPS), "duplicate venue detail ids"
