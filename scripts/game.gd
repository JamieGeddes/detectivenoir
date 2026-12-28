extends Node
## Autoload: everything the player has learned, plus settings and saving.

signal changed
signal clue_added(id: String)

const MAX_CASES := 6
const CONFIG := "user://settings.json"
var flags := {}
var clues: Array = []
var cats: Array = []
var hints_used := 0
var mistakes := 0
var hint_level := 0
var level := "office"
var settings := {"sensitivity": 1.0, "volume": 0.8, "music": 0.7, "bob": true, "noir": false, "quality": 1, "fullscreen": false, "big_text": false}
var persist := true
var folder := "user://"
var slot := 1 ## Which saved case is being played.


func _ready() -> void:
	_keys()
	var d = _read(CONFIG)
	if d:
		for k in settings:
			if d.has(k):
				settings[k] = d[k]
	if in_browser():
		settings.fullscreen = false # Browsers only allow it after a click.


func in_browser() -> bool:
	return OS.has_feature("web")


func _keys() -> void:
	var map := {
		"fwd": [KEY_W, KEY_UP], "back": [KEY_S, KEY_DOWN], "left": [KEY_A, KEY_LEFT], "right": [KEY_D, KEY_RIGHT],
		"run": [KEY_SHIFT], "use": [KEY_E], "torch": [KEY_F], "book": [KEY_TAB, KEY_N], "eye": [KEY_Q], "hint": [KEY_H], "pause": [KEY_ESCAPE],
	}
	var pads := {"use": JOY_BUTTON_A, "torch": JOY_BUTTON_Y, "book": JOY_BUTTON_BACK, "eye": JOY_BUTTON_X, "hint": JOY_BUTTON_DPAD_UP, "pause": JOY_BUTTON_START, "run": JOY_BUTTON_LEFT_STICK}
	var axes := {"left": [JOY_AXIS_LEFT_X, -1.0], "right": [JOY_AXIS_LEFT_X, 1.0], "fwd": [JOY_AXIS_LEFT_Y, -1.0], "back": [JOY_AXIS_LEFT_Y, 1.0]}
	for a in map:
		InputMap.add_action(a, 0.2)
		for k in map[a]:
			var e := InputEventKey.new()
			e.physical_keycode = k
			InputMap.action_add_event(a, e)
		if pads.has(a):
			var b := InputEventJoypadButton.new()
			b.button_index = pads[a]
			InputMap.action_add_event(a, b)
		if axes.has(a):
			var m := InputEventJoypadMotion.new()
			m.axis = axes[a][0]
			m.axis_value = axes[a][1]
			InputMap.action_add_event(a, m)
	var rmb := InputEventMouseButton.new()
	rmb.button_index = MOUSE_BUTTON_RIGHT
	InputMap.action_add_event("eye", rmb)
	# Godot's own menu actions have no gamepad buttons for these two.
	for m in [["ui_accept", JOY_BUTTON_A], ["ui_cancel", JOY_BUTTON_B]]:
		var b := InputEventJoypadButton.new()
		b.button_index = m[1]
		InputMap.action_add_event(m[0], b)


func flag(f: String) -> bool:
	return flags.get(f, false)


func set_flag(f: String) -> void:
	if not flag(f):
		var before := step_index()
		flags[f] = true
		_progress(before)


## Condition language: "" always, "clue:x" known clue, "!x" not x, "x & y" both, anything else a flag.
func check(c: String) -> bool:
	if c == "":
		return true
	if " & " in c:
		return Array(c.split(" & ")).all(check)
	if c.begins_with("!"):
		return not check(c.substr(1))
	if c.begins_with("clue:"):
		return c.substr(5) in clues
	return flag(c)


func add_clue(id: String) -> void:
	if id in clues:
		return
	var before := step_index()
	clues.append(id)
	clue_added.emit(id)
	_progress(before)


func step_index() -> int:
	for i in Story.STEPS.size():
		if not check(Story.STEPS[i].done):
			return i
	return Story.STEPS.size()


func goal() -> String:
	var i := step_index()
	return Story.STEPS[i].goal if i < Story.STEPS.size() else ""


func next_hint() -> String:
	var i := step_index()
	if i >= Story.STEPS.size():
		return "The case is closed. Nice work, Detective."
	var h: Array = Story.STEPS[i].hints
	var s: String = h[mini(hint_level, h.size() - 1)]
	if hint_level < h.size():
		hint_level += 1
		hints_used += 1
	return s


func _progress(before: int) -> void:
	if step_index() != before:
		hint_level = 0
	changed.emit()
	save_game()


func rank() -> String:
	var score := hints_used + mistakes * 2
	if score == 0:
		return "Legendary Detective"
	if score <= 5:
		return "Super Sleuth"
	if score <= 12:
		return "Sharp-Eyed Investigator"
	return "Determined Detective"


func reset() -> void:
	flags = {}
	clues = []
	cats = []
	hints_used = 0
	mistakes = 0
	hint_level = 0
	level = Story.INFO.levels[0]


## Case 1 keeps the name used when there was only one save.
func _path(n: int) -> String:
	return folder + ("case.json" if n == 1 else "case_%d.json" % n)


## Every saved case that can be played, by slot number.
func cases() -> Dictionary:
	var all := {}
	for n in range(1, MAX_CASES + 1):
		var d = _read(_path(n))
		if d is Dictionary and Story.BOOKS.has(d.get("case", "star")) and d.get("level", "office") in Story.BOOKS[d.get("case", "star")].INFO.levels:
			if not d.has("saved"):
				d.saved = FileAccess.get_modified_time(_path(n))
			all[n] = d
	return all


## The slot played most recently, or 0 if there are none.
func latest_case(all: Dictionary) -> int:
	var best := 0
	for n in all:
		if best == 0 or all[n].saved > all[best].saved:
			best = n
	return best


## The first unused slot, or 0 if they are all taken.
func free_slot() -> int:
	var all := cases()
	for n in range(1, MAX_CASES + 1):
		if not all.has(n):
			return n
	return 0


func delete_case(n: int) -> void:
	DirAccess.remove_absolute(_path(n))


func save_game() -> void:
	if persist:
		var d := snapshot()
		d.saved = Time.get_unix_time_from_system()
		_write(_path(slot), d)


func snapshot() -> Dictionary:
	return {"case": Story.INFO.id, "flags": flags, "clues": clues, "cats": cats, "hints": hints_used, "mistakes": mistakes, "level": level}


func load_game(n: int) -> bool:
	var d = _read(_path(n))
	if d is Dictionary and restore(d):
		slot = n
		return true
	return false


func restore(d: Dictionary) -> bool:
	Story.use(d.get("case", "star")) # Older saves were all of the first case.
	reset()
	flags = d.get("flags", {})
	clues = d.get("clues", []).filter(func(c): return Story.CLUES.has(c))
	cats = d.get("cats", [])
	hints_used = int(d.get("hints", 0))
	mistakes = int(d.get("mistakes", 0))
	level = d.get("level", level)
	if Story.INFO.id == "star":
		_repair()
	else:
		_repair_train()
	return level in Story.INFO.levels


## Fill in anything the player has gone past and can no longer reach.
func _repair() -> void:
	# The game was closed while the papers from the safe were being read.
	if flag("safe"):
		for id in ["policy", "notice"]:
			if id not in clues:
				clues.append(id)
	# Older saves could leave the office or find the gem without these.
	if flag("at:street") and "telegram" not in clues:
		clues.push_front("telegram")
	if "gem" in clues:
		flags["met:finch"] = true


## The game was closed after a puzzle was solved, before the clue it leads to was read.
func _repair_train() -> void:
	for p in [["punches", "punchlist"], ["song", "bird"]]:
		if flag(p[0]) and p[1] not in clues:
			clues.append(p[1])


func save_settings() -> void:
	if persist:
		_write(CONFIG, settings)


func _write(path: String, d: Dictionary) -> void:
	var f := FileAccess.open(path, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(d))


func _read(path: String):
	if not FileAccess.file_exists(path):
		return null
	return JSON.parse_string(FileAccess.get_file_as_string(path))
