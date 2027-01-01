#!/usr/bin/env python3
"""Shared constructor for the volleyball venue story modules."""


def _e(h, a, m, t, v, sources):
    return {
        "historyEn": h[0],
        "historyZh": h[1],
        "architectureEn": a[0],
        "architectureZh": a[1],
        "momentsEn": m[0],
        "momentsZh": m[1],
        "teamEn": t[0],
        "teamZh": t[1],
        "visitEn": v[0],
        "visitZh": v[1],
        "sources": list(sources),
    }
