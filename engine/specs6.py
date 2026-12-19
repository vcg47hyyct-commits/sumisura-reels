"""Reel 66: sauna cycling, same watts / higher heart rate (trend brief 2026-11-30, angle 3)."""
HEAT = (196, 104, 64)
SRC = "González-Alonso et al., J Appl Physiol 1999"
SRC67 = "Boynton et al., J Strength Cond Res 2025"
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

 # Reel 67: hot HIIT, half the time at max, same gains (trend brief 2026-12-01).
 dict(id="67_hot_hiit_same_gains", acc=HEAT, scenes=[
   dict(type="clip", file=CLIP, start=4.0, head=["Half the time at max.", "*Same gains."], gold=["Same gains."],
        vo="Half the time at max. Same gains."),
   dict(type="text", head=["Cyclists. 4 weeks.", "*Intervals at 35°C."], gold=["Intervals at 35°C."], label="The study", icon=("pulse", 540, 900, 120),
        src=SRC67, vo="Twenty trained cyclists did four weeks of intervals. Half at thirteen degrees. Half at thirty-five."),
   dict(type="compare", top="Time above 90% VO2max", bars=[("13°C", 875), ("35°C", 420)], vals=["875 s", "420 s"],
        src=SRC67, label="In the session",
        vo="In the heat, they spent less than half as long near their max."),
   dict(type="compare", top="20 km time-trial power", bars=[("Trained at 13°C", 3.3), ("Trained at 35°C", 7.3)], vals=["+3.3%", "+7.3%"],
        src=SRC67, label="4 weeks later",
        vo="Four weeks later, both groups got faster. The heat group: plus seven percent."),
   dict(type="clip", file=CLIP, start=11.0, head=["Less intensity.", "*The heat does the rest."], gold=["The heat does the rest."],
        vo="Less intensity. The heat does the rest."),
   dict(type="end", q="Would you do your intervals hot?", vo="Would you do your intervals hot?", caps=False),
 ], caption="Half the time at max. Same gains.\n"
            "20 trained cyclists did 4 weeks of 5×4-min intervals at 13°C or 35°C. The heat group spent less than half as long above 90% VO2max, yet 20 km time-trial power rose just as much (+7.3% vs +3.3%, no significant difference) (Boynton et al., 2025).\n"
            "Less intensity. The heat carries part of the load.\n"
            "Would you do your intervals hot?\n"
            "#sumisura #saunacycling #heattraining #cycling #brussels"),
]

# Reel 68: female runners adapt to heat just like men (trend brief 2026-12-03). Running study -> no own cycling footage, animation only.
SRC68 = "Keefe et al., J Appl Physiol 2026"
REELS.append(
 dict(id="68_heat_women_same_gains", acc=HEAT, scenes=[
   dict(type="hook", head=["Female runner?", "Heat works for you too."], icon=("pulse", 540, 900, 150),
        vo="Female runner? Heat works for you too."),
   dict(type="text", head=["Heat research?", "*Mostly done on men."], gold=["Mostly done on men."], label="The problem",
        vo="Most heat research? Done on men."),
   dict(type="dots", n=7, top="7 runs. 1 hour. 40°C.", sub="10 women, 8 men. Highly trained.", label="New study",
        src=SRC68,
        vo="New study: ten women, eight men. Seven easy one-hour runs at forty degrees."),
   dict(type="text", head=["Heart rate down.", "Core temp down.", "*Women = men."], gold=["Women = men."], label="The result",
        icon=("pulse", 540, 1060, 100), src=SRC68,
        vo="Heart rate down. Core temp down. Women adapted just like men."),
   dict(type="text", head=["Same runs at 22°C?", "*Smaller effect."], gold=["Smaller effect."], label="The heat matters",
        src=SRC68,
        vo="Same runs at twenty-two degrees? Smaller effect."),
   dict(type="end", q="Would you run at 40°C?", vo="Would you run at forty degrees?", caps=False),
 ], caption="Female runner? Heat training works for you too.\n"
            "18 highly trained runners (10 women, 8 men) did 7 one-hour easy runs at 40°C and, in a crossover, at 22°C. Heart rate and core temperature dropped more after the heat block, and women adapted just as well as men (Keefe et al., 2026).\n"
            "Most heat research was done on men. This one wasn't.\n"
            "Would you run at 40°C?\n"
            "#sumisura #heattraining #running #womeninsport #brussels"))

# Reel 69: sweat is not fat loss (trend brief 2026-12-05, open angle from 2026-11-30/12-01). Cycling study -> own Heatlab footage fits.
SRC69 = "Willmott et al., Temperature 2018"
SRC69B = "ACSM, Sawka et al. 2007"
REELS.append(
 dict(id="69_sweat_is_not_fat_loss", acc=HEAT, scenes=[
   dict(type="clip", file=CLIP, start=1.0, head=["Lost a kilo on the bike?", "*It's water."], gold=["It's water."],
        vo="Lost a kilo on the bike? It's water."),
   dict(type="compare", top="Sweat per hour, 30 min cycling", bars=[("22°C", 0.56), ("45°C", 1.14)], vals=["0.56 L", "1.14 L"],
        src=SRC69, label="The data",
        vo="Same ride. At forty-five degrees, cyclists sweated twice as much."),
   dict(type="text", head=["1 litre of sweat.", "*1 kilo on the scale."], gold=["1 kilo on the scale."], label="The scale",
        src=SRC69B,
        vo="One litre of sweat is one kilo on the scale."),
   dict(type="text", head=["Drink it back.", "*The kilo is back."], gold=["The kilo is back."], label="The truth",
        vo="Drink it back, and the kilo is back."),
   dict(type="clip", file=CLIP, start=9.0, head=["Heat is for adaptation.", "*Not fat loss."], gold=["Not fat loss."],
        vo="Heat is for adaptation. Not for fat loss."),
   dict(type="end", q="Do you weigh yourself after a sauna?", vo="Do you weigh yourself after a sauna?", caps=False),
 ], caption="Lost a kilo on the bike? It's water.\n"
            "Same 30-minute ride: cyclists sweated 0.56 L per hour at 22°C and 1.14 L per hour at 45°C (Willmott et al., 2018). The weight you lose is sweat, and it comes back when you drink.\n"
            "Heat is for adaptation, not fat loss.\n"
            "Do you weigh yourself after a sauna?\n"
            "#sumisura #saunacycling #heattraining #cycling #brussels"))

# Reel 70: runners, sauna after the run, VO2max +5% (week analysis 2026-12-07 #1, trend brief 2026-12-07-runners-sauna-vo2max).
# Passive post-run sauna study -> own footage is sauna cycling only, so animation only (no mismatched footage).
SRC70 = "Kirby et al., Sports Med Open 2021"
REELS.append(
 dict(id="70_runners_sauna_vo2max", acc=HEAT, scenes=[
   dict(type="hook", head=["Sauna after your run.", "VO2max +5%."], icon=("pulse", 540, 900, 150),
        vo="Sauna after your run. VO2max, plus five percent."),
   dict(type="text", head=["26 runners. 3 weeks.", "*Sauna after training."], gold=["Sauna after training."], label="The study",
        src=SRC70,
        vo="Twenty-six trained runners. Three weeks. A sauna after training, about three times a week."),
   dict(type="stat", top="Same training. Plus sauna.", count=5, fmt="+{:.0f}%", sub="VO2max", sub2="after 3 weeks",
        icon=("pulse", 540, 1060, 90), src=SRC70, label="The result",
        vo="Same training. Their VO2max went up five percent."),
   dict(type="text", head=["16 women. 10 men.", "*Same gain."], gold=["Same gain."], label="Who",
        src=SRC70,
        vo="Sixteen women, ten men. The same gain."),
   dict(type="text", head=["After your run.", "*Not instead of it."], gold=["Not instead of it."], label="The rule",
        icon=("pulse", 540, 1060, 100),
        vo="After your run. Not instead of it."),
   dict(type="end", q="How many times a week do you run?", vo="How many times a week do you run?", caps=False),
 ], caption="Sauna after your run. VO2max +5%.\n"
            "26 trained middle-distance runners (16 women) added ~30 min of sauna after training, about 3×/week, for 3 weeks: VO2max rose ~5%, the same in women and men (Kirby et al., 2021).\n"
            "After your run, not instead of it.\n"
            "How many times a week do you run?\n"
            "#sumisura #heattraining #running #sauna #brussels"))

# Reel 71: cyclists, 10 days of heat, +6% time-trial power in the cold (week analysis 2026-12-07 #2, trend brief 2026-12-07-cyclists-10-days-heat).
# Cycling-in-heat study -> own Heatlab cycling footage fits.
SRC71 = "Lorenzo et al., J Appl Physiol 2010"
REELS.append(
 dict(id="71_cyclists_10_days_heat", acc=HEAT, scenes=[
   dict(type="clip", file=CLIP, start=2.0, head=["10 days of heat.", "*+6% in the cold."], gold=["+6% in the cold."],
        vo="Ten days of riding in the heat. Six percent more power in the cold."),
   dict(type="text", head=["12 cyclists. 10 days.", "*Easy riding at 40°C."], gold=["Easy riding at 40°C."], label="The study",
        icon=("pulse", 540, 900, 120), src=SRC71,
        vo="Twelve trained cyclists. Ten days of easy riding at forty degrees."),
   dict(type="stat", top="Then tested at 13°C.", count=6, fmt="+{:.0f}%", sub="time-trial power", sub2="VO2max +5%",
        icon=("pulse", 540, 1060, 90), src=SRC71, label="The result",
        vo="Then they were tested in the cold. Six percent more power. VO2max up five percent."),
   dict(type="text", head=["Same rides in the cold?", "*No change."], gold=["No change."], label="The control group",
        src=SRC71,
        vo="A control group did the same rides in the cold. No change."),
   dict(type="clip", file=CLIP, start=7.0, head=["Train hot.", "*Race cool."], gold=["Race cool."],
        vo="Train hot. Race cool."),
   dict(type="end", q="Indoor or outdoor this winter?", vo="Indoor or outdoor this winter?", caps=False),
 ], caption="10 days of heat. +6% in the cold.\n"
            "12 trained cyclists rode easy (~50% VO2max) in 40°C for 10 days. Tested at 13°C: time-trial power +6%, VO2max +5%. A control group doing the same rides in the cold: no change (Lorenzo et al., 2010).\n"
            "Train hot. Race cool.\n"
            "Indoor or outdoor this winter?\n"
            "#sumisura #saunacycling #heattraining #cycling #brussels"))

# Reel 72: lifters, ice bath after strength training blunts gains (week analysis 2026-12-07 #3, trend brief 2026-12-07-lifters-ice-bath).
# No own gym or ice-bath footage in the library yet -> animation only (cold styling).
COLD = (60, 125, 190)
SRC72 = "Roberts et al., J Physiol 2015"
REELS.append(
 dict(id="72_lifters_skip_ice_bath", acc=COLD, cold=True, scenes=[
   dict(type="hook", head=["Lifters:", "skip the ice bath."], icon=("ice", 540, 880, 190), gasp=True,
        vo="Lifters. Skip the ice bath."),
   dict(type="text", head=["21 men. 12 weeks.", "*Half: ice bath after lifting."], gold=["Half: ice bath after lifting."], label="The study",
        icon=("ice", 540, 900, 120), src=SRC72, frost=True,
        vo="Twenty-one men lifted for twelve weeks. Half took a ten minute ice bath after every session."),
   dict(type="stat", top="Without the ice bath:", count=17, fmt="+{:.0f}%", sub="type II muscle fibre size", sub2="with the ice bath: no significant gain",
        icon=("muscle", 540, 1060, 90), src=SRC72, label="The result",
        vo="Without the ice bath, their fast muscle fibres grew seventeen percent. With it: no significant gain."),
   dict(type="text", head=["Same lifting.", "*Less strength. Less muscle."], gold=["Less strength. Less muscle."], label="12 weeks later",
        icon=("muscle", 540, 900, 120, {"keep": .6}), src=SRC72, frost=True,
        vo="Same lifting. Less strength. Less muscle."),
   dict(type="text", head=["The cold isn't bad.", "*The timing is."], gold=["The timing is."], label="The rule",
        icon=("ice", 540, 1060, 100),
        vo="The cold isn't bad. The timing is."),
   dict(type="end", q="Ice bath straight after the gym?", vo="Ice bath straight after the gym?", caps=False),
 ], caption="Lifters: skip the ice bath.\n"
            "21 active men lifted 2×/week for 12 weeks with 10 min of cold-water immersion or active recovery after each session. Strength and muscle mass rose more without the ice bath; type II fibre size +17% only in that group (Roberts et al., 2015).\n"
            "The cold isn't bad. The timing is.\n"
            "Ice bath straight after the gym?\n"
            "#sumisura #icebath #strengthtraining #musclegrowth #brussels"))

# Reel 73: sit-rise test, 50+ (week analysis 2026-12-07 #4, trend brief 2026-12-07-sit-rise-test).
# No own footage of the test in the library yet -> animation only (no mismatched footage).
STRUCT = (150, 126, 96)
SRC73 = "Brito et al., Eur J Prev Cardiol 2014"
REELS.append(
 dict(id="73_sit_rise_test", acc=STRUCT, scenes=[
   dict(type="hook", head=["Sit down. Stand up.", "No hands."], icon=("gauge", 540, 900, 150),
        vo="Sit down on the floor. Stand up. No hands."),
   dict(type="text", head=["10 points.", "*Minus 1 per hand or knee."], gold=["Minus 1 per hand or knee."], label="The test",
        icon=("gauge", 540, 960, 110),
        vo="You start with ten points. Every hand or knee you use costs you one."),
   dict(type="stat", top="Every extra point:", count=21, fmt="{:.0f}%", sub="better survival", sub2="2,002 adults, aged 51 to 80",
        icon=("pulse", 540, 1060, 90), src=SRC73, label="The data",
        vo="Two thousand adults over fifty. Every extra point was linked to twenty-one percent better survival."),
   dict(type="text", head=["It's a link.", "*Not a crystal ball."], gold=["Not a crystal ball."], label="Careful",
        src=SRC73,
        vo="It's a link. Not a crystal ball. But it shows strength, balance and mobility in one move."),
   dict(type="text", head=["Soft floor.", "*Something stable nearby."], gold=["Something stable nearby."], label="Try it",
        vo="Try it on a soft floor. With something stable nearby."),
   dict(type="end", q="What did you score?", vo="What did you score?", caps=False),
 ], caption="Sit down. Stand up. No hands.\n"
            "2,002 adults aged 51–80 did the sit-rise test (score 0–10, minus 1 for each hand or knee used). Each extra point was linked to 21% better survival over ~6 years (Brito et al., 2014). An association, not a prediction.\n"
            "Strength, balance and mobility in one move.\n"
            "What did you score?\n"
            "#sumisura #sitrisetest #mobility #healthyageing #brussels"))

# Reel 74: runners, heavy half-squats, +21% time to exhaustion (week analysis 2026-12-14 #1, trend brief 2026-12-14-runners-lift-heavy).
# No own gym or running footage in the library yet -> animation only, with new squat/run figures.
SRC74 = "Støren et al., Med Sci Sports Exerc 2008"
REELS.append(
 dict(id="74_runners_lift_heavy", acc=STRUCT, scenes=[
   dict(type="hook", head=["Runners: lift heavy.", "Last 21% longer."], icon=("squat", 540, 900, 250),
        vo="Runners. Lift heavy. Last twenty-one percent longer."),
   dict(type="text", head=["17 trained runners.", "*Half added heavy squats."], gold=["Half added heavy squats."], label="The study",
        icon=("run", 540, 880, 220), src=SRC74,
        vo="Seventeen trained runners. About half added heavy squats."),
   dict(type="text", head=["4 sets. 4 reps. Heavy.", "*3x a week. 8 weeks."], gold=["3x a week. 8 weeks."], label="The recipe",
        icon=("squat", 540, 880, 230), src=SRC74,
        vo="Four sets. Four reps. Heavy. Three times a week, for eight weeks."),
   dict(type="stat", top="Same fast pace.", count=21, fmt="+{:.0f}%", sub="longer until exhaustion", sub2="5% less energy at a steady pace",
        icon=("run", 540, 1070, 120), src=SRC74, label="The result",
        vo="Same fast pace. They lasted twenty-one percent longer."),
   dict(type="text", head=["Extra kilos? None.", "*Only running? No change."], gold=["Only running? No change."], label="The catch?",
        icon=("run", 540, 880, 220), src=SRC74,
        vo="Extra kilos? None. And the runners who only ran? No change."),
   dict(type="end", q="Do you lift, or only run?", vo="Do you lift, or only run?", caps=False),
 ], caption="Runners: lift heavy. Last 21% longer.\n"
            "17 well-trained runners: 8 added half-squats (4×4, heavy, 3×/week) to their normal running for 8 weeks. Time to exhaustion at max aerobic speed +21%, running economy +5%, no change in body weight. The runners who only ran: no change (Støren et al., 2008).\n"
            "Heavy, few reps. Technique first.\n"
            "Do you lift, or only run?\n"
            "#sumisura #running #strengthtraining #runners #brussels"))

# Reel 75: Christmas break, 3 weeks off = -7% VO2max (week analysis 2026-12-14 #2, trend brief 2026-12-14-christmas-detraining).
# No matching own footage (only Heatlab sauna-cycling POV, study is not about heat) -> animation only, with draining battery.
OXY = (64, 120, 150)
SRC75 = "Coyle et al., J Appl Physiol 1984"
SRC75B = "Spiering et al., J Strength Cond Res 2021"
REELS.append(
 dict(id="75_christmas_3_weeks_off", acc=OXY, scenes=[
   dict(type="hook", head=["3 weeks off.", "7% of your engine gone."], icon=("battery", 540, 930, 220),
        vo="Three weeks off at Christmas? Seven percent of your engine. Gone."),
   dict(type="text", head=["7 trained people.", "*They just stopped."], gold=["They just stopped."], label="The study",
        icon=("run", 540, 880, 220), src=SRC75,
        vo="Seven trained people. They just stopped training."),
   dict(type="compare", top="Your engine (VO2max)", bars=[("Trained", 100), ("3 weeks off", 93), ("8 weeks off", 84)],
        vals=["100%", "\u22127%", "\u221216%"], src=SRC75,
        vo="Three weeks later: minus seven percent. Eight weeks later: minus sixteen."),
   dict(type="stat", top="The good news?", count=2, fmt="{:.0f}\u00d7", sub="a week can hold your endurance", sub2="for up to 15 weeks",
        icon=("run", 540, 1070, 120), src=SRC75B, label="The fix",
        vo="The good news? Two sessions a week can hold it. For up to fifteen weeks."),
   dict(type="text", head=["Fewer sessions? Fine.", "*Easier sessions? No."], gold=["Easier sessions? No."], label="The rule",
        icon=("pulse", 540, 900, 130), src=SRC75B,
        vo="Fewer sessions? Fine. Easier sessions? No."),
   dict(type="end", q="How many sessions over Christmas?", vo="How many sessions over Christmas?", caps=False),
 ], caption="3 weeks off. 7% of your engine gone.\n"
            "7 endurance-trained people stopped training: VO2max \u22127% after 21 days, \u221216% after 56 days (Coyle et al., 1984). In general populations, 2 sessions a week can maintain endurance for up to 15 weeks, if the intensity stays the same (Spiering et al., 2021).\n"
            "Do less over the holidays. Just don't go easier.\n"
            "How many sessions over Christmas?\n"
            "#sumisura #running #cycling #endurance #brussels"))

# Reel 76: 50+, 10-second one-leg test (week analysis 2026-12-14 #3, trend brief 2026-12-14-one-leg-test).
# No one-leg footage in the library yet -> animation, with a live 10-second timer so the viewer does the test along.
SRC76 = "Araujo et al., Br J Sports Med 2022"
REELS.append(
 dict(id="76_one_leg_10_seconds", acc=STRUCT, timer=1, scenes=[
   dict(type="hook", head=["Stand on one leg.", "10 seconds. Go."], icon=("oneleg", 540, 900, 270),
        vo="Stand on one leg. Wall within reach. Ten seconds. Go."),
   dict(type="text", head=["1,702 people did this.", "*All aged 51 to 75."], gold=["All aged 51 to 75."], label="Keep standing",
        icon=("oneleg", 540, 880, 240), src=SRC76,
        vo="Seventeen hundred people did this test. All over fifty."),
   dict(type="dots", top="1 in 5 couldn't do it.", n=5, hi=1, sub="10 seconds was too long", icon=("oneleg", 540, 1010, 150, {"drop": 1.1}), src=SRC76,
        label="Still standing?",
        hold=.45, vo="One in five couldn't hold it."),
   dict(type="stat", top="Couldn't hold it?", count=84, fmt="+{:.0f}%", sub="higher risk of death", sub2="over ~7 years, adjusted for age and health",
        icon=("pulse", 540, 1060, 90), src=SRC76, label="The data",
        vo="Their risk of dying in the next seven years was eighty-four percent higher."),
   dict(type="text", head=["It's a link.", "*Not a verdict."], gold=["Not a verdict."], label="Careful",
        icon=("oneleg", 540, 880, 240), src=SRC76,
        vo="It's a link, not a verdict. Balance is trainable."),
   dict(type="text", head=["Brush your teeth.", "*On one leg."], gold=["On one leg."], label="Start tonight",
        icon=("oneleg", 540, 880, 240),
        vo="Brush your teeth on one leg. Hand near the sink."),
   dict(type="end", q="Did you make 10 seconds?", vo="Did you make ten seconds?", caps=False),
 ], caption="Stand on one leg. 10 seconds. Go.\n"
            "1,702 adults aged 51\u201375 took this test. 1 in 5 couldn't do it, and that group had an 84% higher risk of death over ~7 years, adjusted for age, sex, BMI and illness (Araujo et al., 2022). An association, not a prediction.\n"
            "Balance is trainable. Start at the sink, hand close to the edge.\n"
            "Did you make 10 seconds?\n"
            "#sumisura #balancetest #healthyageing #over50 #brussels"))
