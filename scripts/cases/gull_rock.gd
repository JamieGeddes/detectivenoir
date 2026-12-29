class_name GullRock
## Case 3: The Phantom of Gull Rock. All words, clues and case logic.

const INFO := {
	"id": "gullrock", "title": "The Phantom of Gull Rock", "blurb": "A lighthouse goes dark, a ghostly bell tolls in the fog, and a golden ship's bell is gone.",
	"levels": ["cottage", "shore", "tower", "lamproom", "cave"],
	"cast": "islanders",
	"music": ["island", "sea", -14.0],
	"opening": [
		"March 1948. A hundred years ago tonight, the good ship Marigold ran on to Gull Rock.",
		"Her golden bell has hung in the lighthouse ever since. I was invited to the birthday party. There was going to be cake.",
		"But the sea and I don't get along. I went straight from the ferry to a quiet corner, and lay down until the room stopped moving.",
		"At nine o'clock the great light went out. Then, somewhere in the fog, a bell began to toll...",
	],
	"not_evidence": ["bell"],
	"named": "Ottoline Wisp. A ghost with a gramophone.",
	"finale": ["cottage", "clue:bell", "The whole island is here, and so is the cake. Time to lay this ghost to rest."],
	"repairs": [["boots", "stuffing"], ["ropes", "bell"]], # Puzzles that lead straight to a clue.
}

const ARRIVE := {
	"cottage": "The keeper's cottage. Move with W A S D and look with the mouse. Press E to look closely at things.",
	"shore": "Fog as thick as porridge. I can hear the sea on every side.",
	"tower": "Cold, dark, and it smells of paraffin. Something should be hanging from that beam.",
	"lamproom": "Two hundred and six steps. I counted every one.",
	"cave": "So the smugglers' tunnel is real. Mind the puddles.",
}

const AFTER := {
	"hook": "Ghosts don't usually need something to stand on.",
	"tap": "No ghost did that. Somebody wanted this rock in the dark.",
	"radiolog": "A bell for eighteen minutes, and nineteen verses. That accounts for two people, at least.",
	"record": "Our phantom comes with a handle and a spare needle.",
	"bootprint": "Fresh, too. There's a rack of boots in the cottage. I should compare them.",
	"stuffing": "Big boots, small feet. Somebody wanted us to blame the Captain.",
	"birdbook": "I'm no expert, but penguins would be news.",
	"tidetable": "Now, who told me they were on the beach?",
	"order": "So that's what it was for. Melted!",
	"bell": "Not gold at all. Time to get everyone together in the cottage.",
}

const SUSPECTS := {
	"hester": {"name": "Hester Crane", "role": "Lighthouse keeper", "pitch": 1.05, "color": Color(0.6, 0.75, 0.95)},
	"captain": {"name": "Captain Dredge", "role": "Ferryman", "pitch": 0.72, "color": Color(0.95, 0.8, 0.4)},
	"ottoline": {"name": "Ottoline Wisp", "role": "Ghost hunter and author", "pitch": 1.4, "color": Color(0.5, 0.88, 0.8)},
	"tull": {"name": "Dr Ambrose Tull", "role": "Bird-watcher", "pitch": 0.95, "color": Color(0.8, 0.8, 0.55)},
}

const CLUES := {
	"hook": {"name": "The empty hook", "image": "", "text": "The golden bell was lifted off its hook, not torn off. Somebody stood on the tool box to reach it, and left wet sand on the lid."},
	"tap": {"name": "The drained fuel tank", "image": "", "text": "The tap under the generator's tank has been turned full on. The fuel ran away down the drain, and the great light went out."},
	"radiolog": {"name": "Coastguard radio log", "image": "radiolog", "text": "Hester was on the radio from 9.02 to 9.20 without a break. The coastguard could hear the bell the whole time, and Captain Dredge singing down on his boat."},
	"boardletter": {"name": "Letter from the Lights Board", "image": "boardletter", "text": "The Board may close Gull Rock and send its keeper ashore. It all depends on how many visitors come to see the golden bell."},
	"bill": {"name": "The Captain's bill", "image": "bill", "text": "Captain Dredge owes £80 for a new engine. He has been paying it off, a little every month."},
	"record": {"name": "Gramophone record", "model": "record", "turn": Vector3(0, 0, -1), "text": "It was on a wind-up gramophone, hidden in the rocks behind the cottage with its horn pointing out to sea.", "sound": "toll", "detail": "The label on the back says 'Sound effects: ship's bell, tolling. 3 minutes.' And in pencil: 'O. Wisp'."},
	"bootprint": {"name": "Print in the cave", "image": "bootprint", "text": "A big boot, pressed into the wet sand of the smugglers' cave. The heel has a notch in it, and one nail is missing."},
	"stuffing": {"name": "Paper from the boots", "image": "stuffing", "text": "The print was made by the Captain's spare sea boots. The toes are stuffed with crumpled pages from a book about birds, to make them fit somebody smaller."},
	"birdbook": {"name": "Dr Tull's bird book", "image": "birdbook", "text": "Four pages have been torn out. His list of birds seen on Gull Rock has three penguins on it. The nearest penguin is about seven thousand miles away."},
	"binoculars": {"name": "Dr Tull's binoculars", "model": "binoculars", "turn": Vector3(0, -1, 0), "text": "Very smart. Not a scratch on them.", "detail": "The shop's paper is still stuck over the glass. Nobody has ever looked through these."},
	"tidetable": {"name": "Tide table", "image": "tidetable", "text": "The height of the sea for every hour tonight. The highest tide of the spring comes just after nine."},
	"order": {"name": "Letter to Dr Tull", "image": "order", "text": "A gold dealer has promised him £9,000 for 'one ship's bell, no questions asked'. They mean to melt it down on Monday."},
	"bell": {"name": "The Marigold's bell", "model": "bell", "turn": Vector3(0, -1, 0), "text": "It was in a sack at the bottom of the pool, waiting for somebody to fetch it by boat.", "sound": "toll", "detail": "Inside, under the gold paint, it is plain brass. Scratched there: 'Real gold sold, 1849, to feed the crew's families. Don't tell. Nell Crane.'"},
}

const STEPS := [
	{"done": "torch", "goal": "Find your torch", "hints": ["You never go anywhere without it. It's in your coat.", "Your coat is on the end peg, beside the front door."]},
	{"done": "met:ottoline", "goal": "Ask what has happened", "hints": ["There are two people in the cottage. One of them can't wait to tell you.", "Speak to Ottoline Wisp, by the fire."]},
	{"done": "at:shore", "goal": "Go outside", "hints": ["The front door is beside the coat pegs."]},
	{"done": "met:captain", "goal": "Speak to the ferryman", "hints": ["Captain Dredge is down on the jetty, beside his boat.", "The jetty is straight ahead as you leave the cottage, a little to the left."]},
	{"done": "at:tower", "goal": "Go into the lighthouse", "hints": ["Follow the path along the shore. The door has a lantern over it."]},
	{"done": "power", "goal": "Get the generator going", "hints": ["The generator is by the wall in the bottom of the lighthouse. Its tank is empty.", "Fill the 5 litre can, and pour what you can into the 3. That leaves 2 litres.", "Tip out the 3, pour the 2 litres into it, then fill the 5 again. Now top up the 3 from it."]},
	{"done": "at:lamproom", "goal": "Climb to the lamp room", "hints": ["The stairs go up the inside of the tower wall."]},
	{"done": "met:hester", "goal": "Speak to the keeper", "hints": ["Hester Crane is up in the lamp room, beside the great lens."]},
	{"done": "lamp", "goal": "Set the great lens straight", "hints": ["The lens is in the middle of the lamp room. Turn its prisms to steer the light.", "HINT_PRISMS"]},
	{"done": "clue:radiolog", "goal": "Find out what the coastguard heard", "hints": ["Hester was on the radio when the bell rang. Somebody will have kept a record.", "The log is beside the radio, in the lamp room."]},
	{"done": "clue:record", "goal": "Find out where the ghostly bell came from", "hints": ["Now that the light is turning, look for something shining outside.", "Try the rocks behind the cottage, at the far end of the shore from the lighthouse."]},
	{"done": "asked:ottoline:3", "goal": "Ask Ottoline about the record", "hints": ["Her name is on the label. She's by the fire in the cottage."]},
	{"done": "hatch", "goal": "Find another way out of the lighthouse", "hints": ["Nobody came out of the lighthouse door with a bell. Hester knows a story about smugglers.", "There's an old chart on the cottage wall, with a rhyme. Look at its compass: north is at the bottom.", "Three down, five right, two up, one left."]},
	{"done": "at:cave", "goal": "Go down into the tunnel", "hints": ["The way down was hidden under the old barrel, in the bottom of the lighthouse."]},
	{"done": "clue:bootprint", "goal": "Search the smugglers' cave", "hints": ["Somebody has walked across the wet sand. Your Detective's Eye (Q) will show where."]},
	{"done": "clue:stuffing", "goal": "Match the print to a pair of boots", "hints": ["The boot rack is by the cottage door. The ladder in the cave is a short cut.", "Look for diamonds on the sole, and a notch in the heel. Then count the nails.", "The Captain's."]},
	{"done": "clue:birdbook", "goal": "Find where the pages in the boots came from", "hints": ["They were torn from a book about birds. Who has one of those?", "Dr Tull's things are on the window seat in the cottage."]},
	{"done": "asked:tull:0", "goal": "Ask Dr Tull where he was at nine", "hints": ["He's by the window in the cottage."]},
	{"done": "clue:tidetable", "goal": "Check the tides", "hints": ["There's a board with the tide table on it, outside, where the jetty begins."]},
	{"done": "tide", "goal": "Test Dr Tull's story against the tide", "hints": ["Look at the tide board again.", "He said nine o'clock. How high was the sea by then?", "Set the hour to 9 pm and the sea to 4.7 metres."]},
	{"done": "clue:order", "goal": "Search Dr Tull's coat", "hints": ["It's hanging on the pegs in the cottage, beside where yours was."]},
	{"done": "clue:bell", "goal": "Haul up whatever is in the pool", "hints": ["Four ropes run into the pool at the far end of the cave.", "Start at the sack, and follow its rope back up with your finger.", "The green ring."]},
	{"done": "solved", "goal": "Tell everyone what happened, in the cottage", "hints": ["Everyone is waiting in the cottage. Speak to any of them.", "There were two secrets on this island tonight. The person with the ghost and the person with the bell weren't the same."]},
]

const TALK := {
	"ottoline": {
		"hello": ["Detective, you're up! Ottoline Wisp, ghost hunter. You'll have read my books.", "It came! At nine o'clock the light went out, and a bell began to toll, out at sea. The Phantom of Gull Rock!", "And when we went to look, the Marigold's golden bell had vanished from the lighthouse. A hundred years to the very night!"],
		"topics": [
			["What is the golden bell?", "", ["The ship's bell of the Marigold. Somebody rang it all night long, so that everyone could find their way ashore.", "They say her captain will come back for it one day. I've sold four thousand books on the strength of that."]],
			["Where were you at nine?", "", ["Out on the rocks behind the cottage, listening to the phantom. All alone, I'm afraid. The spray quite ruined my shoes."]],
			["Who else is on the island?", "", ["Hester Crane keeps the light. Captain Dredge runs the ferry. Dr Tull, over there, watches birds.", "And nobody can leave in this fog."]],
			["Is this your record?", "clue:record", ["Oh, bother. Yes. It's a ship's bell, from the cupboard at the radio station.", "I only wanted a ghost for chapter nine! It lasts three minutes, and then somebody has to wind the handle and start it again.", ">So you were crouched beside it the whole time?", "Six goes. My arm still aches. But I never touched the light, and I never touched the real bell. I swear on my typewriter."]],
			["Did anyone know about your ghost?", "clue:record", ["Only Dr Tull. He helped me carry the gramophone down after tea. He thought it was a marvellous joke.", "He asked me exactly what time it would start."]],
		]},
	"captain": {
		"hello": ["Ahoy, Detective! Feeling better? You went as green as a pickle on the crossing.", "Captain Dredge, of the good ferry Saucy Haddock. It's a bad business, this. No light, and thick fog.", "Hester's up in the lighthouse. Go and see if you can help her, would you? There are ships out there."],
		"topics": [
			["Where were you at nine?", "", ["Aboard my boat, coiling rope. And singing, to keep the ghost off. All nineteen verses of 'The Haddock and the Mermaid'."]],
			["Did you see anyone?", "", ["I can see the lighthouse door from here, with that lantern over it. Hester ran in when the light failed.", "Nobody else went in, and nobody came out, till we all went up to look. I'd swear to that."]],
			["Is this your bill?", "clue:bill", ["Aye. New engine. I pay off a bit each month, and they send me a rude letter in between.", "I'd never rob Hester, if that's what you're thinking. She knits my socks."]],
			["Are these your boots?", "clue:stuffing", ["My best sea boots! I left them on the rack at teatime. I wear slippers aboard, it's kinder to the paintwork.", "What's all that paper doing in them? My feet fill them right to the end."]],
		]},
	"hester": {
		"hello": ["Hester Crane, keeper. Thirty years, and this light has never once gone out. Not till tonight.", "I ran up here in the dark and walked straight into the lens. Now half the prisms are crooked.", "You've a steady hand, Detective. Help me set them straight?"],
		"topics": [
			["Where were you at nine?", "", ["In the cottage, washing up. The window went dark and I ran. I was on the radio, warning the ships, two minutes later."]],
			["Did you pass anyone on the way?", "", ["It was as black as a boot in there. I could have passed an elephant."]],
			["When did you last see the bell?", "", ["Half past eight. I gave it a polish for the party. It has hung there since my great-grandmother Nell kept the light.", "She's the one who rang it, the night the Marigold struck."]],
			["Is there another way out of the tower?", "", ["Not that I know of. But Gran used to say the smugglers had one.", "There's an old chart of theirs on the cottage wall, with a rhyme. I never could make it come out right."]],
			["They want to close the light?", "clue:boardletter", ["They say one lonely rock isn't worth a keeper. I hoped tonight would change their minds.", "People come to see that bell, Detective. Without it, I've lost."]],
		]},
	"tull": {
		"hello": ["Tull. Dr Ambrose Tull. I watch birds. A most upsetting evening, what with the ghost."],
		"topics": [
			["Where were you at nine?", "", ["On the beach, from half past eight until half past nine. Standing on the sand, counting oystercatchers by lantern light.", "Forty-one of them. Then all that ringing scared them off."]],
			["What do you make of the phantom?", "", ["I'm a man of science, Detective. But I know what I heard. If the sea wants its bell back, I say we let the sea keep it."]],
			["What is your favourite bird?", "clue:birdbook", ["Oh. Er. The big one. With the wings."]],
			["You counted three penguins?", "clue:birdbook", ["Small ones. Very shy."]],
			["Your bird book has pages missing", "clue:birdbook", ["Moths, I expect. Terrible things, moths. They go straight for the puffins."]],
		]},
}

const ACCUSE := [
	{"q": "First, the phantom. Who made the ghostly bell ring?", "answer": "ottoline", "kind": "suspect", "right": "Ottoline Wisp. A gramophone, a record of a bell, and a chapter to finish. Naughty, but no theft.", "wrong": {
		"hester": "Hester was on the radio the whole time the bell was ringing. The coastguard wrote it down.",
		"captain": "The Captain was singing. All nineteen verses. The coastguard could hear him and the bell together.",
		"tull": "Dr Tull knew about the ghost, but it wasn't his. Whose name was on the record?"}},
	{"q": "But the phantom wasn't the thief. Who took the Marigold's bell?", "answer": "tull", "kind": "suspect", "right": "Dr Ambrose Tull. You heard there would be a ghost, and you gave it a crime to be blamed for.", "wrong": {
		"ottoline": "The record lasts three minutes, and the bell rang for eighteen. Ottoline was winding that handle all along. She couldn't have been in the lighthouse.",
		"hester": "Hester was talking to the coastguard from two minutes past nine. She had no time to hide a bell in a cave.",
		"captain": "They were the Captain's boots, but his feet fill them. Whoever wore them had to stuff the toes with paper. And he was heard singing on his boat."}},
	{"q": "Dr Tull says he was standing on the beach at nine. What shows that he wasn't?", "answer": "tidetable", "kind": "clue", "right": "It was the highest tide of the spring. At nine o'clock that beach was nearly three metres under water. The oystercatchers would have needed snorkels."},
	{"q": "What shows that he was down in the smugglers' cave?", "answer": "stuffing", "also": ["birdbook"], "kind": "clue", "right": "He borrowed the Captain's boots, so that we'd follow the wrong feet. But he stuffed the toes with pages from his own bird book."},
	{"q": "Why did he take it?", "answer": "order", "kind": "clue", "right": "He's no bird-watcher. He had promised the bell to a gold dealer for nine thousand pounds, and on Monday they would have melted it."},
]

const ENDING := [
	["tull", "Bother. I knew I should have read the bird book, instead of wearing it."],
	["captain", "In my best boots, too!"],
	["ottoline", "I'm so sorry, Hester. I only wanted a ghost. I never meant to give a thief his chance."],
	["hester", "You'll put it right by writing it all down properly, Ottoline. The true story, this time."],
	["tull", "Nine thousand pounds of gold, and I dropped it in a puddle."],
	["quill", "Nine shillings' worth of brass. Look inside, Hester. It's signed by your great-grandmother."],
	["hester", "'Real gold sold, 1849, to feed the crew's families.' Oh, Nell. She never told a soul."],
	["ottoline", "But that's better than a ghost! That's a whole book! People will come from everywhere to see it."],
	["captain", "Then they'll need a ferry. And I'll need a bigger boat. Dr Tull can come across with me now, to the police station. I'll sing to him."],
	["tull", "Not all nineteen verses?"],
	["quill", "The fog lifted at midnight. We rang the bell a hundred times, once for every year, and then we cut the cake."],
	["quill", "The Lights Board counted two thousand visitors that summer. Gull Rock still has its keeper, and its light has never gone out since."],
]

const CATS := {
	"cottage": "Biscuit! You came for the cake, didn't you?",
	"shore": "Biscuit is waiting for the fishing boats. Biscuit is an optimist.",
	"tower": "Biscuit walked up all those steps, saw the view, and walked down again.",
	"lamproom": "Biscuit has found the only warm bulb on the island.",
	"cave": "Biscuit says the smugglers left no fish. Biscuit has checked.",
}
