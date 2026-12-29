class_name Story
## The case being played. Each file in scripts/cases holds one case's words, clues and logic.

static var BOOKS := {"star": MidnightStar, "nightingale": Nightingale, "gullrock": GullRock}

static var INFO: Dictionary = MidnightStar.INFO
static var ARRIVE: Dictionary = MidnightStar.ARRIVE
static var AFTER: Dictionary = MidnightStar.AFTER
static var SUSPECTS: Dictionary = MidnightStar.SUSPECTS
static var CLUES: Dictionary = MidnightStar.CLUES
static var STEPS: Array = MidnightStar.STEPS
static var TALK: Dictionary = MidnightStar.TALK
static var ACCUSE: Array = MidnightStar.ACCUSE
static var ENDING: Array = MidnightStar.ENDING
static var CATS: Dictionary = MidnightStar.CATS


static func use(id: String) -> void:
	var b = BOOKS[id]
	INFO = b.INFO
	ARRIVE = b.ARRIVE
	AFTER = b.AFTER
	SUSPECTS = b.SUSPECTS
	CLUES = b.CLUES
	STEPS = b.STEPS
	TALK = b.TALK
	ACCUSE = b.ACCUSE
	ENDING = b.ENDING
	CATS = b.CATS


## Which case a location belongs to.
static func of_level(level: String) -> String:
	for id in BOOKS:
		if level in BOOKS[id].INFO.levels:
			return id
	return "star"
