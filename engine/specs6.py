"""Reel 66: sauna cycling, same watts / higher heart rate (trend brief 2026-11-30, angle 3)."""
HEAT = (196, 104, 64)
SRC = "González-Alonso et al., J Appl Physiol 1999"
CLIP = "footage/sauna-cycling_812f264beb.mp4"  # own footage: Heatlab POV, live watts + heart rate

REELS = [
 dict(id="66_heat_same_watts_heart", acc=HEAT, scenes=[
   dict(type="clip", file=CLIP, start=0.0, head=["Same watts.", "*Heart rate climbs."], gold=["Heart rate climbs."],
        vo="Same watts. So why does the heart rate keep climbing?"),
   dict(type="text", head=["It's the heat.", "*Not your legs."], gold=["Not your legs."], label="Why", icon=("pulse", 540, 900, 120),
        vo="It's the heat. Not your legs."),
   dict(type="stat", top="Cyclists. Same effort. 40°C heat.", count=197, fmt="{:.0f}", sub="beats per minute", sub2="as core temperature reached 40°C",
        icon=("pulse", 540, 1060, 90), src=SRC, label="The data",
        vo="Cyclists held the same effort in forty degree heat. Heart rate climbed to almost two hundred."),
   dict(type="text", head=["Each beat pumps less.", "*So it beats more."], gold=["So it beats more."], label="The mechanism",
        icon=("pulse", 540, 900, 110, {"amp": 1.4}), src=SRC,
        vo="Each beat pumps less blood, so your heart beats faster to keep up."),
   dict(type="clip", file=CLIP, start=8.0, head=["More load.", "*Not more watts."], gold=["Not more watts."],
        vo="More load on your heart. Not more watts. So we dose the heat."),
   dict(type="end", q="Do you train by watts or heart rate?", vo="Do you train by watts, or heart rate?", caps=False),
 ], caption="Same watts. So why does your heart rate keep climbing?\n"
            "Cyclists rode at the same moderate effort in 40°C heat: as core temperature rose, stroke volume fell and heart rate climbed to ~197 bpm (González-Alonso et al., 1999).\n"
            "More load on the heart, not more watts. That's why we dose the heat.\n"
            "Watts or heart rate: what do you train by?\n"
            "#sumisura #saunacycling #heattraining #cycling #brussels"),
]
