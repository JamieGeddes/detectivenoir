class_name TrainLevels
## The Northern Comet's locations, in the same format as Levels.STAR. Three extra keys:
##   show: {object name: condition for it to be seen}    snow: falling snow
##   specular: how strongly lamps glint on polished wood
## A spot with "solid" also blocks the player while it is switched on.

const WARM := Color(1.0, 0.75, 0.48)
const MOON := Color(0.55, 0.68, 1.0)
const FIRE := Color(1.0, 0.42, 0.12)

const DATA := {
	"sleeper": {
		"name": "The Sleeping Car", "spawn": {"": [2.9, 0.2, 0, 90], "dining": [14.9, -0.6, 0, 90]}, "surface": "carpet", "music": "train", "amb": "wind", "amb_db": -20.0,
		"ambient": [Color(0.45, 0.5, 0.68), 0.75], "fog": 0.01, "exposure": 1.15, "specular": 0.25, "probe": [[7.8, 0, 1.25], [15.6, 3.2, 2.6]],
		"lights": [
			["dir", [4, -14, 9], MOON, 1.2, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [14.9, 0.2, 1.95], WARM, 1.7, 4.5, {"shadow": true, "fog": 0.6}],
			["omni", [2.6, 0.1, 2.25], WARM, 1.8, 3.6, {"pw": true, "shadow": true}],
			["omni", [5.9, 0.1, 2.25], WARM, 1.8, 3.6, {"pw": true, "shadow": true}],
			["omni", [9.2, 0.1, 2.25], WARM, 1.8, 3.6, {"pw": true, "shadow": true}],
			["omni", [12.5, 0.1, 2.25], WARM, 1.8, 3.6, {"pw": true, "shadow": true}],
			["omni", [2.6, -1.0, 2.25], WARM, 1.9, 4.0, {"pw": true}],
			["omni", [7.0, -1.0, 2.25], WARM, 1.9, 4.0, {"pw": true}],
			["omni", [11.4, -1.0, 2.25], WARM, 1.9, 4.0, {"pw": true}],
		],
		"actors": [{"who": "pike", "talk": "pike", "at": [15.0, 1.08, 0], "yaw": -35, "if": "!clue:bird"}],
		"spots": [
			{"n": "P_suitcase", "label": "Open your suitcase", "do": "take:torch", "if": "!torch"},
			{"n": "P_ownticket", "label": "Look at your ticket", "do": "say:My ticket to Frostwick, cabin 1. Mr Pike has punched a neat little star in it."},
			{"n": "P_briefcase", "label": "Open the Professor's briefcase", "do": "clue:score", "need": "signal", "no": "Locked. It wants a four-letter word, and the Professor has forgotten it."},
			{"n": "P_musicbook", "label": "Read the music book", "do": "clue:musicbook"},
			{"n": "P_photo", "label": "Look at the photograph", "do": "clue:photo"},
			{"n": "P_catalogue", "label": "Read the glossy booklet", "do": "clue:catalogue", "need": "clue:punchlist", "no": "I can't go through Lady Blythe's things without a good reason. Not yet."},
			{"n": "P_hats", "label": "Look at the hats", "do": "say:Three enormous hats. Each has a pair of long hatpins, except the purple one. That has only one."},
			{"n": "P_clipboard", "label": "Read Mr Pike's clipboard", "do": "puzzle:punches", "if": "!punches", "need": "clue:ticket", "no": "Mr Pike's notes about ticket punches. Stars, moons, hearts, bells. Charming, but not a clue. Yet."},
			{"n": "P_dining_door", "label": "Go to the dining car", "do": "go:dining", "need": "met:pike & torch", "no": "I should fetch my torch and speak to Mr Pike first."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"dining": {
		"name": "The Dining Car", "spawn": {"": [0.8, 0, 0, -90], "van": [14.2, 0, 0, 90], "trackside": [13.9, -0.9, 0, 45]}, "surface": "carpet", "music": "train", "amb": "wind", "amb_db": -22.0,
		"ambient": [Color(0.6, 0.55, 0.62), 0.36], "fog": 0.012, "exposure": 1.12, "specular": 0.3, "probe": [[7.5, 0, 1.25], [15, 3.2, 2.6]],
		"lights": [
			["dir", [4, -14, 9], MOON, 1.2, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [2.2, 1.12, 1.15], WARM, 0.9, 3.6, {"shadow": true, "fog": 0.5}],
			["omni", [6.4, 1.12, 1.15], WARM, 0.9, 3.6, {"shadow": true, "fog": 0.5}],
			["omni", [6.4, -1.12, 1.15], WARM, 0.8, 3.6, {"fog": 0.5}],
			["omni", [12.6, 1.15, 1.6], WARM, 1.0, 3.6, {"shadow": true, "fog": 0.5}],
			["omni", [2.5, 0, 2.2], WARM, 2.0, 4.5, {"pw": true, "shadow": true}],
			["omni", [6.0, 0, 2.2], WARM, 2.0, 4.5, {"pw": true, "shadow": true}],
			["omni", [9.5, 0, 2.2], WARM, 2.0, 4.5, {"pw": true, "shadow": true}],
			["omni", [13.2, 0, 2.2], WARM, 2.0, 4.5, {"pw": true, "shadow": true}],
		],
		"actors": [
			{"who": "professor", "talk": "professor", "at": [4.3, 1.1, 0], "yaw": -20, "if": "!clue:bird"},
			{"who": "blythe", "talk": "blythe", "at": [8.6, -1.1, 0], "yaw": 215, "if": "!clue:bird"},
			{"who": "clara", "talk": "clara", "at": [10.5, 1.05, 0], "yaw": -20, "if": "!clue:bird"},
			{"who": "professor", "talk": "", "at": [4.3, 1.1, 0], "yaw": 50, "if": "clue:bird"},
			{"who": "blythe", "talk": "", "at": [8.6, -1.1, 0], "yaw": 150, "if": "clue:bird"},
			{"who": "clara", "talk": "", "at": [10.5, 1.05, 0], "yaw": 20, "if": "clue:bird"},
			{"who": "pike", "talk": "", "at": [4.3, -1.1, 0], "yaw": 130, "if": "clue:bird"},
		],
		"show": {"N_birdonpiano": "clue:bird"},
		"spots": [
			{"n": "P_clock", "label": "Look at the clock", "do": "clue:clock", "if": "!clue:clock"},
			{"n": "P_clock", "label": "Work out the times", "do": "puzzle:timeline", "if": "clue:clock & !timeline", "need": "clue:log & clue:strip", "no": "Stopped at 11.40. I need to know what the driver's log and the van's bell recorder say as well."},
			{"n": "P_piano", "label": "Play the piano", "do": "puzzle:piano", "if": "!clue:bird", "need": "clue:score & clue:catalogue & timeline", "no": "Two of the keys only go 'thunk'. Odd. I'll come back when I have the right tune, and the rest of the story."},
			{"n": "P_menu", "label": "Read the menu", "do": "view:menu:Pea soup, pie, and jam roly-poly. Lady Blythe has asked for swan. There is no swan."},
			{"n": "P_poster", "label": "Read the poster", "do": "view:poster_bird:The Clockwork Nightingale, on show at Frostwick Town Hall from 24 December."},
			{"n": "P_keyhook", "label": "Look at the key hook", "do": "say:The luggage van key, on a hook that anyone could reach. Not Mr Pike's best idea."},
			{"n": "P_sleeper_door", "label": "Go to the sleeping car", "do": "go:sleeper:dining"},
			{"n": "P_side_door", "label": "Step out into the snow", "do": "go:trackside", "need": "met:professor", "no": "Before I go out in that, I should ask the Professor about this bird."},
			{"n": "P_van_door", "label": "Go to the luggage van", "do": "go:van", "need": "power", "no": "Pitch dark, and full of fallen luggage. I need to get the lights on first."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"van": {
		"name": "The Luggage Van", "spawn": {"": [0.8, 0, 0, -90]}, "surface": "wood", "music": "train", "amb": "wind", "amb_db": -18.0,
		"ambient": [Color(0.55, 0.52, 0.55), 0.3], "fog": 0.016, "exposure": 1.15, "specular": 0.3, "probe": [[6, 0, 1.25], [12, 3.2, 2.6]],
		"lights": [
			["dir", [4, -14, 9], MOON, 0.8, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [2.6, 0, 2.2], WARM, 1.9, 4.5, {"shadow": true, "fog": 0.8}],
			["omni", [6.2, 0, 2.2], WARM, 1.9, 4.5, {"shadow": true, "fog": 0.8, "pulse": 9.0}],
			["omni", [10.0, 0, 2.2], WARM, 2.1, 4.5, {"shadow": true, "fog": 0.8}],
			["omni", [3.3, 1.1, 1.25], WARM, 0.8, 2.6, {}],
		],
		"spots": [
			{"n": "P_fallen", "label": "Clear the fallen luggage", "do": "puzzle:luggage", "if": "!luggage", "solid": true},
			{"n": "P_case", "label": "Examine the bird's case", "do": "clue:case", "if": "luggage"},
			{"n": "P_ticket", "label": "Pick up the scrap of card", "do": "clue:ticket", "if": "luggage & !clue:ticket", "grow": [0.12, 0.12, 0.1]},
			{"n": "P_recorder", "label": "Read the paper strip", "do": "clue:strip"},
			{"n": "P_routemap", "label": "Read the route map", "do": "view:routemap:The Northern Comet's stops, in order, from New Albery to Frostwick."},
			{"n": "P_parrot", "label": "Look at the birdcage", "do": "say:A stuffed parrot, addressed to a Mrs Plum. Wrong bird."},
			{"n": "P_dining_door", "label": "Go to the dining car", "do": "go:dining:van"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
		"show": {"P_fallen": "!luggage", "N_tidy": "luggage", "P_ticket": "luggage & !clue:ticket"},
	},
	"trackside": {
		"name": "Beside the Line", "spawn": {"": [-1.1, -2.7, 0, 200], "cab": [17.4, -2.9, 0, 160]}, "surface": "snow", "music": "roof", "amb": "wind", "amb_db": -9.0,
		"ambient": [Color(0.36, 0.45, 0.75), 0.6], "fog": 0.014, "exposure": 1.15, "outdoor": true, "snow": true,
		"lights": [
			["dir", [-8, -22, 16], Color(0.6, 0.72, 1.0), 0.75, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [-1.1, -2.1, 2.75], WARM, 3.0, 6.0, {"shadow": true, "fog": 1.2}],
			["omni", [17.6, -1.9, 2.0], FIRE, 3.0, 5.5, {"shadow": true, "fog": 1.4}],
			["omni", [6.0, -5.3, 1.7], WARM, 1.8, 4.5, {"shadow": true, "fog": 1.0}],
			["omni", [44.0, -13.0, 5.0], Color(1.0, 0.85, 0.5), 14.0, 12.0, {"pulse": 0.45, "fog": 3.0}],
			["omni", [-6.0, -2.2, 1.9], WARM, 1.6, 4.5, {"pw": true}],
			["omni", [-10.5, -2.2, 1.9], WARM, 1.6, 4.5, {"pw": true}],
			["spot", [27.2, 0, 3.0], Color(1.0, 0.9, 0.7), 20.0, 18.0, {"to": [36, 0, 1.0], "angle": 22.0, "fog": 2.2, "pw": true}],
		],
		"spots": [
			{"n": "P_lantern", "label": "Answer the signal lamp", "do": "puzzle:signal", "if": "!signal", "need": "clue:case", "no": "A light is winking up the line. That'll be the Professor's code word. First, I want to see where the bird was."},
			{"n": "P_tracks", "label": "Examine the tracks", "do": "clue:snow", "grow": [0.4, 0.4, 0.3]},
			{"n": "P_plate", "label": "Read the nameplate", "do": "say:NORTHERN COMET. Fastest train in the north, when it isn't parked in a snowdrift."},
			{"n": "P_ladder", "label": "Climb into the cab", "do": "go:cab"},
			{"n": "P_side_door", "label": "Climb back aboard", "do": "go:dining:trackside"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"cab": {
		"name": "The Engine Cab", "spawn": {"": [0.4, -0.7, 0, 10]}, "surface": "wood", "music": "train", "amb": "wind", "amb_db": -16.0,
		"ambient": [Color(0.4, 0.42, 0.6), 0.34], "fog": 0.02, "exposure": 1.15, "outdoor": true, "snow": true, "probe": [[0, 0, 1.3], [3.6, 4.2, 2.7]],
		"lights": [
			["dir", [14, -8, 12], MOON, 0.7, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [0, 1.35, 0.75], FIRE, 4.5, 5.0, {"shadow": true, "fog": 1.4}],
			["omni", [-0.9, 0.9, 2.1], WARM, 1.3, 3.5, {"shadow": true}],
			["omni", [0.5, 1.0, 2.0], WARM, 0.9, 2.5, {}],
		],
		"spots": [
			{"n": "P_valves", "label": "Turn the steam wheels", "do": "puzzle:valves", "if": "!power"},
			{"n": "P_log", "label": "Read the driver's log", "do": "clue:log"},
			{"n": "P_note", "label": "Read the note", "do": "say:'Gone to the signal box for help. Back by dawn. Please don't let the fire go out. Ada Brindle, driver.'"},
			{"n": "P_firebox", "label": "Look at the fire", "do": "say:Glowing nicely. I'd toast a crumpet, if I had a crumpet."},
			{"n": "P_ladder", "label": "Climb down", "do": "go:trackside:cab"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
}
