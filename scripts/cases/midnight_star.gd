class_name MidnightStar
## Case 1: all words, clues and case logic. No engine work here, so it is easy to edit and test.

const INFO := {
	"id": "star", "title": "The Midnight Star", "blurb": "A famous sapphire vanishes from a theatre in a one-minute blackout.",
	"levels": ["office", "street", "theatre", "backstage", "rooftop"],
	"cast": "characters",
	"music": ["theme", "rain_in", -16.0],
	"opening": [
		"New Albery, 1947. It had rained for nine days.",
		"The kind of rain that washes the colour out of everything.",
		"I'd just solved the case of Mrs Plum's prize marrow. It was the goat.",
		"Then, at twenty to ten, a telegram slid under my door...",
	],
	"not_evidence": ["telegram", "gem"],
	"named": "Augustus Finch. Let me show you how I know.",
	"finale": ["theatre", "clue:gem", "Everyone's on the stage. Time to tell them how it was done."],
}

## Said on first entering each location.
const ARRIVE := {
	"office": "Move with W A S D and look with the mouse. Press E to look closely at things.",
	"street": "The Meridian Theatre. Usually you can see it from the moon. Tonight, not one bulb is lit.",
	"theatre": "Red velvet, gold paint, and one very empty glass case.",
	"backstage": "The glowing trail runs down the corridor. Somebody was in a hurry.",
	"rooftop": "The rain has stopped. And there's the old star sign, dark as a coal cellar.",
}

## Said after putting a clue away.
const AFTER := {
	"footprints": "Step, tap. Step, tap. They go off the side of the stage.",
	"gem": "Got you. Now I need everyone on that stage.",
}

const SUSPECTS := {
	"finch": {"name": "Augustus Finch", "role": "Theatre owner", "pitch": 0.75, "color": Color(0.85, 0.75, 0.55)},
	"vivienne": {"name": "Vivienne Vale", "role": "Star singer", "pitch": 1.45, "color": Color(0.55, 0.8, 0.9)},
	"zoltan": {"name": "The Great Zoltan", "role": "Magician", "pitch": 0.95, "color": Color(0.9, 0.5, 0.45)},
	"dot": {"name": "Dot Pepper", "role": "Lighting technician", "pitch": 1.7, "color": Color(0.95, 0.8, 0.35)},
}

## image: shown flat. model: shown in 3D and turned by hand. detail: found by turning it over.
const CLUES := {
	"telegram": {"name": "Finch's telegram", "image": "telegram", "text": "The Midnight Star vanished during a one-minute blackout at nine o'clock sharp. The doors were locked, so the gem must still be in the building."},
	"newspaper": {"name": "The Evening Lantern", "image": "newspaper", "text": "The Meridian Theatre is deep in debt. Its owner says the show must go on."},
	"watch": {"name": "Gold pocket watch", "image": "watchtag", "model": "watch", "turn": Vector3(0, 0, -1), "text": "For sale in the pawnshop window: a gold watch, sold to the shop on 3 November.", "detail": "Engraved on the back: 'A.F.' Somebody with those initials needed money."},
	"timer": {"name": "Clockwork timer", "model": "timer", "turn": Vector3(0, 0, -1), "text": "Wired into the fuse box and set for nine o'clock. The blackout was planned, and nobody had to be here when it happened.", "detail": "Stamped on the back: 'Bell & Hollis, No. 7'. It is one of a numbered set."},
	"case": {"name": "Empty display case", "model": "cushion", "turn": Vector3(0, 1, 0.3), "text": "The lock is undamaged, so the thief had a key.", "detail": "The cushion is covered in moondust, the stage powder that glows. Whoever took the gem has it on their shoes!"},
	"footprints": {"name": "Glowing footprints", "image": "", "text": "Moondust footprints lead from the display case to the backstage door. Beside each right foot is a small round dot, like the tip of a walking stick."},
	"callsheet": {"name": "Crew call sheet", "image": "callsheet", "text": "The whole crew signed it: Zoltan was stuck inside his own cabinet from 8.50 until 9.20."},
	"viv_key": {"name": "Vivienne's case key", "model": "key", "turn": Vector3(0, 0, -1), "text": "There are only two keys to the display case. This one hangs on a ribbon by the mirror.", "detail": "It is wrapped in a florist's seal dated this morning. Nobody has used this key tonight."},
	"clocks": {"name": "The clock collection", "image": "", "text": "Bell & Hollis clocks, numbered 5, 6, 8 and 9. There is a clean gap in the dust where No. 7 should be."},
	"policy": {"name": "Insurance policy", "image": "policy", "text": "If the Midnight Star is stolen, Augustus Finch is paid £50,000. The policy started one week ago."},
	"notice": {"name": "Final notice", "image": "notice", "text": "Unless £48,000 is paid by the end of the month, the theatre must close."},
	"gem": {"name": "The Midnight Star", "model": "gem", "turn": Vector3(0, 1, 0), "text": "Hidden in plain sight, among the lamps of a giant star.", "detail": "Tilt it to the light and a six-pointed star glides across the blue. It's the real thing."},
}

## Ordered goals: done when `done` is true. Hints get more direct.
const STEPS := [
	{"done": "clue:telegram", "goal": "Read the telegram on your desk", "hints": ["Your desk is by the window. Look for a yellow slip of paper."]},
	{"done": "torch", "goal": "Unlock the desk drawer and take your torch", "hints": ["The label says the combination is kept by 'the one who never moves with the times'.", "Something on your wall should be moving, but isn't.", "The wall clock stopped at 3:45. Try 3, 4, 5."]},
	{"done": "at:street", "goal": "Leave for the Meridian Theatre", "hints": ["Your office door is across the room from the window."]},
	{"done": "power", "goal": "Get the theatre's lights back on", "hints": ["Dot Pepper is in the alley to the right of the theatre, just past the postbox. The fuse box is on the wall beside her.", "Open the fuse box and start with the tile next to the battery. Turn it until it lights up with its wire pointing up, not down.", "Now turn the next tile along until the glow reaches it, and carry on to the bulb. If the glow runs off the edge, turn the last tile again."]},
	{"done": "clue:timer", "goal": "Look closely at the odd clock in the fuse box", "hints": ["Something that isn't a fuse is wired into the box. Turn it over when you have it."]},
	{"done": "at:theatre", "goal": "Go into the theatre", "hints": ["The front doors are under the big glowing sign."]},
	{"done": "met:finch", "goal": "Speak to the owner, Mr Finch", "hints": ["Mr Finch is waiting near the stage, leaning on his stick."]},
	{"done": "clue:case", "goal": "Examine the display case on the stage", "hints": ["Take the steps at the side of the stage.", "Turn the cushion until you can see the top of it."]},
	{"done": "prints", "goal": "Make the moondust glow with the stage lights", "hints": ["Dot's lighting desk is at the back of the stalls. Her lighting plot is beside it.", "The plot says red and blue together wake up moondust.", "Red up, blue up, green all the way down."]},
	{"done": "clue:footprints", "goal": "Examine the glowing footprints", "hints": ["Go back up on the stage and look at the floor by the display case."]},
	{"done": "at:backstage", "goal": "Follow the footprints backstage", "hints": ["The trail leads to the door at the side of the stage."]},
	{"done": "clue:callsheet", "goal": "Find out what Zoltan was doing at nine o'clock", "hints": ["Zoltan's vanishing cabinet is in the prop store. His poster hangs in the corridor.", "The rhyme on the poster gives the order: love, luck, riches, spade.", "Heart, club, diamond, spade."]},
	{"done": "clue:viv_key", "goal": "Search Vivienne's dressing room", "hints": ["Vivienne's room has a star on the door. Look by the mirror."]},
	{"done": "clue:clocks", "goal": "Look around Mr Finch's office", "hints": ["The footprints end at Mr Finch's office. He collects something."]},
	{"done": "safe", "goal": "Open the safe in Mr Finch's office", "hints": ["There's a reminder note on the desk with three questions.", "The theatre's own poster gives the hour and the address. The star's door is just down the corridor.", "8, then 24, then 3."]},
	{"done": "at:rooftop", "goal": "Use the brass key to reach the roof", "hints": ["The roof stairs are at the far end of the backstage corridor."]},
	{"done": "sign", "goal": "Light up the great star sign", "hints": ["Each switch flips its own point and the two next to it.", "Lamps can be off or on, so pressing the same switch twice does nothing. Try each switch once at most.", "HINT_SIGN"]},
	{"done": "clue:gem", "goal": "Look at the lamp in the centre of the star", "hints": ["Four hundred bulbs and one that shines blue..."]},
	{"done": "solved", "goal": "Return to the stage and name the culprit", "hints": ["Go down through backstage to the theatre. Everyone is waiting on the stage.", "Open your notebook. Who had a key, a stick, a missing clock and a reason?"]},
]

## topic: [button label, needs (clue/flag or ""), lines]. Lines starting with ">" are Quill's.
const TALK := {
	"dot_street": {
		"hello": ["Detective Quill? Dot Pepper, I run the lights. Mind the puddles!", "The whole theatre went dark at nine. I got the emergency lamps going, but the main power is still out."],
		"topics": [
			["What happened?", "", ["I was at my lighting desk at the back of the stalls. Nine o'clock on the dot, everything went black.", "One minute later the lamps came up and the sapphire was gone."]],
			["Can you fix it?", "!power", ["Somebody has jumbled the wiring in this fuse box. Turn the tiles so the wire runs from the battery to the bulb.", ">Like a very dangerous jigsaw.", "I've switched it off at the mains. It's only a jigsaw."]],
			["About this timer", "clue:timer", ["That isn't mine! A clockwork timer, wired to cut the power at nine for one minute.", "So the thief didn't need to be anywhere near the fuse box."]],
		]},
	"dot_theatre": {
		"hello": ["You got the lights back! I owe you a bun.", "This is my lighting desk. Three levers: red, green and blue."],
		"topics": [
			["Where were you at nine?", "", ["Right here. Everyone in the back rows heard me say 'Oh, crumbs' when it went dark."]],
			["What is moondust?", "clue:case", ["Glittery stage powder. You can't see it in ordinary light, but in the right colours it glows like the moon.", "Which colours? It's on my lighting plot, there by the desk."]],
			["Who carries a stick?", "clue:footprints", ["Zoltan has a wand, but that's tiny. Mr Finch has his walking stick.", "Oh. Oh dear. I like Mr Finch."]],
		]},
	"finch": {
		"hello": ["Detective! Thank goodness. Augustus Finch, owner of the Meridian.", "My beautiful sapphire, stolen! In front of a full house! It's a catastrophe."],
		"topics": [
			["Where were you at nine?", "", ["Up in my box, watching the show. I never set foot on the stage all evening.", ">Never?", "Not once. My knee, you see. I need this stick for the stairs."]],
			["Who has keys to the case?", "clue:case", ["Only two people. Miss Vale has one key, and, er, I have the other.", "But mine never leaves my waistcoat pocket!"]],
			["Is the theatre in trouble?", "clue:newspaper", ["Newspapers! We're having a... quiet patch. Nothing for you to worry about."]],
			["About your pocket watch", "clue:watch", ["Ah. Yes. I, um, prefer to ask people the time these days. Much friendlier."]],
			["Your clocks are lovely", "clue:clocks", ["You've been in my office? One to nine, the finest set in the city!", ">Number seven is missing.", "Is it? How... how careless of me."]],
			["Who do you suspect?", "", ["Zoltan, of course! The man makes things vanish for a living."]],
		]},
	"zoltan": {
		"hello": ["You stand before ZOLTAN! Master of mystery! Lord of the unknown!", "Could you help me with my cabinet? The door has locked itself again."],
		"topics": [
			["Where were you at nine?", "", ["I was... somewhere mysterious.", ">Where, exactly?", "The proof is inside this cabinet, on a sheet of paper. I'd rather not say it aloud. It's embarrassing."]],
			["How does the lock work?", "!cabinet", ["Four suits, in the order of my famous rhyme. It's on my poster in the corridor.", "I wrote it so I'd never forget. Then I forgot it."]],
			["You were stuck inside!", "clue:callsheet", ["Half an hour! In the dark! With only one sandwich!", "Please don't tell the Magic Circle."]],
			["Did you see anyone?", "clue:callsheet", ["I saw nothing, but I heard somebody go by just after nine. Step, tap. Step, tap. Step, tap."]],
			["What did Finch ask you?", "clue:clocks", ["Last week he asked me the best way to hide something shiny.", "I told him the oldest trick there is: hide it among things that look the same."]],
		]},
	"vivienne": {
		"hello": ["Come in, Detective. Vivienne Vale. Excuse the flowers, there are always flowers.", "I was singing when it happened. In the dark, darling. I didn't miss a note."],
		"topics": [
			["You sang through it?", "", ["Of course. The whole audience heard me from start to finish.", "You can't creep about stealing sapphires while holding a top C."]],
			["What about your key?", "clue:viv_key", ["The florist sealed it up with my bouquet this morning, for luck. I haven't touched it since."]],
			["Do you own the sapphire?", "", ["It belongs to the theatre. It's called the Midnight Star, and so am I. We're both very sparkly."]],
			["How is Mr Finch?", "", ["Worried. He hums when he's worried, and he's been humming for a month.", "He used to say this theatre was his whole heart."]],
			["What is up on the roof?", "clue:clocks", ["The old star sign! It hasn't worked in years. Funny thing, though.", "Mr Finch went up there tonight, in the rain, in his best shoes."]],
		]},
}

const ACCUSE := [
	{"q": "Who took the Midnight Star?", "answer": "finch", "kind": "suspect", "wrong": {
		"vivienne": "The whole audience heard Vivienne sing right through the blackout. And her key is still sealed.",
		"zoltan": "Zoltan was locked in his own cabinet from 8.50 until 9.20. The whole crew signed the call sheet.",
		"dot": "Dot was at her desk at the back of the stalls, and the back rows all heard her say 'Oh, crumbs'."}},
	{"q": "How did the culprit put out the lights without being there?", "answer": "timer", "kind": "clue", "right": "Clock No. 7, missing from Mr Finch's own shelf, was wired to the fuse box."},
	{"q": "What shows that Mr Finch was on the stage?", "answer": "footprints", "kind": "clue", "right": "He said he never set foot on the stage. The moondust says otherwise: footprints, and the tip of a walking stick."},
	{"q": "Why did he do it?", "answer": "policy", "also": ["notice"], "kind": "clue", "right": "The bank wanted £48,000. The insurance would pay £50,000. He was trying to save his theatre."},
]

const ENDING := [
	["finch", "It's true. Every word. I thought if the Star was stolen, the insurance would save us."],
	["finch", "I hid it in the old sign. I couldn't bear for it to leave the building, you see."],
	["vivienne", "Oh, Augustus. Why didn't you just ask us for help?"],
	["dot", "Hang on. Has anyone looked outside?"],
	["dot", "The star sign's lit for the first time in years. There's a queue all the way round the block!"],
	["zoltan", "They have come to see the theatre where a sapphire hid among the stars! Zoltan could not have planned it better."],
	["finch", "I'll tell the insurers the truth tonight, and put right what I did. Then, if you'll still have me... I'd like to sell some tickets."],
	["quill", "The rain stopped around midnight. The Star went back in its case, and the Meridian sold out for a year."],
	["quill", "Funny thing about the truth. It's always there. You only have to turn on the right light."],
]

const CATS := {
	"office": "Biscuit, the theatre cat. How did you get in here?",
	"street": "Biscuit is keeping dry. Sensible animal.",
	"theatre": "Biscuit has the best seat in the house.",
	"backstage": "Biscuit is guarding the costumes. Mostly by sleeping near them.",
	"rooftop": "Biscuit is watching the pigeons. The pigeons are watching Biscuit.",
}
