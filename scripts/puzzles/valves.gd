extends Puzzle
## Three steam wheels, set from 0 to 4, share the steam between three gauges.

const ANSWER := [2, 1, 3]
const GAUGES := ["Heat", "Light", "Boiler"]
var set_to := [4, 3, 0]
var _dials: Array[Control] = []
var _shown := [0.0, 0.0, 0.0]
var _labels: Array[Label] = []


func setup() -> void:
	title = "The Steam Wheels"
	tip = "The three wheels share out the boiler's steam. Turn them until all three needles are in the green."
	var top := Kit.hbox(34)
	for i in 3:
		var col := Kit.vbox(4)
		var d := Control.new()
		d.custom_minimum_size = Vector2(190, 170)
		d.draw.connect(_draw_gauge.bind(d, i))
		_dials.append(d)
		col.add_child(d)
		var l := Kit.label(GAUGES[i], 24, Kit.GOLD)
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		col.add_child(l)
		top.add_child(col)
	body.add_child(top)
	var row := Kit.hbox(34)
	for i in 3:
		var h := Kit.hbox(6)
		h.custom_minimum_size.x = 190
		h.add_child(Kit.button("◀", turn.bind(i, -1), 26))
		var l := Kit.label(str(set_to[i]), 40, Kit.CREAM)
		l.custom_minimum_size.x = 50
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		_labels.append(l)
		h.add_child(l)
		h.add_child(Kit.button("▶", turn.bind(i, 1), 26))
		row.add_child(h)
	body.add_child(row)
	_shown = levels(set_to).map(func(v): return float(v))


## Heat, light and boiler pressure for a set of wheels. All three should read 5.
static func levels(s: Array) -> Array:
	return [2 * s[0] + s[1], 2 * s[1] + s[2], 11 - s[0] - s[1] - s[2]]


func turn(i: int, d: int) -> void:
	if done:
		return
	var to := clampi(set_to[i] + d, 0, 4)
	if to == set_to[i]:
		Sfx.play("locked", 1.2, -10.0)
		return
	set_to[i] = to
	_labels[i].text = str(to)
	Sfx.play("steam", randf_range(0.9, 1.1), -10.0)
	if levels(set_to) == [5, 5, 5]:
		win("All three in the green. Listen to that!")


func _process(dt: float) -> void:
	var want := levels(set_to)
	for i in 3:
		_shown[i] = lerpf(_shown[i], want[i], 1.0 - exp(-6.0 * dt))
		_dials[i].queue_redraw()


func _draw_gauge(d: Control, i: int) -> void:
	var c := Vector2(95, 88)
	var at := func(v: float) -> float: return deg_to_rad(150 + clampf(v, 0, 12) * 20)
	d.draw_circle(c, 80, Color(0.6, 0.45, 0.2))
	d.draw_circle(c, 72, Color(0.93, 0.89, 0.78))
	d.draw_arc(c, 60, at.call(4.5), at.call(5.5), 12, Color(0.15, 0.55, 0.25), 15)
	d.draw_arc(c, 60, at.call(9.0), at.call(12.0), 16, Color(0.7, 0.16, 0.12), 8)
	for v in 13:
		var a: float = at.call(v)
		d.draw_line(c + Vector2.from_angle(a) * 54, c + Vector2.from_angle(a) * 68, Kit.INK, 2)
	var n: float = at.call(_shown[i])
	d.draw_line(c - Vector2.from_angle(n) * 14, c + Vector2.from_angle(n) * 56, Color(0.1, 0.08, 0.08), 5, true)
	d.draw_circle(c, 8, Color(0.6, 0.45, 0.2))
