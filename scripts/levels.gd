class_name Levels
## Every location: lighting, mood, exits and things to investigate.
## Positions use Blender axes (x right, y into the scene, z up) so they match tools/blender.

const WARM := Color(1.0, 0.75, 0.48)
const COOL := Color(0.55, 0.7, 1.0)
const RED := Color(1.0, 0.12, 0.07)

static func v(a: Array) -> Vector3:
	return Vector3(a[0], a[2], -a[1])

## Every location in every case, by name.
static var DATA: Dictionary = STAR.merged(TrainLevels.DATA).merged(IslandLevels.DATA)

## Lights: kind, pos, colour, energy, range, then options:
##   to (aim), angle, shadow, pw (needs theatre power), pulse, fog (volumetric strength), fog_web (the same in a browser),
##   web (share of the energy to use in a browser), id
const STAR := {
	"office": {
		"name": "Quill's Office", "spawn": {"": [-1.0, -1.6, 0, -20]}, "surface": "wood", "music": "theme", "amb": "rain_in", "amb_db": -14.0,
		"ambient": [Color(0.42, 0.46, 0.6), 0.42], "fog": 0.012, "exposure": 1.1, "probe": [[0, 0, 1.5], [6.2, 5.4, 3.2]],
		"window": [-1.2, 1.2, 0.85, 2.55, 2.6, 2.4], # left, right, bottom, top, y, share the blind lets through
		"lights": [
			["spot", [0.7, 8.6, 5.2], Color(0.72, 0.82, 1.0), 75.0, 20.0, {"to": [-0.4, -0.6, 0.7], "angle": 15.0, "shadow": true, "fog": 0.9, "web": 0.75}],
			["omni", [2.6, 5.0, 2.2], RED, 7.0, 9.0, {"shadow": true, "pulse": 2.4, "fog": 1.2, "fog_web": 0.5}],
			["omni", [0.55, 0.66, 1.02], WARM, 1.5, 4.0, {"shadow": true, "fog": 0.5}],
			["omni", [0.55, 0.5, 1.35], Color(0.4, 0.9, 0.55), 0.12, 2.0, {}],
			["omni", [-1.8, -1.0, 2.5], WARM, 0.55, 5.0, {}],
			["omni", [2.2, -1.6, 2.2], WARM, 0.45, 4.0, {}],
		],
		"spots": [
			{"n": "P_telegram", "label": "Read the telegram", "do": "clue:telegram"},
			{"n": "P_newspaper", "label": "Read the newspaper", "do": "clue:newspaper"},
			{"n": "P_drawer", "label": "Desk drawer", "do": "puzzle:drawer", "if": "!torch"},
			{"n": "P_wall_clock", "label": "Look at the clock", "do": "say:Stopped at 3:45, and it has been for years. At least it's right twice a day."},
			{"n": "P_phone", "label": "Pick up the telephone", "do": "say:Dead line. The storm must have got the wires. No wonder Finch sent a telegram."},
			{"n": "P_exit_door", "label": "Leave for the theatre", "do": "go:street", "need": "clue:telegram & torch", "no": "I should read that telegram and find my torch first."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"street": {
		"name": "Mercury Street", "spawn": {"": [-9.6, 1.0, 0, -62], "theatre": [0, 6.0, 0.1, 180]}, "surface": "stone", "music": "street", "amb": "rain_out", "amb_db": -8.0,
		"ambient": [Color(0.3, 0.38, 0.62), 0.62], "fog": 0.022, "exposure": 1.2, "rain": true, "outdoor": true, "walls": [[-20, 0], [21, 0]],
		"lights": [
			["dir", [6, -10, 14], Color(0.5, 0.62, 1.0), 0.16, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [-11, 4.6, 4.1], WARM, 8.0, 11.0, {"shadow": true, "fog": 1.4}],
			["omni", [9, 4.6, 4.1], WARM, 8.0, 11.0, {"shadow": true, "fog": 1.4}],
			["omni", [-3.5, -4.6, 4.1], WARM, 7.5, 11.0, {"shadow": true, "fog": 1.4}],
			["omni", [13, -4.6, 4.1], WARM, 4.5, 9.0, {"fog": 1.4}],
			["omni", [-19, -4.6, 4.1], WARM, 4.5, 9.0, {"fog": 1.4}],
			["omni", [19.5, 4.6, 4.1], WARM, 4.5, 9.0, {"fog": 1.4}],
			["omni", [-12.0, -6.2, 2.2], Color(1.0, 0.72, 0.4), 2.6, 5.5, {}],
			["omni", [-12.0, 5.9, 2.0], Color(1.0, 0.72, 0.4), 2.2, 5.0, {}],
			["omni", [7.5, -6.0, 2.2], Color(1.0, 0.72, 0.4), 2.4, 5.5, {}],
			["omni", [14, 5.9, 2.2], Color(1.0, 0.72, 0.4), 2.0, 5.0, {}],
			["omni", [-22, 5.9, 2.2], Color(1.0, 0.72, 0.4), 2.0, 5.0, {}],
			["spot", [7.6, 11.0, 2.9], WARM, 12.0, 8.0, {"to": [8.0, 11.9, 0.2], "angle": 58.0, "shadow": true, "fog": 1.5}],
			["omni", [9.4, 15.5, 2.6], COOL, 0.8, 6.0, {}],
			["omni", [0, 4.8, 3.2], Color(1.0, 0.78, 0.48), 9.0, 9.0, {"pw": true, "shadow": true, "fog": 1.2}],
			["omni", [0, 7.8, 2.9], Color(1.0, 0.75, 0.45), 4.0, 6.0, {"pw": true}],
			["omni", [-5.4, 4.4, 9.0], Color(1.0, 0.4, 0.12), 8.0, 13.0, {"pw": true, "fog": 1.6}],
			["omni", [0, 5.2, 8.8], Color(0.2, 0.45, 1.0), 6.0, 9.0, {"pw": true, "fog": 1.2}],
			["spot", [0, 2.5, 6.5], Color(1.0, 0.8, 0.55), 14.0, 14.0, {"to": [0, 7, 11.5], "angle": 40.0, "pw": true}],
		],
		"actors": [{"who": "dot", "talk": "dot_street", "at": [8.45, 12.5, 0.1], "yaw": 40, "if": "!at:theatre"}],
		"spots": [
			{"n": "P_fusebox", "label": "Mend the fuse box", "do": "puzzle:wires", "if": "!power"},
			{"n": "P_timer", "label": "Take the odd little clock", "do": "clue:timer", "if": "!clue:timer"},
			{"n": "P_watch", "label": "Look in the pawnshop window", "do": "clue:watch", "grow": [0.5, 1.3, 0.5]},
			{"n": "P_newsstand", "label": "Read the newspaper", "do": "clue:newspaper"},
			{"n": "P_poster0", "label": "Read the poster", "do": "view:poster_show:'Moonlight Revue. Curtain up at 8 o'clock, 24 Mercury Street.'"},
			{"n": "P_poster1", "label": "Read the poster", "do": "view:poster_zoltan:'The Great Zoltan, Master of the Vanishing Cabinet.' There's a rhyme at the bottom."},
			{"n": "P_number", "label": "Look at the house number", "do": "say:Number 24, Mercury Street. Home of the Meridian Theatre."},
			{"n": "P_front_door", "label": "Enter the theatre", "do": "go:theatre", "need": "power", "no": "Pitch dark in there. I need to get the power back on. The fuse box should be down the alley."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"theatre": {
		"name": "The Meridian Theatre", "spawn": {"": [0, -10.6, 0, 0], "backstage": [7.9, 7.7, 1.02, 100]}, "surface": "carpet", "raised": [0.9, "wood"], "music": "theatre", "amb": "", "amb_db": -20.0,
		"ambient": [Color(0.75, 0.6, 0.55), 0.5], "fog": 0.018, "exposure": 1.1, "probe": [[0, 0, 4.5], [18, 25, 9.5]],
		"lights": [
			["omni", [0, -3.5, 6.6], Color(1.0, 0.8, 0.56), 17.0, 17.0, {"shadow": true, "fog": 0.7, "web": 0.38}],
			["omni", [0, -3.5, 9.3], Color(0.5, 0.6, 1.0), 7.0, 7.0, {}],
			["spot", [0, -7.1, 4.9], Color(1.0, 0.93, 0.8), 45.0, 24.0, {"to": [0, 6.4, 1.2], "angle": 11.0, "shadow": true, "fog": 2.4, "id": "white"}],
			["spot", [-2.4, -7.1, 4.9], Color(1.0, 0.05, 0.05), 0.0, 24.0, {"to": [1.0, 6.6, 1.2], "angle": 20.0, "fog": 1.6, "id": "r"}],
			["spot", [0, -7.1, 4.9], Color(0.05, 1.0, 0.1), 0.0, 24.0, {"to": [0.5, 6.6, 1.2], "angle": 20.0, "fog": 1.6, "id": "g"}],
			["spot", [2.4, -7.1, 4.9], Color(0.08, 0.12, 1.0), 0.0, 24.0, {"to": [0, 6.6, 1.2], "angle": 20.0, "fog": 1.6, "id": "b"}],
			["omni", [0, 10.0, 5.5], Color(0.45, 0.55, 1.0), 5.0, 9.0, {"fog": 0.6}],
			["omni", [-3, 3.2, 1.7], Color(1.0, 0.7, 0.4), 1.4, 5.0, {}],
			["omni", [3, 3.2, 1.7], Color(1.0, 0.7, 0.4), 1.4, 5.0, {}],
			["omni", [-8.5, -4.2, 2.8], WARM, 4.0, 5.0, {}], ["omni", [8.5, -4.2, 2.8], WARM, 4.0, 5.0, {}],
			["omni", [-8.5, -9.7, 2.3], WARM, 3.0, 4.5, {}], ["omni", [8.5, -9.7, 2.3], WARM, 3.0, 4.5, {}],
			["omni", [-8.2, -1.0, 4.3], WARM, 1.0, 3.0, {}], ["omni", [8.2, -1.0, 4.3], WARM, 1.0, 3.0, {}],
			["omni", [-8.2, 1.9, 4.3], WARM, 1.0, 3.0, {}], ["omni", [8.2, 1.9, 4.3], WARM, 1.0, 3.0, {}],
			["spot", [4.0, -6.6, 3.2], WARM, 7.0, 5.0, {"to": [4.0, -7.5, 0.6], "angle": 45.0, "shadow": true}],
			["omni", [0, -10.8, 2.6], WARM, 1.6, 4.5, {}],
			["omni", [7.8, 7.6, 3.6], Color(0.55, 1.0, 0.7), 0.9, 4.0, {}],
			["spot", [0.8, -0.6, 3.6], Color(1.0, 0.86, 0.68), 7.0, 6.0, {"to": [2.6, 1.95, 1.2], "angle": 26.0, "shadow": true, "fog": 0.2, "web": 0.08}],
		],
		"actors": [
			{"who": "finch", "talk": "finch", "at": [2.6, 1.95, 0], "yaw": 30, "if": "!clue:gem"},
			{"who": "dot", "talk": "dot_theatre", "at": [3.0, -7.0, 0], "yaw": -60, "if": "!clue:gem"},
			{"who": "finch", "talk": "", "at": [-2.4, 4.6, 1], "yaw": 14, "if": "clue:gem"},
			{"who": "vivienne", "talk": "", "at": [-1.1, 5.0, 1], "yaw": 6, "if": "clue:gem"},
			{"who": "zoltan", "talk": "", "at": [1.2, 5.1, 1], "yaw": -6, "if": "clue:gem"},
			{"who": "dot", "talk": "", "at": [2.4, 4.6, 1], "yaw": -14, "if": "clue:gem"},
		],
		"spots": [
			{"n": "P_case", "label": "Examine the empty case", "do": "clue:case", "if": "!clue:gem", "need": "met:finch", "no": "I should speak to Mr Finch before I touch anything. He's by the stage."},
			{"n": "P_lightdesk", "label": "Use the lighting desk", "do": "puzzle:lights", "if": "!prints", "need": "clue:case", "no": "Dot's lighting desk. I'll come back when I know what I'm looking for."},
			{"n": "P_lightplot", "label": "Read the lighting plot", "do": "view:lightplot:Dot's colour notes. 'Red + Blue = Moondust!'"},
			{"n": "P_print", "label": "Examine the glowing footprints", "do": "clue:footprints", "if": "prints"},
			{"n": "P_backstage_door", "label": "Go backstage", "do": "go:backstage", "need": "prints", "no": "I'd better finish looking around the stage first."},
			{"n": "P_lobby_door", "label": "Go out to the street", "do": "go:street:theatre"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"backstage": {
		"name": "Backstage", "spawn": {"": [0.8, 1.2, 0, -90], "roof": [15.2, 1.2, 0, 90]}, "surface": "wood", "music": "theatre", "amb": "", "amb_db": -20.0,
		"ambient": [Color(0.7, 0.58, 0.48), 0.2], "fog": 0.014, "exposure": 1.12, "probe": [[8, 0.6, 1.5], [17, 14, 3.1]],
		"lights": [
			["omni", [2, 1.2, 2.72], WARM, 2.4, 6.0, {"shadow": true}], ["omni", [6, 1.2, 2.72], WARM, 2.4, 6.0, {"shadow": true}],
			["omni", [10, 1.2, 2.72], WARM, 2.4, 6.0, {"shadow": true}], ["omni", [14, 1.2, 2.72], WARM, 2.0, 6.0, {"shadow": true, "pulse": 9.0}],
			["omni", [4.6, 5.75, 1.75], Color(1.0, 0.78, 0.55), 3.4, 5.5, {"shadow": true}],
			["omni", [2.6, 3.4, 2.4], Color(1.0, 0.6, 0.55), 0.9, 4.0, {}],
			["omni", [4.9, 4.0, 1.75], Color(1.0, 0.86, 0.74), 1.0, 2.6, {}],
			["omni", [12.95, 5.1, 1.03], WARM, 1.6, 4.5, {"shadow": true}],
			["omni", [10.3, 5.8, 2.6], WARM, 1.4, 4.5, {}],
			["spot", [14.3, 5.6, 2.3], COOL, 6.0, 7.0, {"to": [12.0, 4.6, 0.0], "angle": 32.0, "fog": 1.4}],
			["omni", [14.0, 5.4, 2.2], WARM, 0.7, 3.0, {}],
			["spot", [6.4, -2.4, 2.9], Color(1.0, 0.85, 0.62), 9.0, 7.0, {"to": [6.3, -5.0, 1.0], "angle": 34.0, "shadow": true, "fog": 2.0}],
			["omni", [9.4, -3.2, 2.5], Color(0.6, 0.7, 1.0), 1.8, 6.0, {"shadow": true}],
			["omni", [4.8, -1.8, 2.5], WARM, 1.0, 4.5, {}],
		],
		"actors": [
			{"who": "vivienne", "talk": "vivienne", "at": [5.75, 5.1, 0], "yaw": -35, "if": "!clue:gem"},
			{"who": "zoltan", "talk": "zoltan", "at": [7.6, -4.3, 0], "yaw": 168, "if": "!clue:gem"},
		],
		"spots": [
			{"n": "P_poster_zoltan", "label": "Read Zoltan's poster", "do": "view:poster_zoltan:'Love comes first, and luck comes second, riches third, or so I reckoned. Last of all, pick up your spade...'"},
			{"n": "P_poster_show", "label": "Read the poster", "do": "view:poster_show:'Curtain up at 8 o'clock, 24 Mercury Street.'"},
			{"n": "P_star_door", "label": "Look at the star's door", "do": "say:Dressing room number 3. The star's door, sure enough."},
			{"n": "P_cabinet_door", "label": "Open the vanishing cabinet", "do": "puzzle:suits", "if": "!cabinet"},
			{"n": "P_callsheet", "label": "Read the paper inside", "do": "clue:callsheet", "if": "cabinet"},
			{"n": "P_vivkey", "label": "Look at the ribboned key", "do": "clue:viv_key"},
			{"n": "P_clocks", "label": "Look at the clock collection", "do": "clue:clocks"},
			{"n": "P_safenote", "label": "Read the note", "do": "view:safenote:Three questions, three numbers. The answers are all around the theatre."},
			{"n": "P_safe", "label": "Open the safe", "do": "puzzle:safe", "if": "!safe"},
			{"n": "P_theatre_door", "label": "Return to the stage", "do": "go:theatre:backstage"},
			{"n": "P_roof_door", "label": "Climb to the roof", "do": "go:rooftop", "need": "safe", "no": "Locked. A brass keyhole, and the sign says ROOF."},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
	"rooftop": {
		"name": "The Rooftop", "spawn": {"": [4.6, -4.4, 0, 42]}, "surface": "stone", "music": "roof", "amb": "rain_in", "amb_db": -20.0,
		"ambient": [Color(0.32, 0.4, 0.68), 0.5], "fog": 0.012, "exposure": 1.25, "outdoor": true,
		"lights": [
			["dir", [-18, 30, 22], Color(0.62, 0.74, 1.0), 0.55, 0.0, {"to": [0, 0, 0], "shadow": true}],
			["omni", [5.2, -5.2, 2.35], WARM, 3.0, 6.5, {"shadow": true, "fog": 1.4}],
			["omni", [-1.8, -1.2, 1.3], Color(1.0, 0.7, 0.4), 2.2, 5.5, {"fog": 1.0}],
			["omni", [0, 3.6, 2.0], Color(0.6, 0.72, 1.0), 0.9, 5.0, {}],
			["omni", [0, 4.6, 4.2], Color(1.0, 0.72, 0.38), 0.0, 14.0, {"id": "star", "shadow": true, "fog": 1.0, "fog_web": 0.45}],
			["spot", [0, 5.6, 4.1], Color(0.15, 0.4, 1.0), 0.0, 40.0, {"to": [0, -12, 9], "angle": 16.0, "id": "beam", "fog": 6.0}],
		],
		"spots": [
			{"n": "P_signpanel", "label": "Work the sign's switches", "do": "puzzle:sign", "if": "!sign"},
			{"n": "P_gemlamp", "label": "Look at the blue lamp", "do": "clue:gem", "if": "sign"},
			{"n": "P_down_door", "label": "Go back downstairs", "do": "go:backstage:roof"},
			{"n": "P_cat", "label": "Stroke the cat", "do": "cat"},
		],
	},
}
