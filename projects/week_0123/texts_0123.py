# -*- coding: utf-8 -*-
"""Тексти 27.12: (ключ сцени першого кадру, фраза). Ключі — gen.py FL / CZ та scenes_whitelist.json (Steam)."""
import texts as T
PH = "photo:media/flame/photos/"; PC = "photo:media/kamin2/photos/"
CTA = {"steam": 'Comment "STEAM" for the link 👇', "flame": "Link in bio 🔗", "cozy": "Comment COZY for the link"}
TAGS = {"steam": T.STEAM_TAGS, "flame": [t for t in T.FLAME_TAGS if t != "#winterdecor"], "cozy": T.COZY_TAGS}
END = {"steam": T.STEAM_END, "flame": T.FLAME_END,
       "cozy": ["Just water and light", "No fire, no smoke", "Remote, pick a color", "Mist + LED glow", "Fits any shelf", "Quiet, soft, warm light",
                "No logs, no ash", "Flame look, zero flame", "Add oil for scent", "Water in, glow on", "Small corner, big glow", "Diffuser + night light"]}

REELS = {
 "steam": [
  ("drain2", "Saturday reset starts at the sink drain"), ("hood", "The hood nobody wipes until guests come"), ("oven", "Oven glass before the in-laws visit"),
  ("grout", "Sunday list: grout first, coffee second"), ("burner1", "One burner, hot steam, no scrubbing"), ("toilet", "The bathroom job everyone puts off"),
  ("fridge", "Open your fridge and check this seal"), ("tile", "Last week's dinner, still on the tile"), ("faucet2", "That crust around the faucet? Steam it"),
  ("micro", "Someone reheated soup uncovered again"), ("knob", "When did you last look behind the knobs?"), ("glass", "Shower glass too cloudy to see through?"),
  ("cooktop", "Boiled-over pasta water, meet steam"), ("door", "Sticky cabinet by the stove? Same"), ("drain1", "Nobody warns you about the drain ring"),
  ("oven2", "Moving out? Start with the oven door"), ("handle1", "The handle everyone touches, up close"), ("seat2", "Coffee on the car seat, again"),
  ("grout2", "Is that black grout, or grime?"), ("burner2", "Friday night stove rescue"), ("hood", "Things I stopped scrubbing: the hood ✋")],
 "flame": [
  ("W2", "Two pours of water. No firewood 💧"), ("LIT", "Go ahead, guess: fire or mist? 👀"), ("FILM", "First thing you do: peel this off"),
  ("O", "This drop is tonight's scent 🌿"), ("REM", "One click from the couch 🎛"), ("T", "No smoke smell. It's only mist 💨"),
  ("W", "No plumber, no chimney, just this pour 💧"), ("PLACE", "Out of the box, straight to the table 📦"), ("LIT", "Watch the logs light up in the dark 🔥"),
  ("O", "How many drops? Start with one 💧"), ("W2", "Yes, that's regular tap water 💧"), ("T2", "Looks hot. It's just mist and light 💨"),
  ("FILM", "Peel, plug in, pour. That's the setup"), ("REM", "Which button would you press first? 🎛"), ("W", "Step 1 of a cozy evening: pour 💧"),
  ("LIT", "Dark room test. Keep watching 🔥"), ("O", "Lavender tonight or eucalyptus? 🌿"), ("PLACE", "A fireplace you can carry with two hands"),
  ("W2", "Water, lid, button, flames 🔥"), ("T3", "People ask if it burns. It doesn't 🔥"), ("LIT", "Friday night, lamp off, this on 🔥")],
 "cozy": [
  ("U1", "It's here. Let's open the box 📦"), ("H1", "Put your hand in it. It's mist 💨"), ("C4", "Purple, blue, green. Which one stays?"),
  ("W1", "Fill it once, sit down, done"), ("D2", "Zoomed in and it still looks real"), ("P1", "Sunday plans: the couch and this glow"),
  ("U4", "Found the perfect spot for it"), ("C1", "Orange for dinner, purple for gaming 🎮"), ("D3", "Blue glow, yellow flames, lights off"),
  ("W3", "The white one, first fill 💧"), ("D4", "Record player and red flames"), ("C2", "Violet flames on a Tuesday 💜"),
  ("R1", "Remote first, everything else later 🎛"), ("O1", "Water, then one drop of oil 🌿"), ("D1", "Pitch-dark room, one tiny fireplace"),
  ("U2", "What's in the box? A tiny fireplace 📦"), ("C3", "It changes color while you watch"), ("H3", "Hand over the flame? It's only mist"),
  ("W2", "All it needs is this much water 💧"), ("A1", "Box slides off, flames are on 🔥"), ("P2", "Friday in: two of us and this glow")]}

REPL = {
 "steam": [("2027-01-04", "10:00", "New week, clean home 🧼", "drain1", "Monday. The sink drain can't wait"),
           ("2027-01-05", "10:00", "Chemical-free cleaning that actually works 🌿", "hood", "Look up: the hood above your stove"),
           ("2027-01-06", "14:00", "Cleaning hack you need to see 🤯", "fridge", "Fridge seal check: yours too?"),
           ("2027-01-06", "19:00", "Burners look brand new again 🔥", "cooktop", "After-dinner stove reset, no scrubbing"),
           ("2027-01-08", "10:00", "My favorite cleaning tool, hands down 🫶", "grout", "Guests tonight? Do the grout line first"),
           ("2027-01-08", "19:00", "This is so satisfying to watch 😍", "oven2", "The weekend starts with this oven door")],
 "flame": [("2027-01-04", "10:00", "First time turning it on, I'm nervous 😅", "W2", "Real flames? No. Water and light 💧"),
           ("2027-01-04", "14:00", "The last step is my favourite 🔥", "LIT", "That's mist, lit from below 🔥"),
           ("2027-01-05", "19:00", "Unboxing the thing everyone asks about 👀", "FILM", "Fresh out of the box: film off first"),
           ("2027-01-06", "10:00", "Pour, press, relax 🥹", "W", "Set up before the kettle boils ☕"),
           ("2027-01-07", "14:00", "New fireplace, who dis 🥹", "REM", "Press once and the logs glow 🎛"),
           ("2027-01-08", "19:00", "Don't scroll before the flame 🔥", "T2", "Not fire, not a screen. It's mist 💨")],
 "cozy": [("2027-01-04", "10:00", "Cold mornings, warm glow ☕🔥", "U3", "Just unwrapped it, let's fill it 📦"),
          ("2027-01-04", "14:00", "Rainy day, flame on 🌧️🔥", "R2", "Click. Now it's a fireplace 🎛"),
          ("2027-01-05", "10:00", "Cozy corner unlocked 🔥", "W3", "Shelf, water, lid. Set up in a minute ⏱"),
          ("2027-01-05", "14:00", "Small room, big cozy 🥹", "H1", "What the flame feels like: cool mist"),
          ("2027-01-06", "19:00", "This is my evening reset 🧘", "BL", "Blue flames, straight from the remote 💙"),
          ("2027-01-07", "10:00", "Self-care looks like this 🕯️", "O1", "Oil first or water first? 🌿")]}

REDO = {"flame": [("2027-01-21", "14:00", "O", "Sandalwood drop, orange flames 🧡")],
        "cozy": [("2027-01-16", "19:00", "D2", "Saturday night, flames on low"), ("2027-01-18", "19:00", "BQ", "Blue flames for a quiet night"),
                 ("2027-01-19", "10:00", "P1", "Reading night, flames going"), ("2027-01-20", "10:00", "D4", "Red flames, slow playlist"),
                 ("2027-01-21", "19:00", "GR", "Green flames? Why not")]}
REDO_ST = {"flame": [], "cozy": [("2027-01-19", "09:00", "O1", "Which oil would you pick?")]}

ST_IMG = {
 "steam": [("drain1", "Drain check: yes or no?"), ("tile", "Backsplash: how often?"), ("oven", "Clean or crusty oven?"), ("fridge", "Checked yours lately?"),
           ("hood", "Hood: monthly or never?"), ("faucet2", "Limescale: ignore or fix?"), ("grout", "Brush or steam?"), ("glass", "Foggy glass: who relates?"),
           ("micro", "Cover your food? Honestly"), ("knob", "Pull the knobs off?"), ("toilet", "Least favorite chore?"), ("door", "Cabinets: forgotten again?"),
           ("handle1", "Wipe handles daily?"), ("burner2", "Soak or steam?")],
 "flame": [(PH + "p07.png", "Nightstand: yes or no?"), ("W2", "How much water? This much"), (PH + "p19.png", "Desk light or this?"), ("FILM", "Peeling film: satisfying?"),
           (PH + "p15.png", "Shelf or table?"), ("O", "Pick a scent for tonight"), (PH + "p20.png", "Blue or orange?"), ("LIT", "Real or mist?"),
           (PH + "p12.png", "Bath night setup?"), ("REM", "Who holds the remote?"), (PH + "p17.png", "TV stand upgrade?"), ("W", "Fill it tonight?"),
           (PH + "p18.png", "Slow evening: yes please"), ("T2", "Fire or fog?")],
 "cozy": [(PC + "p03.jpg", "White or black?"), ("H1", "Would you touch it?"), (PC + "p08.jpg", "Gaming corner: purple?"), (PC + "p05.jpg", "Green flames: yay or nay?"),
          (PC + "p09.jpg", "Blue hour at home"), (PC + "p12.jpg", "Living room or bedroom?"), ("U1", "Unbox it with me?"), (PC + "p07.jpg", "Close-up: real or not?"),
          (PC + "p04.jpg", "Purple team here?"), (PC + "p10.jpg", "Darkest room test"), (PC + "p14.jpg", "Desk buddy approved?"), (PC + "p11.jpg", "Red flames club"),
          (PC + "p06.jpg", "Blue team here?"), (PC + "p02.jpg", "Glow level: 10/10?")]}
ST_VID = {
 "steam": [("burner1", "Burner caps off first?"), ("seat2", "Car clean: inside too?"), ("cooktop", "Stove: every night?"), ("drain2", "Steam this one next?"),
           ("grout2", "Guess the grout color"), ("oven2", "Rate this door 1-10"), ("tile", "Watch the grease go")],
 "flame": [("W2", "Pour with me"), ("LIT", "Lights out in 3, 2, 1"), ("O", "One drop at a time"), ("REM", "Press for cozy"), ("FILM", "Fresh film peel"),
           ("W", "Water in, that's all"), ("PLACE", "New spot approved?")],
 "cozy": [("C4", "Color roulette"), ("W3", "Refill time"), ("D2", "Stare for 5 seconds"), ("R1", "Click and relax"), ("P1", "Book or movie?"), ("A1", "Box off, ready?"),
          ("C3", "Which color is yours?")]}
PINS = {
 "steam": [("drain2", "Weekend sink drain reset"), ("hood", "Greasy range hood fix"), ("oven", "Oven glass cleaning tip"), ("grout", "Tile grout cleaning idea"),
           ("burner1", "Burner cap cleaning at home"), ("toilet", "Bathroom cleaning checklist"), ("fridge", "How to clean a fridge gasket"), ("tile", "Kitchen backsplash cleaning"),
           ("faucet2", "Remove faucet limescale"), ("micro", "Microwave splatter cleaning"), ("knob", "Greasy stove knob fix"), ("glass", "Cloudy shower glass fix"),
           ("cooktop", "Boil-over stove cleanup"), ("door", "Sticky kitchen cabinet fix"), ("drain1", "Sink drain ring cleaning"), ("oven2", "Move-out oven cleaning"),
           ("handle1", "Cabinet handle cleaning tip"), ("seat2", "Car seat stain cleaning"), ("grout2", "Bathroom floor grout refresh"), ("burner2", "Gas stove deep clean"),
           ("ovenwipe", "Chemical-free oven cleaning")],
 "flame": [(PH + "p04.png", "Snowy window cozy corner"), ("LIT", "Flame effect night light"), (PH + "p11.png", "White desk diffuser setup"), (PH + "p07.png", "Cozy nightstand idea"),
           ("W2", "Humidifier with flame look"), (PH + "p12.png", "Spa bathroom at home"), (PH + "p13.png", "Slow evening on the couch"), ("O", "Essential oil diffuser tip"),
           (PH + "p15.png", "Bookshelf decor idea"), (PH + "p16.png", "Yoga corner ambiance"), ("REM", "Remote control diffuser"), (PH + "p17.png", "TV console decor idea"),
           (PH + "p14.png", "Flame mist close up"), ("FILM", "New home gadget unboxing"), (PH + "p18.png", "Living room coffee table decor"), (PH + "p19.png", "Rainy night desk setup"),
           ("T2", "Fireplace look for renters"), (PH + "p20.png", "Blue flame bedroom light"), ("W", "Easy fill diffuser"), ("T3", "Tabletop fireplace idea"),
           ("PLACE", "Compact electric fireplace look")]}

_B = {
 "steam": ["Plain tap water, heated to steam 💨", "No chemicals in the kitchen 🌿", "Brush heads for grout, glass and drains 🧽", "Handheld, fits in tight corners ✋",
           "Steam softens it, you just wipe 🧻", "Water only 💧", "One tool for kitchen, bath and car 🚗"],
 "flame": ["Mist and light, no real fire 💨", "7 flame colors on one remote 🎛", "Add a drop of any essential oil 🌿", "Fits a nightstand, desk or shelf 🌙",
           "Water in, button on 💧", "Diffuser and humidifier in one 💧", "No wood, no smoke, no ash 🔥"],
 "cozy": ["Flame-effect mist, no real fire 🔥", "Change flame colors with the remote 🎛", "A few drops of oil for scent 🌿", "Just water: no logs, no smoke 💧",
          "Fits a nightstand or shelf 🌙", "Soft glow for winding down ✨", "Turns any corner into the cozy one 🏠"]}
_FIX = {"flame": {"O": 2, "REM": 1}, "cozy": {"O1": 2, "R1": 1, "R2": 1, "C1": 1, "C2": 1, "C3": 1, "C4": 1, "BL": 1, "H1": 0, "H3": 0}, "steam": {"seat2": 6}}
def ben(brand, key, n):
    return _B[brand][_FIX[brand].get(key, n % 7)]
