class_name IslandLevels
## Gull Rock's locations, in the same format as Levels.STAR and TrainLevels.DATA. Extra keys:
##   turning: {object name: [condition, degrees a second]}    sky: [top, horizon] colours    dry: no wet road
## A light can also have "if" (condition for it to be on) and "spin" (degrees a second).

const WARM := Color(1.0, 0.75, 0.48)
const MOON := Color(0.55, 0.68, 1.0)
const FIRE := Color(1.0, 0.45, 0.14)
const BEAM := Color(1.0, 0.93, 0.76)
const SEA_FOG := [Color(0.03, 0.045, 0.08), Color(0.085, 0.11, 0.17)]

const DATA := {
	"cottage": {
		"name": "The Keeper's Cottage", "spawn": {"": [-1.9, -1.7, 0, -50], "shore": [2.05, -1.9, 0, 25], "cave": [2.65, -1.7, 0, 60]}, "surface": "wood", "music": "island", "amb": "sea", "amb_db": -24.0,
		"ambient": [Color(0.55, 0.5, 0.58), 0.4], "fog": 0.012, "exposure": 1.12, "specular": 0.4, "probe": [[0, 0, 1.3], [7.2, 5.4, 2.7]], "sky": SEA_FOG,
		"lights": [
			["dir", [-6, 14, 9], MOON, 0.9, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [2.85, 0.6, 0.55], FIRE, 4.0, 5.5, {"shadow": true, "fog": 0.8}],
			["omni", [-0.9, -0.3, 1.25], WARM, 1.6, 4.0, {"shadow": true, "fog": 0.5}],
			["omni", [3.05, 1.95, 1.35], WARM, 0.7, 2.6, {}],
			["omni", [-3.1, -0.9, 1.4], WARM, 0.7, 2.8, {}],
			["omni", [0.9, 0.5, 2.15], WARM, 2.2, 5.5, {"pw": true, "shadow": true}],
			["omni", [-2.2, 0.7, 2.15], WARM, 1.8, 5.0, {"pw": true}],
		],
		"actors": [
			{"who": "ottoline", "talk": "ottoline", "at": [2.3, 1.65, 0], "yaw": -45, "if": "!clue:bell"},
			{"who": "tull", "talk": "tull", "at": [-0.15, 1.95, 0], "yaw": -20, "if": "!clue:bell"},
			{"who": "ottoline", "talk": "", "at": [2.3, 1.65, 0], "yaw": -35, "if": "clue:bell"},
			{"who": "tull", "talk": "", "at": [-0.15, 1.95, 0], "yaw": 10, "if": "clue:bell"},
			{"who": "hester", "talk": "", "at": [1.05, 1.95, 0], "yaw": -10, "if": "clue:bell"},
			{"who": "captain", "talk": "", "at": [-2.55, 1.35, 0], "yaw": 60, "if": "clue:bell"},
		],
		"show": {"P_coat": "!torch"},
		"spots": [
			{"n": "P_coat", "label": "Search your coat pockets", "do": "take:torch", "if": "!torch"},
			{"n": "P_tullcoat", "label": "Search Dr Tull's coat", "do": "clue:order", "need": "tide", "no": "Dr Tull's coat. I can't go through his pockets without a very good reason."},
			{"n": "P_bootrack", "label": "Look at the boots", "do": "puzzle:boots", "if": "!boots", "need": "clue:bootprint", "no": "Five pairs of sea boots, all still damp. Everybody here has been outside today."},
			{"n": "P_chart", "label": "Study the old chart", "do": "puzzle:chart", "if": "!hatch", "need": "lamp & met:hester", "no": "A smugglers' chart, with a rhyme about a tunnel. I'll come back to it when the light is working."},
			{"n": "P_chart", "label": "Look at the old chart", "do": "view:chart:South at the top. Smugglers never could resist a trick.", "if": "hatch"},
			{"n": "P_birdbook", "label": "Look in Dr Tull's bird book", "do": "clue:birdbook", "need": "clue:stuffing", "no": "Dr Tull's bird book. He's watching me watch it. I'd need a reason to look inside."},
			{"n": "P_binoculars", "label": "Look at the binoculars", "do": "clue:binoculars", "need": "clue:stuffing", "no": "Dr Tull's binoculars. Very shiny."},
			{"n": "P_cake", "label": "Look at the cake", "do": "say:A hundred candles, and nobody has lit them. Nobody has cut it, either. This really is serious."},
			{"n": "P_typewriter", "label": "Read the page in the typewriter", "do": "say:'Chapter Nine. It was a dark and foggy night, and the bell began to toll...' She's a fast writer."},
			{"n": "P_logdoor", "label": "Look in the log store", "do": "say:Logs. A great many logs. There's a draught coming from somewhere behind them.", "if": "!at:cave"},
			{"n": "P_logdoor", "label": "Go down to the cave", "do": "go:cave:cottage", "if": "at:cave"},
			{"n": "P_front_door_c", "label": "Go outside", "do": "go:shore", "need": "torch & met:ottoline", "no": "I need my torch, and I need to know what's going on. Somebody here must have seen something."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"shore": {
		"name": "Gull Rock", "spawn": {"": [-2.95, 3.4, 0, 205], "tower": [13, 4.0, 0, 130]}, "surface": "stone", "music": "roof", "amb": "sea", "amb_db": -7.0,
		"ambient": [Color(0.38, 0.48, 0.72), 0.95], "fog": 0.02, "exposure": 1.2, "outdoor": true, "dry": true, "sky": SEA_FOG,
		"lights": [
			["dir", [-10, -20, 16], Color(0.6, 0.72, 1.0), 1.1, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [13, 4.45, 2.75], WARM, 4.0, 7.5, {"shadow": true, "fog": 1.4}],
			["omni", [-2.05, 3.7, 2.2], WARM, 3.0, 6.5, {"shadow": true, "fog": 1.2}],
			["omni", [3.0, 1.7, 2.35], WARM, 3.4, 7.0, {"shadow": true, "fog": 1.2}],
			["omni", [5.0, -8.6, 2.25], WARM, 3.0, 7.0, {"shadow": true, "fog": 1.2}],
			["omni", [6.7, -4.6, 1.5], WARM, 1.6, 4.0, {"fog": 0.6}],
			["omni", [-6.0, 3.3, 1.5], WARM, 2.2, 5.0, {}],
			["omni", [-12.4, 4.3, 1.1], Color(1.0, 0.9, 0.7), 1.2, 3.5, {"if": "lamp"}],
			["omni", [13, 8.5, 15.8], BEAM, 9.0, 12.0, {"if": "lamp", "fog": 2.0}],
			["spot", [13, 8.5, 15.8], BEAM, 60.0, 60.0, {"to": [13, -30, 11.5], "angle": 6.0, "fog": 7.0, "spin": 20.0, "if": "lamp"}],
			["spot", [13, 8.5, 15.8], BEAM, 60.0, 60.0, {"to": [13, 47, 11.5], "angle": 6.0, "fog": 7.0, "spin": 20.0, "if": "lamp"}],
		],
		"actors": [{"who": "captain", "talk": "captain", "at": [4.65, -4.4, 0], "yaw": 195, "if": "!clue:bell"}],
		"show": {"N_lensglow": "lamp"},
		"spots": [
			{"n": "P_tideboard", "label": "Read the tide table", "do": "clue:tidetable", "if": "!clue:tidetable"},
			{"n": "P_tideboard", "label": "Test the story against the tide", "do": "puzzle:tide", "if": "clue:tidetable & !tide", "need": "asked:tull:0", "no": "High water just after nine tonight. I should ask everybody where they were at the time."},
			{"n": "P_gramophone", "label": "See what's in the rocks", "do": "clue:record", "need": "lamp", "no": "Something is wedged in the rocks, but it's too dark to climb out there. If only the lighthouse were lit."},
			{"n": "P_bill", "label": "Read the letter", "do": "clue:bill"},
			{"n": "P_beachsign", "label": "Read the sign", "do": "say:'To the beach.' The steps go down into the sea, and they don't come up again."},
			{"n": "P_memorial", "label": "Read the stone", "do": "say:'The good ship Marigold, 20 March 1848. Every soul brought safe ashore by the ringing of her bell.'"},
			{"n": "P_boat", "label": "Look at the ferry", "do": "say:The Saucy Haddock. We've met. My stomach remembers it well."},
			{"n": "P_tower_door", "label": "Enter the lighthouse", "do": "go:tower", "need": "met:captain", "no": "The ferryman is waving at me from the jetty. I'd better see what he wants first."},
			{"n": "P_cottage_door", "label": "Go into the cottage", "do": "go:cottage:shore"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"tower": {
		"name": "The Lighthouse", "spawn": {"": [0, -2.2, 0, 0], "lamproom": [1.1, -1.3, 0, 60], "cave": [0.2, 0.4, 0, 160]}, "surface": "stone", "music": "island", "amb": "sea", "amb_db": -22.0,
		"ambient": [Color(0.42, 0.47, 0.62), 0.6], "fog": 0.018, "exposure": 1.15, "specular": 0.5, "probe": [[0, 0, 2.0], [6.8, 6.8, 4.4]],
		"lights": [
			["omni", [0.9, -2.45, 2.15], WARM, 1.3, 4.5, {"shadow": true, "fog": 0.6}],
			["spot", [-3.1, 0.9, 3.6], MOON, 9.0, 8.0, {"to": [0.6, 0.4, 0.0], "angle": 20.0, "shadow": true, "fog": 1.6}],
			["omni", [0, -0.3, 3.3], WARM, 3.4, 6.5, {"pw": true, "shadow": true, "fog": 0.6}],
			["omni", [-2.0, 1.0, 2.3], WARM, 1.6, 4.0, {"pw": true}],
			["omni", [2.0, 1.9, 3.6], WARM, 1.2, 4.0, {"pw": true}],
		],
		"show": {"P_barrel": "!hatch", "N_barrel_moved": "hatch", "P_hatch": "hatch"},
		"spots": [
			{"n": "P_hook", "label": "Look at the empty hook", "do": "clue:hook"},
			{"n": "P_tap", "label": "Examine the fuel tank", "do": "clue:tap"},
			{"n": "P_generator", "label": "Start the generator", "do": "puzzle:jugs", "if": "!power"},
			{"n": "P_plaque", "label": "Read the brass plate", "do": "say:'The golden bell of the Marigold. Kindly do not ring it. It is louder than you think.'"},
			{"n": "P_poster", "label": "Read the poster", "do": "view:poster_marigold:A party for the Marigold, a hundred years on. Cake at nine. Bell at midnight."},
			{"n": "P_barrel", "label": "Look at the old barrel", "do": "say:An old barrel, full of rope, standing on its own on the flagstones. It hasn't been moved in years. Or has it?", "if": "!hatch", "solid": true},
			{"n": "P_hatch", "label": "Climb down into the tunnel", "do": "go:cave", "if": "hatch"},
			{"n": "P_stairs", "label": "Climb to the lamp room", "do": "go:lamproom", "need": "power", "no": "Two hundred steps in the pitch dark? Not before I've got the generator going."},
			{"n": "P_exit_door_t", "label": "Go outside", "do": "go:shore:tower"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"lamproom": {
		"name": "The Lamp Room", "spawn": {"": [0.9, -2.35, 0, 20]}, "surface": "wood", "music": "island", "amb": "wind", "amb_db": -14.0,
		"ambient": [Color(0.42, 0.5, 0.72), 0.5], "fog": 0.016, "exposure": 1.12, "outdoor": true, "dry": true, "sky": SEA_FOG, "specular": 0.3, "probe": [[0, 0, 1.6], [6.6, 6.6, 3.4]],
		"lights": [
			["dir", [-10, -20, 16], Color(0.6, 0.72, 1.0), 0.6, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [0.55, 2.35, 1.35], WARM, 1.1, 3.4, {"shadow": true, "fog": 0.4}],
			["omni", [-1.6, -1.6, 2.6], WARM, 1.5, 4.5, {"pw": true, "fog": 0.4}],
			["omni", [2.0, -1.1, 2.5], WARM, 1.8, 4.5, {"pw": true, "fog": 0.4}],
			["omni", [0, 0, 1.75], BEAM, 3.6, 6.0, {"if": "lamp", "fog": 0.25}],
			["spot", [0, 0, 1.75], BEAM, 40.0, 60.0, {"to": [0, -20, 0.6], "angle": 9.0, "fog": 1.5, "spin": 20.0, "if": "lamp"}],
			["spot", [0, 0, 1.75], BEAM, 40.0, 60.0, {"to": [0, 20, 0.6], "angle": 9.0, "fog": 1.5, "spin": 20.0, "if": "lamp"}],
		],
		"actors": [{"who": "hester", "talk": "hester", "at": [2.2, 0.5, 0], "yaw": -30, "if": "!clue:bell"}],
		"show": {"N_lampglow": "lamp"},
		"turning": {"P_lens": ["lamp", 20.0]},
		"spots": [
			{"n": "P_lens", "label": "Straighten the prisms", "do": "puzzle:prisms", "if": "!lamp", "need": "met:hester", "no": "Taller than I am, and all of it glass. I'd better ask the keeper before I touch it."},
			{"n": "P_radiolog", "label": "Read the radio log", "do": "clue:radiolog"},
			{"n": "P_radio", "label": "Try the radio", "do": "say:'Gull Rock, this is the coastguard. Is that gentleman still singing? Over.'"},
			{"n": "P_boardletter", "label": "Read the official letter", "do": "clue:boardletter"},
			{"n": "P_telescope", "label": "Look through the telescope", "do": "say:Fog. More fog. A seagull, looking lost."},
			{"n": "P_down", "label": "Go back down the stairs", "do": "go:tower:lamproom"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"cave": {
		"name": "The Smugglers' Cave", "spawn": {"": [1.3, 0, 0, -90], "cottage": [3.4, 0.9, 0, -110]}, "surface": "sand", "music": "island", "amb": "cave", "amb_db": -10.0,
		"ambient": [Color(0.32, 0.44, 0.52), 0.5], "fog": 0.03, "exposure": 1.2, "specular": 0.6,
		"lights": [
			["omni", [2.2, -1.75, 1.6], WARM, 2.6, 5.5, {"shadow": true, "fog": 1.0}],
			["omni", [6.4, 1.8, 1.7], WARM, 2.6, 5.5, {"shadow": true, "fog": 1.0}],
			["omni", [9.3, -1.9, 1.6], WARM, 2.2, 5.0, {"shadow": true, "fog": 1.0}],
			["omni", [11.2, 0, -0.7], Color(0.2, 0.75, 0.8), 3.0, 5.0, {"fog": 0.5}],
			["spot", [15.2, 0, 1.6], MOON, 14.0, 12.0, {"to": [9.0, 0, 0.0], "angle": 24.0, "shadow": true, "fog": 2.6}],
		],
		"spots": [
			{"n": "P_bootprint", "label": "Examine the print", "do": "clue:bootprint", "grow": [0.15, 0.15, 0.2]},
			{"n": "P_ropes", "label": "Pull up a rope", "do": "puzzle:ropes", "if": "!clue:bell", "need": "clue:order", "no": "Ropes, running down into the pool. Somebody means to come back for this. Before I touch it, I want to know who."},
			{"n": "P_chest", "label": "Open the old chest", "do": "say:Empty, except for a note. 'Too slow. Best wishes, the smugglers. 1790.'"},
			{"n": "P_up_tower", "label": "Climb up to the lighthouse", "do": "go:tower:cave"},
			{"n": "P_up_cottage", "label": "Climb the other ladder", "do": "go:cottage:cave"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
}
