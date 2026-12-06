# -*- coding: utf-8 -*-
"""Тексти монтажу 06.12 (Монтажер): Steam/Flame/Cozy 09–15.01.2027, Galaxy 02–08.01.2027.
Правила — agents/reports/<бренд>/2026-12-06.md + brands.json style_rules/text_variety_rule.
Усі хуки унікальні й не повторюють жодного хука/фрази з попередніх планів (перевіряє gen.py)."""

# ---------------- STEAM ----------------
# (перша сцена з білого списку steam_jan = бруд крупно, хук про неї; коротка сильна фраза, слова grime/grease/stubborn/disappear)
STEAM_REELS = [
    ("oven",     "Stubborn oven grime vs hot steam"),
    ("hood",     "Range hood grease, melting off"),
    ("grout2",   "Grout grime gone in one pass"),
    ("burner1",  "Burnt-on grease stands no chance"),
    ("drain1",   "Watch this drain grime disappear"),
    ("toilet",   "Stubborn toilet ring vs steam"),
    ("cooktop",  "Cooktop grease just slides off"),
    ("micro",    "Microwave grime, gone for good"),
    ("tile",     "Backsplash grease wiped out"),
    ("oven2",    "Oven glass grime disappears"),
    ("knob",     "Greasy stove knobs, fixed fast"),
    ("grout",    "Black grout lines? Watch this"),
    ("burner2",  "Stubborn burner crust, melted"),
    ("fridge",   "The grime hiding in your fridge seal"),
    ("handle1",  "Sticky grease on cabinet handles"),
    ("drain2",   "Sink drain grime, zero scrubbing"),
    ("door",     "Grease film on cabinet doors"),
    ("seat2",    "Stubborn car seat stain? Steam it"),
    ("glass",    "Shower glass grime disappears"),
    ("faucet2",  "Crusty faucet grime, gone"),
    ("ovenwipe", "Grime this stubborn needs steam"),
]
STEAM_BEN = [
    "Just tap water turned into hot steam, no chemicals 💨", "Handheld, so it gets behind the stove and into corners 🔥",
    "Swap the brush heads for grout, glass and drains 🧽", "No sprays, no fumes, just water and heat 💧",
    "Heats up fast and fits in one hand ✋", "The steam loosens what scrubbing can't reach 💨",
    "Small brush head for tight grout lines 🧱", "Works on tile, glass, metal and fabric 👌",
    "Fill it with water, press, done 💧", "Comes with a set of attachments for every job 🧰",
    "No harsh cleaners near your food prep area 🍳", "Steam lifts the grease, you just wipe 🧻",
    "Light enough for a full kitchen reset 💪", "Plain water, so it's fine around kids and pets 🐾",
    "The nozzle reaches the gap you always skip 🎯", "Hot steam on contact, no soaking needed ⏱",
    "Your sponge can retire now 🧽", "One tool for kitchen, bath and car 🚗",
    "Clean faster, skip the chemical smell 🌿", "Brush + steam = no elbow grease 💨",
    "Hits the spots a cloth just smears around 🔍",
]
STEAM_CTA = 'Comment "STEAM" for the link 👇'
STEAM_END = ["Comment STEAM for the link", "Want one? Comment STEAM", "Type STEAM below", "Link? Comment STEAM",
             "Drop STEAM in the comments", "Comment STEAM, I'll send it", "Need this? Comment STEAM", "Say STEAM for the link",
             "Comment STEAM to get yours", "Your turn: comment STEAM", "STEAM in the comments = link", "Comment STEAM for details"]
STEAM_TAGS = ["#steamcleaning", "#cleantok", "#oddlysatisfying", "#grime", "#kitchencleaning", "#cleaninghacks", "#deepclean",
              "#satisfyingclean", "#steamcleaner", "#cleanwithme", "#bathroomcleaning", "#grease", "#homereset",
              "#cleaningmotivation", "#beforeandafter", "#nochemicals", "#cleaningtips", "#powerwash"]
STEAM_STORIES = [
    "Which spot do you dread cleaning?", "Oven glass or grout first?", "Rate this before/after 1-10", "Steam or scrub? Vote",
    "Guess the surface", "Worst grime in your kitchen?", "Tap water only. Yes, really", "Would you try this?",
    "How long since you cleaned the hood?", "Grout check: how bad is yours?", "Satisfying or nah?", "Steam fixes this in 10 sec",
    "Sunday reset: what's first?", "Bathroom or kitchen?", "Which attachment would you use?", "Drain grime: be honest",
    "Car seats count too", "Your weekly reset, but faster", "Stove knobs: gross or fine?", "Swipe up energy: STEAM",
    "One tool, whole house",
]

# ---------------- FLAME ----------------
# перший кадр — ДІЯ крупно (W вода / O олія / P плівка / T дві руки ллють), конкретна картинка, контраст зима/полум'я; без 🥹-шаблону; #fyp
FLAME_REELS = [
    ("W", "Tap water in. Flames out 🔥"), ("O", "3 drops of oil = log cabin smell 🪵"), ("T", "Freezing outside, flames on my desk ❄️🔥"),
    ("P", "Peeling the film off at last 👀"), ("W", "This fireplace runs on a glass of water 💧"), ("O", "Lavender drops, then the flames 🌙"),
    ("T", "Snowstorm out there, fire glow in here ❄️"), ("W", "Filling it up for movie night 🎬"), ("P", "Day 1 with my water fireplace 🔥"),
    ("O", "Eucalyptus in, stress out 🌿"), ("T", "One button and the room turns orange 🔥"), ("W", "No logs, no matches, just this 💧"),
    ("O", "The scent hits before the flames do 👃"), ("P", "Unwrapping the coziest thing I own 📦"), ("T", "January night routine, step one 🔥"),
    ("W", "Pour, press, watch 🔥"), ("O", "Two drops of vanilla and it's a cabin 🪵"), ("T", "-5° outside. My nightstand: 🔥"),
    ("P", "Fresh out of the box, first flame 🔥"), ("W", "Is that steam or fire? 👀"), ("O", "Oil, water, remote. That's it 🎛"),
]
FLAME_BEN = ["Cool mist lit like flames, no heat, no smoke 💨", "7 flame colors on one remote 🎛", "Add essential oil for a scent you pick 🌿",
             "Fits a desk, shelf or nightstand 🌙", "Fill with water, press on, done 💧", "Quiet mist, perfect for falling asleep 😴",
             "Cabin vibes in a small apartment 🏠"]
FLAME_CTA = "Link in bio 🔗"
FLAME_END = ["Link in bio", "Find it: link in bio", "Want one? Link in bio", "Grab it via the bio link", "It's in my bio",
             "Shop it: link in bio", "Bio link has it", "See it in my bio", "Tap the link in bio", "Get yours: bio link",
             "Link's in the bio", "Check my bio for it"]
FLAME_TAGS = ["#fyp", "#fireplacediffuser", "#humidifier", "#cozyhome", "#winterdecor", "#aromatherapy", "#cozyvibes",
              "#bedroomdecor", "#fireplace", "#essentialoils", "#winternight", "#roomdecor", "#cozyseason", "#hygge", "#relax"]
FLAME_STORIES = ["Which flame color tonight?", "Water fireplace: yes or no?", "Your favorite oil?", "Desk or nightstand?",
                 "Snow day setup", "Real fire or this?", "Guess: is it hot?", "Cabin mode: on", "Blue flame or orange?",
                 "Rate the vibe 1-10", "Lavender or eucalyptus?", "Movie night must-have", "Would this fit your room?",
                 "Cold outside? Same", "Pour, press, relax", "Bedtime ritual check", "Cozy level: max", "Remote in hand. Pick a color",
                 "No smoke. No ash.", "January survival kit", "Tag your always-cold friend"]

# ---------------- COZY ----------------
# перші 3 с — рух полум'я / зміна кольору (сирі відео Cozy, НЕ Flame); хук-ситуація; CTA Comment COZY (у кадрі — різні)
COZY_REELS = [
    "The moment I get home in January", "Back from work, flames on", "When the heating bill says no",
    "Sunday night, nowhere to be", "Changed the flame to blue, can't go back", "Came home to this glow",
    "Snow day? Remote in hand", "My roommate thinks it's real fire", "From orange to purple in one click",
    "Netflix, blanket, this", "Rainy evening, sorted", "Mom asked where I got it",
    "Pink flames for a bad day", "Work from home, but make it cozy", "Lights off, flames on",
    "First thing I turn on at 6 pm", "Tiny apartment, big fireplace energy", "When the group chat goes quiet",
    "Date night at home, no reservations", "Can't sleep? Watch the flames", "Long week. Short answer",
]
COZY_BEN = ["Cool mist with a flame effect, no real fire 🔥", "Pick a flame color with the remote 🎛", "Add a few drops of oil for scent 🌿",
            "Just water, no logs, no smoke 💧", "Small enough for a nightstand 🌙", "Soft glow for the end of the day ✨",
            "The cozy corner your room was missing 🏠"]
COZY_CTA = "Comment COZY and I'll send you the link 👇"
COZY_END = ["Comment COZY for the link", "Want it? Comment COZY", "Type COZY below", "COZY in comments = link", "Say COZY, I'll send it",
            "Comment COZY to get yours", "Link? Just comment COZY", "Drop a COZY below", "Need one? Comment COZY", "Comment COZY for details",
            "One word: COZY", "Comment COZY, link in DM"]
COZY_TAGS = ["#cozy", "#fireplace", "#cozyhome", "#cozyseason", "#winteraesthetic", "#homedecor", "#bedroomdecor", "#hygge",
             "#cozynight", "#apartmentdecor", "#winternight", "#fyp", "#selfcare", "#relaxing"]
COZY_STORIES = ["Home after a long day?", "Orange, blue or purple?", "Your cozy rating 1-10", "Fireplace or candles?", "Where would you put it?",
                "Blanket + this = ?", "Sunday plans: stay in", "Quiet night check", "Would your cat love this?", "Real or fake fire? Guess",
                "Small room, big glow", "Your 6 pm ritual?", "Movie pick tonight?", "Want one? Ask below", "Purple flame mood",
                "Snowed in? Same", "Living room or bedroom?", "Is this your vibe?", "Self-care corner", "Lights off. Flames on.",
                "Tag someone who's always cold"]

# ---------------- GALAXY (02–08.01, без свят) ----------------
GALAXY_REELS = [
    "Bedtime looks like this now", "Our ceiling after 9 pm", "She fell asleep before the stars faded",
    "Teen room, but make it outer space", "Lying here for an hour, no phone", "This is how the kids go to bed now",
    "Why sleep under a plain ceiling?", "Whose room would you steal?", "Bath time under a nebula",
    "Lights off. Universe on.", "Plain bedroom to deep space", "The calmest 10 minutes of my day",
    "Dorm room upgrade, done", "Falling asleep in the Milky Way", "My son asks for 'space mode' every night",
    "New year, new bedroom", "Sleepover game changer", "Watching galaxies drift instead of scrolling",
    "Northern lights, but it's the ceiling", "Room tour: just the ceiling", "Night routine, step one: stars",
]
GALAXY_BEN = ["Projects a moving galaxy and stars on the ceiling 🌌", "Calm light for falling asleep 😴", "Turns any bedroom into space 🚀",
              "Great for kids' rooms, teens and dorms 🎓", "Set the mood for movie night 🎬", "Soft glow, no bright overhead light 🌙",
              "Point it at the ceiling and lie back ✨"]
GALAXY_CTA = "🌌 Galaxy Projector — link in bio"
GALAXY_END = ["Link in bio", "It's in my bio", "Find it: link in bio", "Bio link has it", "Want one? Link in bio", "Shop it via my bio",
              "Tap the link in bio", "Get yours: bio link", "See it in my bio", "Link's in the bio", "Check my bio", "Grab it: link in bio"]
GALAXY_TAGS = ["#galaxyprojector", "#starprojector", "#bedroomdecor", "#roomdecor", "#teenroom", "#bedtimeroutine", "#sleep",
               "#roommakeover", "#aesthetic", "#nightlight", "#cozyroom", "#fyp", "#dormroom", "#spacelover"]
GALAXY_STORIES = ["Ceiling goals?", "Galaxy or northern lights?", "Kids' room or yours?", "Rate this ceiling 1-10", "Bedtime made easy",
                  "Would you sleep here?", "Phone down, look up", "Dorm must-have?", "Which color galaxy?", "Night routine check",
                  "Space lover? Tag them", "Bath + stars = ?", "Teen room upgrade", "Sleepover ready", "Calm mode on",
                  "Plain ceiling? Fix it", "Your room tonight", "Stars or nebula?", "Fall asleep faster?", "Room tour, but upside",
                  "Lights off. Look up."]

# ---------------- PINTEREST (додаткові піни, ключові слова: що це, для кого) ----------------
PINS = {
 "steam": ["Handheld steam cleaner for grout", "Clean oven glass without chemicals", "Kitchen grease cleaning hack", "Steam clean a range hood",
           "Bathroom grout cleaning idea", "Chemical-free cleaning for kids and pets", "How to clean stove burners", "Sink drain cleaning hack",
           "Steam cleaner for car seats", "Shower glass cleaning tip", "Deep clean your kitchen fast", "Cleaning tools that save time",
           "Weekly home reset routine", "Clean cabinet handles easily", "Microwave cleaning hack", "Backsplash grease removal",
           "Fridge seal cleaning tip", "Faucet limescale cleaning", "Apartment cleaning must-have", "Natural cleaning with steam",
           "Satisfying before and after cleaning"],
 "flame": ["Flame fireplace diffuser for bedroom", "Cozy winter room decor idea", "Essential oil diffuser with flame effect", "Small apartment fireplace idea",
           "Cozy desk setup for winter", "Humidifier that looks like fire", "Hygge bedroom ideas", "Nightstand decor that glows",
           "Aromatherapy diffuser with remote", "Cabin vibes at home", "Gift for someone always cold", "Relaxing night routine idea",
           "Living room cozy corner", "Faux fireplace without heat", "Winter self-care at home", "Color changing flame diffuser",
           "Dorm room cozy decor", "Reading nook lighting idea", "Calming bedroom mood light", "Cozy home office idea",
           "Water fireplace diffuser"],
 "galaxy": ["Galaxy projector for bedroom", "Star ceiling bedroom idea", "Teen room decor idea", "Kids bedtime routine light",
            "Dorm room decor must-have", "Aesthetic bedroom lighting", "Northern lights projector", "Night light for kids room",
            "Space themed bedroom", "Movie night room setup", "Relaxing sleep light", "Bathroom spa night with stars",
            "Gaming room lighting idea", "Cozy room makeover on a budget", "Ceiling projector stars", "Nursery night light idea",
            "Sleepover room idea", "Moody bedroom aesthetic", "Calm room for anxiety relief", "Room glow up idea",
            "Starry night bedroom"],
}
PIN_DESC = {
 "steam": ["Just water heated into steam lifts grime and grease without chemicals. Tap the pin to see the handheld steam cleaner.",
           "A handheld steam cleaner with brush heads for grout, glass and drains. See it on our store."],
 "flame": ["A cool-mist diffuser with a realistic flame effect, 7 colors and a remote. Tap to see it.",
           "Add a few drops of essential oil for a cabin-like scent, no smoke, no heat. See it on our store."],
 "galaxy": ["Projects a moving galaxy and stars on your ceiling for calm nights. Tap to see it.",
            "Turns a plain bedroom into outer space, great for kids, teens and dorms. See it on our store."],
}
