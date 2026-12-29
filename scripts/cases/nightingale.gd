class_name Nightingale
## Case 2: The Clockwork Nightingale. All words, clues and case logic.

const INFO := {
	"id": "nightingale", "title": "The Clockwork Nightingale", "blurb": "A priceless mechanical bird vanishes from a train stuck in the snow.",
	"levels": ["sleeper", "dining", "trackside", "cab", "van"],
	"cast": "passengers",
	"music": ["train", "wind", -16.0],
	"opening": [
		"December 1947. My first holiday in six years.",
		"One ticket on the Northern Comet, the night train to Frostwick. No clues. No suspects. Just a warm bunk.",
		"At twenty past eleven, the train hit a snowdrift. I hit the floor.",
		"Then the lights went out, and somebody started shouting about a bird...",
	],
	"not_evidence": ["bird"],
	"named": "Lady Honoria Blythe. You nearly had us all fooled.",
	"finale": ["dining", "clue:bird", "Everyone's here, and the bird is singing. Time to tell them how it was done."],
	"repairs": [["punches", "punchlist"], ["song", "bird"]], # Puzzles that lead straight to a clue.
}

const ARRIVE := {
	"sleeper": "Pitch dark, and getting colder. Move with W A S D and look with the mouse. Press E to look closely at things.",
	"dining": "Candles, cocoa, and three worried passengers.",
	"trackside": "Snow up to the axles, and not a sound for miles.",
	"cab": "The fire's still in. It's the warmest place on the train.",
	"van": "The bump has thrown the luggage everywhere.",
}

const AFTER := {
	"snow": "One set of tracks, and they're the driver's. So the bird is still on this train.",
	"case": "Picked with a hatpin. Our thief is neat, quick, and owns a hat.",
	"ticket": "A crescent moon. Mr Pike uses a different punch for every passenger.",
	"catalogue": "She's selling a bird she doesn't own. Not yet, anyway.",
	"bird": "Found in Miss Lark's piano. But who put it there? Time to talk to everyone.",
}

const SUSPECTS := {
	"pike": {"name": "Barnaby Pike", "role": "Conductor", "pitch": 0.8, "color": Color(0.55, 0.68, 0.95)},
	"professor": {"name": "Professor Thrupp", "role": "Museum curator", "pitch": 1.0, "color": Color(0.8, 0.75, 0.5)},
	"clara": {"name": "Clara Lark", "role": "Pianist", "pitch": 1.5, "color": Color(0.95, 0.65, 0.5)},
	"blythe": {"name": "Lady Honoria Blythe", "role": "Collector", "pitch": 1.25, "color": Color(0.8, 0.62, 0.95)},
}

const CLUES := {
	"log": {"name": "Driver's log", "image": "driverlog", "text": "The train hit the snowdrift at 11.20 exactly. Mr Pike was in the cab with the driver from 10.50 until the bump."},
	"snow": {"name": "Tracks in the snow", "image": "", "text": "One line of big boot prints leads from the engine to the signal box. They are the driver's, made after the bump. Nobody else has left the train."},
	"case": {"name": "The bird's travelling case", "model": "birdcase", "turn": Vector3(0, 0, -1), "text": "Empty. The velvet inside is still shaped like a little bird.", "detail": "A bent hatpin is stuck in the lock. The case was picked open, not smashed."},
	"strip": {"name": "Bell recorder strip", "image": "strip", "text": "A machine in the van prints the time whenever a bell rings or the van door opens. The van was opened at 11.00, while somebody in cabin 3 was ringing for cocoa."},
	"ticket": {"name": "Torn ticket", "image": "ticket", "text": "A scrap of a sleeping car ticket from the floor by the bird's case. The hole punched in it is a crescent moon."},
	"punchlist": {"name": "Pike's punch list", "image": "punchlist", "text": "Star for me, bell for the Professor, heart for Miss Lark. The crescent moon belongs to Lady Blythe."},
	"clock": {"name": "Dining car clock", "image": "stoppedclock", "text": "The bump stopped it dead, with the hands at 11.40."},
	"score": {"name": "The Nightingale's song", "image": "score", "text": "The tune the bird answers to: G, E, C, D, A. Pinned to it is the museum's label, which says 'Maker unknown'."},
	"musicbook": {"name": "Clara's music book", "image": "musicbook", "text": "She wrote down the Professor's snore, heard through the wall at 11.00 by her own alarm clock. It is in B flat."},
	"photo": {"name": "Old photograph", "model": "photo", "turn": Vector3(0, 0, -1), "text": "An old man at a workbench, with a small brass bird in his hands.", "detail": "On the back: 'Grandpa Elias Lark and the Nightingale he made, 1898.' So Clara knows who built it."},
	"catalogue": {"name": "Auction catalogue", "image": "catalogue", "text": "A sale at Frostwick on 2 January. Lot 1 is the Clockwork Nightingale, 'the property of Lady H. Blythe'. The museum has never sold it to her."},
	"bird": {"name": "The Clockwork Nightingale", "model": "bird", "turn": Vector3(0, -1, 0), "text": "It was tucked inside the piano, against the strings of the two dead keys.", "detail": "Engraved underneath, too small to notice: 'E. Lark made me.'"},
}

const STEPS := [
	{"done": "torch", "goal": "Find your torch", "hints": ["You packed it. Your suitcase is in your cabin.", "The suitcase is on the stand at the foot of your bunk."]},
	{"done": "met:pike", "goal": "Find out what the shouting is about", "hints": ["Leave your cabin and go along the corridor, past the other cabins.", "Mr Pike, the conductor, is at the far end by the dining car door."]},
	{"done": "at:dining", "goal": "Go through to the dining car", "hints": ["The door is at the end of the sleeping car, next to Mr Pike."]},
	{"done": "met:professor", "goal": "Speak to Professor Thrupp about the bird", "hints": ["The Professor is by the tables in the dining car, looking miserable."]},
	{"done": "at:trackside", "goal": "Go outside and find the engine", "hints": ["There's a side door at the far end of the dining car, past the piano."]},
	{"done": "at:cab", "goal": "Climb up into the engine", "hints": ["Follow the train to the right as you step off it. The ladder is just behind the big wheels."]},
	{"done": "power", "goal": "Get the steam up for heat and light", "hints": ["The three brass wheels in the cab share out the steam.", "Each wheel moves two needles. Get both the heat and light needles into the green, then check the boiler.", "Set the wheels to 2, 1 and 3."]},
	{"done": "clue:log", "goal": "Look around the engine cab", "hints": ["The driver keeps a log book, on the shelf to the left of the fire."]},
	{"done": "at:van", "goal": "Search the luggage van", "hints": ["Go back through the snow to the dining car.", "The van is through the door beside the dining car clock."]},
	{"done": "luggage", "goal": "Clear the fallen luggage", "hints": ["Put the bags in the order of the stops on the route map. It's on the van wall.", "Click two bags to swap them. Marsh End is first off, Frostwick is last.", "Marsh End, Tolling, Harrow Bank, Pinewick, Owlcote, Frostwick."]},
	{"done": "clue:case", "goal": "Examine the bird's empty case", "hints": ["It's at the far end of the van, where the luggage was.", "Turn the case over until you can see underneath it."]},
	{"done": "clue:ticket", "goal": "Search the floor around the case", "hints": ["There's a scrap of card on the floor near the case. Your Detective's Eye (Q) will show it."]},
	{"done": "clue:strip", "goal": "Find out when the van was opened", "hints": ["There's a machine on the guard's desk in the van, with a long paper strip coming out of it."]},
	{"done": "signal", "goal": "Read the message from the signal box", "hints": ["There's a signal lamp on a post outside, facing up the line.", "Match each group of short and long flashes to the chart.", "The word is a small brown bird: W, R, E, N."]},
	{"done": "clue:score", "goal": "Open the Professor's briefcase", "hints": ["It's in his cabin, number 2, in the sleeping car."]},
	{"done": "clue:punchlist", "goal": "Find out whose ticket has a crescent moon", "hints": ["Mr Pike's clipboard hangs on the wall near him, in the sleeping car.", "Start with the Professor: he has neither the moon nor the heart, and the star is yours.", "Star for you, bell for the Professor, heart for Clara, moon for Lady Blythe."]},
	{"done": "clue:clock", "goal": "Look at the dining car clock", "hints": ["Everyone goes by the clock on the end wall of the dining car."]},
	{"done": "timeline", "goal": "Work out what really happened at eleven o'clock", "hints": ["Look at the dining car clock again. You need the driver's log and the bell strip too.", "The bump happened once, but the clock and the driver's log give different times for it.", "Slide the clock back until the two bumps line up: 20 minutes."]},
	{"done": "clue:catalogue", "goal": "Search Lady Blythe's cabin", "hints": ["Her cabin is number 4, the last one before Mr Pike.", "There's a glossy booklet on her table."]},
	{"done": "clue:bird", "goal": "Play the Nightingale's song on the piano", "hints": ["The piano is in the dining car. The bird sings back when it hears its own tune.", "The tune is on the sheet from the Professor's briefcase. It's in your notebook.", "G, E, C, D, A."]},
	{"done": "solved", "goal": "Name the culprit in the dining car", "hints": ["Everyone is waiting in the dining car. Speak to any of them.", "Open your notebook. Being found with the bird isn't the same as taking it. Whose ticket was in the van?"]},
]

const TALK := {
	"pike": {
		"hello": ["Detective Quill! Barnaby Pike, conductor. Thank heavens you're aboard.", "The Clockwork Nightingale has been stolen! It was in the luggage van, and now it isn't.", "And we're stuck fast in the snow, with no lights and no heat. It's not a good night, all told."],
		"topics": [
			["Who is aboard?", "", ["Professor Thrupp from the museum. Miss Lark, who plays the piano. Lady Blythe, who complains. And you.", "They're all in the dining car, with candles."]],
			["Where were you at eleven?", "", ["Up in the engine with the driver, from ten to eleven until the bump. She writes everything in her log."]],
			["Who can open the van?", "", ["The key hangs on a hook in the dining car. Anyone could borrow it.", "I swept the van at half past ten and locked up after. You could have eaten your dinner off that floor."]],
			["How do I get the lights on?", "!power", ["It all runs on steam from the engine. The driver's walked to the signal box for help.", "Go through the dining car, out of the side door, and along to the cab. Mind the snow."]],
			["What are the ticket punches?", "clue:ticket", ["My own idea! Every passenger gets a different shape. I made notes on my clipboard, there on the wall.", ">Whose is the crescent moon?", "Now you're asking. I do get them muddled. It's all in the notes, if you read them carefully."]],
			["Is the dining car clock right?", "clue:clock", ["I set it myself at New Albery, right to the second!", "Then Lady Blythe kindly offered to wind it for me. Such a thoughtful passenger."]],
		]},
	"professor": {
		"hello": ["Oh, Detective. Professor Linus Thrupp, of the Albery Museum. I've lost the Nightingale!", "A clockwork bird, fifty years old, and it sings like a real one. It goes on show in Frostwick on Wednesday."],
		"topics": [
			["Where were you at eleven?", "", ["Playing cards with Lady Blythe. She won. The clock struck eleven, and we both went off to bed.", "And I, um, may have fallen asleep. I was supposed to be keeping an eye on the van."]],
			["How does the bird work?", "", ["Play it five special notes and it sings back! It can't help itself.", "The tune is in my briefcase. Which I can't open. The lock takes a four-letter word, and I've forgotten it."]],
			["How will you open the briefcase?", "!signal", ["The driver is asking the museum for the word, from the signal box. They'll flash it back to us with a lamp.", "Look for the signal lamp outside. There's a chart of the code beside it."]],
			["Who made the bird?", "clue:score", ["The label says 'Maker unknown'. That isn't quite... well. We never really tried to find out.", ">Perhaps you should."]],
			["You snore, Professor", "clue:musicbook", ["I do not! ...Do I? In B flat? Oh dear."]],
			["Who wants the bird?", "", ["Lady Blythe has tried to buy it twice. We said no twice. She took it very well, considering."]],
		]},
	"clara": {
		"hello": ["Hello. Clara Lark. I play the piano on this train, or I did until it broke.", "Two of the keys just go 'thunk'. They were perfectly all right this evening."],
		"topics": [
			["Where were you at eleven?", "", ["I stopped playing when the clock struck eleven, and went to my cabin, number 3.", "I read for a bit, then rang for cocoa. Twice! Nobody came."]],
			["What's wrong with the piano?", "", ["The bump must have shaken something loose. It's F and B. I haven't dared to look inside."]],
			["Did you hear anything?", "", ["Only the Professor, snoring through the wall. It was so musical that I wrote it down."]],
			["Tell me about the photograph", "clue:photo", ["That's my grandfather, Elias. He built the Nightingale, and nobody remembers.", "I've written to the museum five times. I'd never steal it. I just want his name on the label."]],
			["Do you own a hatpin?", "clue:case", ["Me? I've only got this beret. It stays on by itself."]],
		]},
	"blythe": {
		"hello": ["A detective. How thrilling. Lady Honoria Blythe. You may have heard of my collection.", "Do find that bird quickly. I should like my hot water bottle filled."],
		"topics": [
			["Where were you at eleven?", "", ["Winning at cards. The clock struck eleven just as I played my last ace. Ask the Professor.", "Then I went to bed, and slept like a kitten until that dreadful bump."]],
			["Have you been in the van?", "", ["The luggage van? I? Never. I have people for luggage."]],
			["You wanted the Nightingale", "met:professor", ["I offered a very fair price. Twice. The museum was very rude. Twice."]],
			["Do you own a hatpin?", "clue:case", ["I own forty, Detective. One can't be expected to count them."]],
			["Who do you suspect?", "", ["The piano girl. All those letters she wrote to the museum! I'd look very hard at that piano."]],
			["You wound the clock", "clue:clock", ["I like to be helpful. Is that a crime now?"]],
		]},
}

const ACCUSE := [
	{"q": "Who took the Clockwork Nightingale?", "answer": "blythe", "kind": "suspect", "wrong": {
		"clara": "The bird was in Clara's piano, but at eleven she was in cabin 3, ringing for cocoa. The bell recorder printed it. Somebody wanted us to blame her.",
		"professor": "The Professor was fast asleep at eleven. Clara heard him through the wall, and wrote down the tune.",
		"pike": "Mr Pike was in the engine from ten to eleven until the bump. It's in the driver's log."}},
	{"q": "Lady Blythe was playing cards when the clock struck eleven. What spoils her alibi?", "answer": "clock", "also": ["log", "strip"], "kind": "clue", "right": "The clock was twenty minutes fast, because she had wound it on. It struck eleven at 10.40. That left her plenty of time to reach the van at the real eleven o'clock."},
	{"q": "What shows that she was in the luggage van?", "answer": "ticket", "also": ["punchlist"], "kind": "clue", "right": "She said she'd never been in there. But her ticket, with its crescent moon, was on a floor that Mr Pike swept at half past ten."},
	{"q": "Why did she take it?", "answer": "catalogue", "kind": "clue", "right": "She'd already put the bird in a sale as her own. The museum wouldn't sell, so she had less than a fortnight to get it some other way."},
]

const ENDING := [
	["blythe", "Well. How very tiresome. I suppose the hatpin was careless."],
	["clara", "You hid it in my piano! Everyone would have thought it was me."],
	["blythe", "Only until Frostwick, dear. I'd have fetched it before breakfast. I never dreamed the wretched thing would sing."],
	["pike", "Your ladyship, I'll have that ticket back. You can explain yourself at Frostwick police station."],
	["professor", "Detective, there's something under the wing. 'E. Lark made me.' It's been there for fifty years, and I never looked."],
	["clara", "That's my grandfather."],
	["professor", "Then his name goes on the label, in the biggest letters we have. Miss Lark, would you play at the opening?"],
	["clara", "Only if you promise to stay awake."],
	["pike", "Listen! That's the snowplough. We'll be moving by sunrise!"],
	["quill", "We reached Frostwick nine hours late. Nobody minded. There was cocoa, and a duet for piano and brass bird."],
	["quill", "Clocks can be wrong, and so can labels. That's why it pays to check who wound them, and who wrote them."],
]

const CATS := {
	"sleeper": "Biscuit! You were in my suitcase, weren't you? That explains the jumpers.",
	"dining": "Biscuit has reserved a table for one.",
	"trackside": "Biscuit has discovered snow, and does not approve.",
	"cab": "Biscuit has found the warmest seat on the railway.",
	"van": "Biscuit is not in the lost property. Biscuit is the lost property manager.",
}
