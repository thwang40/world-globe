"""MotoGP best race lap marks with motogp.com venue record-page URLs."""

CALENDAR_URL = "https://www.motogp.com/en/news/2026/09/25/2027-motogp-calendar-revealed/1092589"

# stadium_id -> (lapRecord en, lapRecordZh, motogp.com source URL)
VERIFIED_RACE_LAPS = {
    "motogp-circ-lusail": (
        "1:52.657 (Pedro Acosta, 2024)",
        "1:52.657（2024年 Pedro Acosta）",
        "https://www.motogp.com/en/news/2024/02/11/qatar-airways-grand-prix-of-qatar/489493",
    ),
    "motogp-circ-bugatti": (
        "1:31.107 (Enea Bastianini, 2024)",
        "1:31.107（2024年 Enea Bastianini）",
        "https://www.motogp.com/en/news/2024/02/11/grand-prix-de-france/489642",
    ),
    "motogp-circ-mugello": (
        "1:45.770 (Francesco Bagnaia, 2024)",
        "1:45.770（2024年 Francesco Bagnaia）",
        "https://www.motogp.com/en/news/2024/02/11/gran-premio-ditalia/489644",
    ),
    "motogp-circ-catalunya": (
        "1:39.664 (Pedro Acosta, 2024)",
        "1:39.664（2024年 Pedro Acosta）",
        "https://www.motogp.com/en/news/2024/02/11/gran-premi-monster-energy-de-catalunya/489643",
    ),
    "motogp-circ-assen": (
        "1:31.866 (Francesco Bagnaia, 2024)",
        "1:31.866（2024年 Francesco Bagnaia）",
        "https://www.motogp.com/en/news/2024/02/11/motul-tt-assen/489677",
    ),
    "motogp-circ-sachsenring": (
        "1:20.667 (Jorge Martín, 2024)",
        "1:20.667（2024年 Jorge Martín）",
        "https://www.motogp.com/en/news/2024/02/11/sachsenring/489646",
    ),
    "motogp-circ-red-bull-ring": (
        "1:29.519 (Francesco Bagnaia, 2024)",
        "1:29.519（2024年 Francesco Bagnaia）",
        "https://www.motogp.com/en/news/2024/02/11/motorrad-grand-prix-von-osterreich/489659",
    ),
    "motogp-circ-misano": (
        "1:31.564 (Marc Márquez, 2024)",
        "1:31.564（2024年 Marc Márquez）",
        "https://www.motogp.com/en/news/2024/02/11/gran-premio-red-bull-di-san-marino-e-della-riviera-di-rimini/489669",
    ),
    "motogp-circ-motorland": (
        "1:47.795 (Luca Marini, 2022)",
        "1:47.795（2022年 Luca Marini）",
        "https://www.motogp.com/en/news/2024/02/11/gran-premio-de-aragon/489668",
    ),
    "motogp-circ-portimao": (
        "1:38.685 (Enea Bastianini, 2024)",
        "1:38.685（2024年 Enea Bastianini）",
        "https://www.motogp.com/en/news/2024/02/11/grande-premio-de-portugal/489639",
    ),
    "motogp-circ-sepang": (
        "1:58.979 (Álex Márquez, 2023)",
        "1:58.979（2023年 Álex Márquez）",
        "https://www.motogp.com/en/news/2024/02/11/petronas-grand-prix-of-malaysia/489675",
    ),
    "motogp-circ-ricardo-tormo": (
        "1:30.145 (Brad Binder, 2023)",
        "1:30.145（2023年 Brad Binder）",
        "https://www.motogp.com/en/news/2024/02/11/gran-premio-motul-de-la-comunitat-valenciana/489676",
    ),
}