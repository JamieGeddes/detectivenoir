extends Puzzle
## Five switches round a star. Each flips its own point and both neighbours.

const START := [true, false, true, true, false]
var on := START.duplicate()
var _board := Control.new()
var _b: Array[Button] = []


func setup() -> void:
	side = true
	title = "The Star Sign"
	tip = "Light all five points. Each switch flips its own point and the two beside it."
	_board.custom_minimum_size = Vector2(300, 258)
	_board.draw.connect(_draw_star)
	for i in 5:
		var b := Button.new()
		b.custom_minimum_size = Vector2(62, 62)
		b.size = Vector2(62, 62)
		b.position = point(i) - Vector2(31, 31)
		b.pressed.connect(press.bind(i))
		b.draw.connect(func(): b.draw_circle(b.size / 2, 17, Color(1.0, 0.8, 0.35) if on[i] else Color(0.2, 0.2, 0.25)))
		_b.append(b)
		_board.add_child(b)
	var c := Kit.hbox()
	c.add_child(_board)
	body.add_child(c)
	live.emit.call_deferred(on)


static func point(i: int) -> Vector2:
	return Vector2(150, 138) + Vector2.UP.rotated(TAU * i / 5) * 106


static func flip(s: Array, i: int) -> Array:
	var r := s.duplicate()
	for d in [-1, 0, 1]:
		r[posmod(i + d, 5)] = not r[posmod(i + d, 5)]
	return r


## Shortest set of switches that finishes the sign from state s.
static func solve(s: Array) -> Array:
	var best := []
	var found := false
	for mask in 32:
		var r := s
		var used := []
		for i in 5:
			if mask & (1 << i):
				r = flip(r, i)
				used.append(i)
		if not r.has(false) and (not found or used.size() < best.size()):
			best = used
			found = true
	return best


static func hint(s: Array) -> String:
	const PLACE := ["top", "upper right", "lower right", "lower left", "upper left"]
	var names := solve(s).map(func(i): return PLACE[i])
	return "Press " + ", then ".join(names) + "."


func press(i: int) -> void:
	if done:
		return
	on = flip(on, i)
	for b in _b:
		b.queue_redraw()
	_board.queue_redraw()
	Sfx.play("clunk", 1.1)
	live.emit(on)
	if not on.has(false):
		Sfx.play("power")
		win("The whole star blazes into life. Except... why is the middle lamp blue?")


func _draw_star() -> void:
	for i in 5:
		var c := Color(1.0, 0.75, 0.3) if on[i] else Color(0.3, 0.3, 0.36)
		var m := Vector2(150, 138)
		var side := TAU / 10
		var l := m + Vector2.UP.rotated(TAU * i / 5 - side) * 44
		var r := m + Vector2.UP.rotated(TAU * i / 5 + side) * 44
		_board.draw_colored_polygon([m, l, point(i), r], Color(c, 0.4))
		_board.draw_polyline([l, point(i), r], c, 4, true)
	_board.draw_circle(Vector2(150, 138), 15, Color(0.25, 0.5, 1.0))
