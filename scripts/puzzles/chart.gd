extends Puzzle
## Follow the smugglers' rhyme across their chart. The chart is drawn with south at the top.

const COLS := 9
const ROWS := 6
const WELL := Vector2i(2, 1)
## Each line of the rhyme: words, steps north, steps east.
const RHYME := [["Start at the well and don't be slow,\nthree steps north is the way to go.", 3, 0], ["Five steps west, and mind the wall,", 0, -5], ["two steps south, and that's not all.", -2, 0], ["One step east, then dig, my friend.\nA smuggler's tunnel has no end!", 0, 1]]
var _map := Control.new()
var _over := Vector2i(-1, -1)
var _wrong: Array[Vector2i] = []
var _at := WELL ## Moved with the arrow keys or a gamepad.


func setup() -> void:
	title = "The Smugglers' Chart"
	tip = "Follow the rhyme from the well, one square to a step. Which square hides the tunnel?"
	var row := Kit.hbox(26)
	_map.custom_minimum_size = Vector2(COLS, ROWS) * 78
	_map.focus_mode = Control.FOCUS_ALL
	_map.draw.connect(_draw_map)
	_map.gui_input.connect(_on_map)
	_map.focus_entered.connect(_map.queue_redraw)
	_map.focus_exited.connect(_map.queue_redraw)
	row.add_child(_map)
	var text := "\n".join(RHYME.map(func(r): return r[0]))
	var n := Kit.wrap(Kit.label(text, 23, Kit.INK, "SpecialElite-Regular"), 330)
	n.add_theme_stylebox_override("normal", Kit.box(Color(0.92, 0.86, 0.7), Color(0.5, 0.36, 0.14), 3, 4, 16))
	n.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	row.add_child(n)
	body.add_child(row)


func _grab() -> void:
	_map.grab_focus()


## Where the rhyme leads. Up the chart is south, so north adds to y and east takes from x.
static func answer() -> Vector2i:
	var p := WELL
	for r in RHYME:
		p += Vector2i(-r[2], r[1])
	return p


func _on_map(e: InputEvent) -> void:
	if e is InputEventMouseMotion:
		_over = Vector2i(e.position / 78.0)
		_map.queue_redraw()
	elif e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		pick(Vector2i(e.position / 78.0))
	elif e.is_action_pressed("ui_accept"):
		pick(_at)
	else:
		for d in [["ui_left", Vector2i.LEFT], ["ui_right", Vector2i.RIGHT], ["ui_up", Vector2i.UP], ["ui_down", Vector2i.DOWN]]:
			var to: Vector2i = _at + d[1]
			if e.is_action_pressed(d[0]) and Rect2i(0, 0, COLS, ROWS).has_point(to):
				_at = to
				_map.accept_event()
				_map.queue_redraw()


func pick(c: Vector2i) -> void:
	if done or not Rect2i(0, 0, COLS, ROWS).has_point(c):
		return
	if c == answer():
		_wrong.clear()
		_at = c
		win("Under the lighthouse, right where that old barrel stands!")
	else:
		_wrong.append(c)
		Sfx.play("clunk", 0.9, -6.0)
		say("Nothing there. Look closely at the compass: which way is north on this chart?")
	_map.queue_redraw()


func _mid(c: Vector2i) -> Vector2:
	return (Vector2(c) + Vector2(0.5, 0.5)) * 78.0


func _draw_map() -> void:
	var s := _map.size
	_map.draw_rect(Rect2(Vector2.ZERO, s), Color(0.55, 0.68, 0.68))
	var land := PackedVector2Array()
	for i in 48:
		var a := TAU * i / 48
		land.append(s / 2 + Vector2(cos(a) * (s.x * 0.47 + 9 * sin(a * 5)), sin(a) * (s.y * 0.46 + 8 * cos(a * 7))))
	_map.draw_colored_polygon(land, Color(0.88, 0.8, 0.6))
	land.append(land[0])
	_map.draw_polyline(land, Color(0.4, 0.3, 0.16), 4, true)
	for x in COLS + 1:
		_map.draw_line(Vector2(x * 78, 0), Vector2(x * 78, s.y), Color(0.4, 0.3, 0.16, 0.4), 2)
	for y in ROWS + 1:
		_map.draw_line(Vector2(0, y * 78), Vector2(s.x, y * 78), Color(0.4, 0.3, 0.16, 0.4), 2)
	var ink := Color(0.25, 0.18, 0.1)
	var w := _mid(WELL)
	_map.draw_circle(w, 24, ink)
	_map.draw_circle(w, 16, Color(0.45, 0.6, 0.65))
	Kit.words(_map, "well", "Well", w + Vector2(0, -52), 78, 17, ink)
	var t := _mid(Vector2i(6, 2)) # The lighthouse stands across four squares.
	_map.draw_arc(t + Vector2(39, 0), 72, 0, TAU, 40, ink, 5, true)
	Kit.words(_map, "light", "Lighthouse", t + Vector2(39, 0), 150, 17, ink)
	_map.draw_rect(Rect2(_mid(Vector2i(2, 4)) - Vector2(66, 30), Vector2(130, 60)), ink, false, 4)
	Kit.words(_map, "cottage", "Cottage", _mid(Vector2i(2, 4)), 130, 17, ink)
	var c := _mid(Vector2i(4, 5)) + Vector2(0, -6) # Compass: north points down.
	_map.draw_line(c + Vector2(0, -26), c + Vector2(0, 26), ink, 3)
	_map.draw_line(c + Vector2(-26, 0), c + Vector2(26, 0), ink, 3)
	_map.draw_colored_polygon([c + Vector2(0, 34), c + Vector2(-9, 12), c + Vector2(9, 12)], Color(0.65, 0.12, 0.1))
	Kit.words(_map, "n", "N", c + Vector2(20, 26), 24, 20, Color(0.65, 0.12, 0.1))
	Kit.words(_map, "s", "S", c + Vector2(16, -24), 24, 17, ink)
	Kit.words(_map, "e", "E", c + Vector2(-34, 0), 24, 17, ink)
	Kit.words(_map, "w", "W", c + Vector2(35, 0), 24, 17, ink)
	for x in _wrong:
		for q in [-1, 1]:
			_map.draw_line(_mid(x) + Vector2(-16, -16 * q), _mid(x) + Vector2(16, 16 * q), Color(0.65, 0.12, 0.1), 5, true)
	if done:
		_map.draw_circle(_mid(answer()), 26, Color(0.86, 0.6, 0.15, 0.8))
	else:
		var show := _over if _over.x >= 0 else _at
		_map.draw_rect(Rect2(Vector2(show) * 78, Vector2(78, 78)), Kit.GOLD, false, 5)
		if _map.has_focus() and _over.x < 0:
			_map.draw_rect(Rect2(Vector2(_at) * 78, Vector2(78, 78)), Color(1, 0.85, 0.5, 0.25))
