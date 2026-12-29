extends Puzzle
## Turn the prisms until the light touches all eight and leaves through the great lens.

const W := 7
const H := 5
const ROW := 2 ## The light comes in, and has to go out, along this row.
const CELL := 84.0
const AT: Array[Vector2i] = [Vector2i(0, 1), Vector2i(3, 1), Vector2i(3, 2), Vector2i(6, 2), Vector2i(0, 3), Vector2i(4, 3), Vector2i(4, 4), Vector2i(6, 4)]
const SOLVED := [1, 0, 1, 1, 0, 0, 0, 1] ## 1 leans like /, 0 like \.
const START := [1, 1, 0, 1, 1, 0, 1, 0]
var on := START.duplicate()
var _view := Control.new()
var _b: Array[Button] = []


func setup() -> void:
	title = "The Great Lens"
	tip = "Click the prisms to turn them. Guide the light so that it touches all eight, then shines out to sea."
	_view.custom_minimum_size = Vector2(W * CELL + 220, H * CELL)
	_view.draw.connect(_draw_view)
	for i in AT.size():
		var b := Button.new()
		b.position = _corner(AT[i]) + Vector2(5, 5)
		b.size = Vector2(CELL - 10, CELL - 10)
		b.add_theme_stylebox_override("normal", Kit.box(Color(0.5, 0.75, 0.85, 0.1), Color(0.5, 0.75, 0.85, 0.35), 2, 6, 2))
		b.add_theme_stylebox_override("hover", Kit.box(Color(0.5, 0.75, 0.85, 0.22), Kit.GOLD, 3, 6, 2))
		b.add_theme_stylebox_override("pressed", Kit.box(Color(0.5, 0.75, 0.85, 0.3), Kit.GOLD, 3, 6, 2))
		b.add_theme_stylebox_override("disabled", Kit.box(Color(0.5, 0.75, 0.85, 0.1), Kit.GOLD, 2, 6, 2))
		b.pressed.connect(turn.bind(i))
		_b.append(b)
		_view.add_child(b)
	body.add_child(_view)


func _corner(c: Vector2i) -> Vector2:
	return Vector2(110 + c.x * CELL, c.y * CELL)


func _mid(c: Vector2i) -> Vector2:
	return _corner(c) + Vector2(CELL, CELL) / 2


## Follow the light. Returns the squares it turns at, whether it gets out, and how many prisms it touches.
static func trace(st: Array) -> Dictionary:
	var p := Vector2i(-1, ROW)
	var d := Vector2i.RIGHT
	var path: Array[Vector2i] = [p]
	var lit := {}
	for n in 80:
		p += d
		if not Rect2i(0, 0, W, H).has_point(p):
			break
		var i := AT.find(p)
		if i >= 0:
			lit[i] = true
			path.append(p)
			d = Vector2i(-d.y, -d.x) if st[i] else Vector2i(d.y, d.x)
	path.append(p)
	return {"path": path, "out": p == Vector2i(W, ROW), "lit": lit}


static func hint(st: Array) -> String:
	for i in AT.size():
		if st[i] != SOLVED[i]:
			return "Try turning the prism in row %d, square %d from the left." % [AT[i].y + 1, AT[i].x + 1]
	return "The prisms look right to me."


func turn(i: int) -> void:
	if done:
		return
	on[i] = 1 - on[i]
	Sfx.play("glass", randf_range(0.9, 1.15), -8.0)
	_view.queue_redraw()
	var r := trace(on)
	if r.out and r.lit.size() == AT.size():
		win("Every prism is alight. What a beam!")
	elif r.out:
		say("The light gets out, but only touches %d prisms of 8. It should be brighter." % r.lit.size())
	else:
		say("The light touches %d prisms of 8, then goes astray." % r.lit.size())


func _draw_view() -> void:
	_view.draw_rect(Rect2(_corner(Vector2i.ZERO), Vector2(W, H) * CELL), Color(0.05, 0.08, 0.13))
	for x in W + 1:
		_view.draw_line(_corner(Vector2i(x, 0)), _corner(Vector2i(x, H)), Color(1, 1, 1, 0.05), 1)
	for y in H + 1:
		_view.draw_line(_corner(Vector2i(0, y)), _corner(Vector2i(W, y)), Color(1, 1, 1, 0.05), 1)
	var r := trace(on)
	var bright: bool = r.out and r.lit.size() == AT.size()
	for k in r.path.size() - 1:
		var a := _mid(r.path[k])
		var b := _mid(r.path[k + 1])
		if k == r.path.size() - 2 and not r.out: # Stops at the edge of the frame.
			b -= (b - a).normalized() * CELL / 2
		for w in [[22, 0.12], [12, 0.3], [5, 1.0]]:
			_view.draw_line(a, b, Color(1.0, 0.86, 0.5, w[1]), w[0], true)
	for i in AT.size():
		var c := _mid(AT[i])
		var q := Vector2(26, -26) if on[i] else Vector2(26, 26)
		_view.draw_line(c - q, c + q, Color(0.2, 0.35, 0.42), 14, true)
		_view.draw_line(c - q, c + q, Color(1.0, 0.95, 0.75) if r.lit.has(i) else Color(0.62, 0.82, 0.9), 8, true)
	var lamp := _mid(Vector2i(-1, ROW))
	_view.draw_circle(lamp, 26, Color(1.0, 0.86, 0.5))
	_view.draw_circle(lamp, 16, Color.WHITE)
	Kit.words(_view, "lamp", "Lamp", lamp + Vector2(0, 46), 90, 20, Kit.CREAM)
	var sea := _mid(Vector2i(W, ROW))
	for k in 3:
		_view.draw_arc(sea + Vector2(-18 + k * 12, 0), 34 - k * 6, -1.1, 1.1, 20, Kit.GOLD if bright else Color(0.4, 0.5, 0.55), 6, true)
	Kit.words(_view, "sea", "Out to sea", sea + Vector2(2, 56), 110, 20, Kit.CREAM)
