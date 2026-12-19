# -*- coding: utf-8 -*-
"""Тексти монтажу 19.12 (Монтажер, позачерговий запуск): Steam/Flame/Cozy 16–22.01.2027, Galaxy 09–22.01.2027,
+ Valentine-набір (Flame/Cozy/Galaxy, з 25.12, без Christmas).
Правила — agents/reports/<бренд>/2026-12-06.md + brands.json style_rules/text_variety_rule.
Хуки не повторюють жодного хука попередніх планів (used_hooks_before.json + week_0109) — перевіряє gen.py."""

# ---------------- STEAM (формула переможців: бруд крупно, grime/grease/stubborn/disappear, коротка фраза) ----------------
STEAM_REELS = [
    ("hood",     "Hood grease that's been there since 2019"),
    ("oven",     "Oven window grime, melting live"),
    ("drain2",   "Sink grime you pretend not to see"),
    ("grout",    "Dirty grout, one steam pass"),
    ("burner2",  "Crusted burner? Hot steam wins"),
    ("toilet",   "That toilet ring finally disappears"),
    ("tile",     "Grease splatter on tile, gone"),
    ("micro",    "Stubborn microwave splatter vs steam"),
    ("fridge",   "Black gunk in the fridge seal"),
    ("cooktop",  "Cooktop crust, no scraper needed"),
    ("glass",    "Hard water grime on shower glass"),
    ("knob",     "Grease behind the stove knobs"),
    ("oven2",    "Brown grime on the oven door, bye"),
    ("drain1",   "Drain ring grime, steamed away"),
    ("handle1",  "Greasy fingerprints on handles, gone"),
    ("grout2",   "Grout so stubborn it looked black"),
    ("door",     "Kitchen cabinet grease disappears"),
    ("burner1",  "Burner grease? Steam melts it"),
    ("faucet2",  "Faucet base grime, finally clean"),
    ("seat2",    "Car seat stain vs 2 minutes of steam"),
    ("ovenwipe", "Stubborn oven glass, one wipe"),
]
STEAM_BEN = [
    "Plain tap water, heated to steam 💨", "No chemical smell in the kitchen 🌿", "Brush heads for grout, glass, drains 🧽",
    "Fits in one hand, reaches every corner ✋", "Steam softens it, you just wipe 🧻", "Ready to go in a couple of minutes ⏱",
    "Safe on tile, glass and metal 👌", "Nothing to rinse off after 💧", "Tight-spot nozzle for the gross gaps 🎯",
    "Kitchen, bath and car with one tool 🚗", "Water only, fine around kids and pets 🐾", "Skip the sprays, keep the shine ✨",
    "Hot steam does the scrubbing 🔥", "Light enough for a whole-house reset 💪", "No soaking, no waiting 💨",
    "Refill with tap water and keep going 💧", "Lifts grease from textured surfaces 🔍", "Less elbow grease, same result 💪",
    "Small brush, big difference 🧽", "Fabric-friendly with the right head 🚘", "Your weekend reset, done faster ⏱",
]
STEAM_CTA = 'Comment "STEAM" for the link 👇'
STEAM_END = ["Comment STEAM, link's yours", "Type STEAM for the link", "STEAM below and I'll send it", "Comment STEAM to see it",
             "Want the link? STEAM", "Drop STEAM, get the link", "Comment STEAM for this one", "Link via comment: STEAM",
             "Ask with STEAM below", "One word for the link: STEAM", "STEAM in comments for it", "Comment STEAM, I'll DM it"]
STEAM_TAGS = ["#steamcleaning", "#cleantok", "#oddlysatisfying", "#grime", "#kitchencleaning", "#cleaninghacks", "#deepclean",
              "#satisfyingclean", "#steamcleaner", "#cleanwithme", "#bathroomcleaning", "#grease", "#homereset",
              "#cleaningmotivation", "#beforeandafter", "#nochemicals", "#cleaningtips", "#januaryreset", "#cleaninghack"]
STEAM_STORIES = [
    "Hood or oven: which is worse?", "Before/after: rate it", "Would you steam this?", "Most-ignored spot at home?",
    "Grout color guess: before?", "Tap water. That's the whole trick", "Kitchen reset in 3 steps", "Which brush head?",
    "Fridge seal: check yours", "Scraper or steam?", "Shower glass: foggy or clear?", "Knobs off or on?",
    "Oven door glow up", "Drain day. Who's in?", "Handles: when did you last?", "Grout: honestly how bad?",
    "Cabinet doors, sticky?", "Burner reset time", "Faucet base check", "Car seats count too, right?", "Satisfying 1-10?",
]

# ---------------- FLAME (перший кадр дія; конкретна картинка; зима надворі / полум'я всередині; #fyp; без 🥹) ----------------
FLAME_REELS = [
    ("W", "Half a cup of water, full fireplace 🔥"), ("O", "Cedar oil drop, cabin unlocked 🪵"), ("T", "Ice on the window, fire on the shelf ❄️🔥"),
    ("W", "Glass of water, instant fireplace 👀"), ("W", "Water in, orange glow out 🔥"), ("O", "Pine drops for a snowed-in night 🌲"),
    ("T", "Polar vortex? Not in my room ❄️"), ("W", "Refill takes 10 seconds 💧"), ("O", "Two drops, then I stopped scrolling 🔥"),
    ("O", "Cinnamon drop, warm-looking flames 🍂"), ("T", "Blizzard warning, fireplace on 🌨"), ("W", "Fireplace with zero chimney 🏠"),
    ("O", "One drop of peppermint, flames on 🌿"), ("W", "New desk buddy runs on water 🔥"), ("T", "Dark at 5 pm. Flames at 5:01 🔥"),
    ("W", "My fireplace drinks tap water 💧"), ("O", "Sandalwood and blue flames tonight 💙"), ("T", "Cold apartment, glowing corner 🔥"),
    ("W", "Fill, press, flame 🔥"), ("W", "Fog that looks like fire 👀"), ("O", "Oil in, remote out, done 🎛"),
]
FLAME_BEN = ["No heat, no smoke, just glowing mist 💨", "Remote with 7 flame colors 🎛", "Drop in any essential oil 🌿",
             "Small enough for a nightstand or desk 🌙", "Water in, button on 💧", "Quiet enough for bedtime 😴",
             "Instant cabin mood in a tiny space 🏠"]
FLAME_CTA = "Link in bio 🔗"
FLAME_END = ["Link in my bio", "It's linked in bio", "Bio link, top of page", "Want it? Bio link", "Shop via bio link",
             "Find it in my bio", "Bio has the link", "Tap my bio link", "Grab yours: link in bio", "Link up in my bio",
             "See bio for the link", "Bio link = this"]
FLAME_TAGS = ["#fyp", "#fireplacediffuser", "#humidifier", "#cozyhome", "#winterdecor", "#aromatherapy", "#cozyvibes",
              "#bedroomdecor", "#fireplace", "#essentialoils", "#winternight", "#roomdecor", "#cozyseason", "#hygge", "#relax",
              "#snowday"]
FLAME_STORIES = ["Pick tonight's flame color", "Cedar or pine?", "Snow outside? Show me", "Where does it go: desk or bed?",
                 "Fake fire, real cozy", "Would you trust it near the cat?", "Scent of the night?", "Blue or red flames?",
                 "Couch, blanket, this", "Rate the glow 1-10", "Peppermint or cinnamon?", "Bedroom must-have?",
                 "5 pm sunset survival", "Refill in 10 seconds", "Cabin at home: yes?", "Hot or cool? Guess",
                 "Winter mood check", "Which room needs it?", "Remote: your color?", "Quiet night plans?", "Always cold? Tag a friend"]

# ---------------- COZY (перші 3 с — рух/зміна кольору полум'я; хуки-ситуації; CTA COZY) ----------------
COZY_REELS = [
    "Walked in from the snow to this", "Heater's broken, vibes aren't", "Monday night, flames on low",
    "Switched it to purple for no reason", "5 pm and already dark? Fine", "Roommate stole my blanket, not this",
    "Ordered takeout, lit the flames", "Studio apartment, fireplace corner", "Blue flames for a quiet night",
    "My cat sits in front of it every night", "Came home, hit one button", "Too cold to go out, so",
    "Red flames, slow playlist", "Working late, glow on", "My January reset corner",
    "The landlord said no candles. So", "Cozy night in, no reservations", "Green flames? Why not",
    "Reading in the glow tonight", "Weekend plans: this spot", "Instant calm after a long shift",
]
COZY_BEN = ["Flame-effect mist, no real fire 🔥", "Change flame colors with the remote 🎛", "A few drops of oil for scent 🌿",
            "Just water: no logs, no smoke 💧", "Fits a nightstand or shelf 🌙", "Soft glow for winding down ✨",
            "Turns any corner into the cozy one 🏠"]
COZY_CTA = "Comment COZY and I'll send you the link 👇"
COZY_END = ["Comment COZY, I'll DM it", "COZY below for the link", "Want the link? COZY", "Type COZY, get the link",
            "Comment COZY to see it", "Link for a COZY comment", "Drop COZY and I'll send", "COZY in comments, link in DM",
            "Ask with COZY below", "Say COZY for the link", "Comment COZY for this", "One word: COZY below"]
COZY_TAGS = ["#cozy", "#fireplace", "#cozyhome", "#cozyseason", "#winteraesthetic", "#homedecor", "#bedroomdecor", "#hygge",
             "#cozynight", "#apartmentdecor", "#winternight", "#fyp", "#selfcare", "#relaxing", "#studioapartment"]
COZY_STORIES = ["Snow day plans?", "Purple, blue or red?", "Heater or this?", "Your cozy spot is where?", "Dark at 5? Same",
                "Blanket thief at home?", "Takeout pick tonight?", "Studio or house?", "Quiet night: yes", "Does your cat do this?",
                "One button. Done.", "Too cold to go out?", "Playlist for tonight?", "Working late again?", "Fresh-start corner",
                "No candles allowed?", "Night in: rate it", "Green flame: weird or cute?", "What are you reading?",
                "Weekend: stay in?", "Long shift? Sit down"]

# ---------------- GALAXY (09–22.01, без свят; перший кадр — стеля в зірках; сон/кімната/підліток) ----------------
GALAXY_REELS = [
    "Our bedtime got an upgrade", "Ceiling check at 10 pm", "Out like a light under the stars",
    "Teen room: before vs space", "No screens, just the ceiling", "Kids beg for star time now",
    "Plain white ceiling? Not here", "Which room would you sleep in?", "Bubble bath, purple galaxy",
    "Switch off. Space on.", "Boring bedroom to night sky", "Ten quiet minutes before sleep",
    "Dorm room, but it's a planetarium", "Drifting off in a nebula", "He calls it 'the space lamp'",
    "January room refresh, done", "Sleepover at ours this weekend", "Stopped doom-scrolling in bed",
    "Aurora vibes on the ceiling", "Ceiling tour, that's it", "Step one of bedtime: stars",
    "When the nightlight goes cosmic", "She asks for blue galaxy every night", "My gaming setup's best part",
    "Cheap room makeover, huge glow", "Lying here like it's a meteor shower", "Teen approved. Finally",
    "Movie night under a moving sky", "From cluttered to calm in one click", "The best part of my apartment",
    "First night with the projector", "Even the dog stares at the ceiling", "Stars on the ceiling, phone on silent",
    "Rainy night, galaxy mode", "Our nursery after sunset", "Turned my room into deep space",
    "Bedtime fights? Not anymore", "Galaxy on, lights off, goodnight", "Is this a bedroom or a planetarium?",
    "Study break under the stars", "Weekend lie-in, cosmic ceiling", "Night sky, zero light pollution",
]
GALAXY_BEN = ["Projects moving stars and nebula on the ceiling 🌌", "Calm light that helps you wind down 😴",
              "Instant space room for kids and teens 🚀", "Great for dorms and small rooms 🎓", "Movie-night mood, no overhead light 🎬",
              "Soft glow, easy on the eyes 🌙", "Point at the ceiling, lie back ✨"]
GALAXY_CTA = "🌌 Galaxy Projector — link in bio"
GALAXY_END = ["Link in my bio", "It's linked in bio", "Bio link has this", "Want it? Bio link", "Shop via my bio",
              "Find it in the bio", "Tap my bio link", "Grab yours: bio link", "Link up in my bio", "See bio for it",
              "Bio link = this lamp", "Check the bio link"]
GALAXY_TAGS = ["#galaxyprojector", "#starprojector", "#bedroomdecor", "#roomdecor", "#teenroom", "#bedtimeroutine", "#sleep",
               "#roommakeover", "#aesthetic", "#nightlight", "#cozyroom", "#fyp", "#dormroom", "#spacelover", "#roomtour"]
GALAXY_STORIES = [
    "Ceiling tonight: blue or green?", "Room goals or nah?", "Kids room or teen room?", "Rate the stars 1-10", "Easier bedtimes?",
    "Sleep here: yes/no", "Phone off, look up", "Dorm essential?", "Pick a galaxy color", "Bedtime routine step 1",
    "Tag a space fan", "Bath + nebula?", "Teen approved?", "Sleepover setup", "Calm mode: on",
    "Boring ceiling fix", "Your room tonight?", "Stars or aurora?", "Asleep in 10 min?", "Upside-down room tour",
    "Lights off. Eyes up.", "Nightlight upgrade?", "Gaming room glow?", "Makeover under $50?", "Meteor shower mood",
    "Movie night sky", "Clutter-free calm", "Best part of your room?", "First night reaction", "Does your dog stare too?",
    "Screens off tonight?", "Rainy night plan", "Nursery glow check", "Deep space bedroom?", "Bedtime: no fights",
    "Goodnight from space", "Planetarium or bedroom?", "Study break idea", "Weekend lie-in?", "Dark sky, zero city light",
    "Which galaxy is yours?", "Room vibe check",
]

# ---------------- PINTEREST (додаткові піни; Galaxy 42, інші 21) ----------------
PINS = {
 "steam": ["Range hood grease cleaning", "Oven door cleaning without chemicals", "How to clean a smelly sink drain", "Grout cleaning without scrubbing",
           "Gas stove burner cleaning tip", "Toilet ring removal idea", "Tile backsplash grease hack", "Microwave steam cleaning",
           "Fridge door seal mold cleaning", "Cooktop crust removal", "Hard water shower glass cleaning", "Stove knob cleaning trick",
           "Oven window grime removal", "Kitchen drain deep clean", "Cabinet handle degreasing", "Bathroom grout restore idea",
           "Grease on kitchen cabinets fix", "Steam clean stovetop", "Faucet base buildup cleaning", "Car upholstery stain steam",
           "January home deep clean checklist"],
 "flame": ["Water fireplace diffuser idea", "Cabin scent at home with oils", "Winter window cozy setup", "Desk diffuser with flame effect",
           "Orange glow bedroom lighting", "Pine essential oil winter night", "Cozy apartment during cold snap", "Easy refill humidifier",
           "Bedside flame diffuser", "Cinnamon oil cozy evening", "Snow day at home decor", "Fireplace look without chimney",
           "Peppermint oil relaxing night", "Work desk cozy upgrade", "Winter evening routine idea", "Tap water humidifier decor",
           "Blue flame mood lighting", "Small cold apartment cozy fix", "Unboxing cozy home gadget", "Mist diffuser that looks like fire",
           "Remote control flame diffuser"],
 "galaxy": ["Star projector for better sleep", "Ceiling stars at night idea", "Teen bedroom space theme", "Screen-free bedtime routine",
            "Kids love this night light", "Galaxy ceiling bedroom", "Bedroom makeover with lights", "Bath time with star projector",
            "Space room lighting idea", "Cozy small bedroom glow up", "Calm night routine light", "Dorm room lighting idea",
            "Nebula projector bedroom", "Toddler room star light", "January room refresh idea", "Sleepover night ideas",
            "Phone-free night routine", "Aurora ceiling light", "Minimal room, big glow", "Night sky in bedroom",
            "Glowing ceiling for kids", "Blue galaxy light room", "Gaming setup ambient light", "Budget room makeover lighting",
            "Meteor shower at home", "Movie night ceiling projector", "Calming room for kids", "Apartment bedroom lighting",
            "Star lamp first night", "Pet-friendly night light", "Sleep better without screens", "Rainy day room ambiance",
            "Nursery star projector", "Deep space bedroom decor", "Easier bedtime with kids", "Goodnight routine lights",
            "Home planetarium idea", "Study room ambient light", "Lazy weekend bedroom vibe", "Dark sky ceiling projector",
            "Color galaxy projector", "Aesthetic room vibe idea"],
}
PIN_DESC = {
 "steam": ["Hot steam from plain tap water loosens grime and grease, no chemicals. Tap to see the handheld steam cleaner.",
           "Handheld steam cleaner with brush heads for grout, glass, drains and car seats. See it on our store."],
 "flame": ["A cool-mist diffuser with a realistic flame effect, 7 colors and a remote. Tap to see it.",
           "Add a drop of essential oil for a cabin-like scent, no smoke, no heat. See it on our store."],
 "galaxy": ["Projects a moving galaxy and stars on your ceiling for calm nights. Tap to see it.",
            "Turns a plain bedroom into outer space, great for kids, teens and dorms. See it on our store."],
}

# ---------------- VALENTINE (з 25.12; без Christmas; коротко 7–8 с) ----------------
VAL = {
 "flame": [("O", "Date night at home starts with one drop of oil ❤️"), ("T", "Red flames for two 🔥❤️"),
           ("W", "Valentine's plan: stay in, flames on 💘"), ("O", "Rose oil, red glow, no reservation needed 🌹"),
           ("O", "Unwrap this on Feb 14 💝"), ("T", "Lights off, red flames, our playlist ❤️"), ("W", "For the one who's always cold 💕")],
 "cozy":  ["Pink flames for our first Valentine's", "Valentine's dinner? We're staying in", "Galentine's night: blankets + pink glow",
           "Red flames, two mugs, one couch", "The Valentine's gift that glows", "Cozy date night, zero effort", "Long-distance? Send them this"],
 "galaxy": ["Valentine's date under our own stars", "Stars for the one I love", "Valentine's night: blankets and a galaxy",
            "Galentine's sleepover, ceiling on", "Red nebula for date night", "Proposed under these stars", "Feb 14 plan: lights off, stars on"],
}
VAL_BEN = {
 "flame": ["Red, pink or orange flames on one remote 🎛", "Add your favorite oil for the mood 🌹", "No heat, no smoke, all glow 💨"],
 "cozy": ["Pink, red or purple flames with one remote 🎛", "Water + a few drops of oil, that's it 💧", "Romantic glow without candles 🕯"],
 "galaxy": ["Moving stars and nebula on the ceiling 🌌", "Romantic red and purple light modes 💜", "Calm glow for a night in 🌙"],
}
VAL_TAGS = {
 "flame": ["#valentinesday", "#datenight", "#valentinesgift", "#fyp", "#fireplacediffuser", "#cozyhome", "#romanticnight", "#giftforher", "#giftforhim"],
 "cozy": ["#valentinesday", "#datenightin", "#galentines", "#fyp", "#cozy", "#fireplace", "#romantic", "#giftforher", "#couplegoals"],
 "galaxy": ["#valentinesday", "#datenight", "#valentinesgift", "#fyp", "#galaxyprojector", "#romanticroom", "#couplegoals", "#giftforher", "#starprojector"],
}
VAL_END = {
 "flame": ["Date-night link in bio", "Bio link for Feb 14", "Valentine's pick: bio link", "Link in bio, cupid", "Bio link, romantic edition",
           "For your person: bio link", "Love it? Bio link"],
 "cozy": ["Comment COZY for date night", "COZY below, cupid", "Valentine's link? COZY", "Comment COZY for two", "COZY for the love link",
          "Say COZY, I'll send it ❤", "Galentine's link: COZY"],
 "galaxy": ["Date-night stars: bio link", "Bio link for Feb 14", "Valentine's pick in bio", "Love it? Link in bio", "Bio link, cupid",
            "For your person: bio link", "Romantic room: bio link"],
}
