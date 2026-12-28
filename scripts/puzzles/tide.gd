extends Puzzle
## Set the hour somebody says they were on the beach, and the height of the tide from the table.

const TABLE := [[18, 1.2], [19, 2.5], [20, 3.8], [21, 4.7], [22, 4.3], [23, 3.0], [24, 1.6]]
const HOUR := 21
const SAND := 2.0 ## Height of the beach, in metres.
var hour := 18
var height := 1.0
var _shown := 1.0
var _t := 0.0
var _view := Control.new()
var _hour: Label
var _height: Label


func setup() -> void:
	title = "High Water"
	tip = "Dr Tull says he was standing on the beach. Set the hour he told me, then the height of the sea at that hour. The tide table is below."
	_view.custom_minimum_size = Vector2(900, 270)
	_view.clip_contents = true
	_view.draw.connect(_draw_view)
	body.add_child(_view)
	var t := Kit.wrap(Kit.label("   ".join(TABLE.map(func(r): return ("%s: %.1f m" % [_clock(r[0]), r[1]]).replace(" ", "\u00a0"))), 21, Kit.INK, "SpecialElite-Regular"), 900)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	t.add_theme_stylebox_override("normal", Kit.box(Color(0.92, 0.86, 0.7), Color(0.5, 0.36, 0.14), 3, 4, 12))
	body.add_child(t)
	var row := Kit.hbox(14)
	row.add_child(Kit.button("◀", turn.bind(-1), 28))
	_hour = _value(row, 160)
	row.add_child(Kit.button("▶", turn.bind(1), 28))
	var gap := Control.new()
	gap.custom_minimum_size.x = 50
	row.add_child(gap)
	row.add_child(Kit.button("▼", raise.bind(-1), 28))
	_height = _value(row, 260)
	row.add_child(Kit.button("▲", raise.bind(1), 28))
	body.add_child(row)
	_update()


func _value(row: Control, w: float) -> Label:
	var l := Kit.label("", 28, Kit.GOLD)
	l.custom_minimum_size.x = w
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	row.add_child(l)
	return l


static func _clock(h: int) -> String:
	return "Midnight" if h == 24 else "%d pm" % (h - 12)


static func tide_at(h: int) -> float:
	for r in TABLE:
		if r[0] == h:
			return r[1]
	return 0.0


func turn(d: int) -> void:
	if not done:
		hour = clampi(hour + d, TABLE[0][0], TABLE[-1][0])
		Sfx.play("tick", 1.0, -6.0)
		_update()


## The height moves between the figures in the table, so it can always be matched.
func raise(d: int) -> void:
	if done:
		return
	var steps := heights()
	height = steps[clampi(steps.find(height) + d, 0, steps.size() - 1)]
	Sfx.play("pour", 0.7, -14.0)
	_update()


static func heights() -> Array:
	var all := [1.0]
	for r in TABLE:
		all.append(r[1])
	all.sort()
	return all


func _update() -> void:
	_hour.text = _clock(hour)
	_height.text = "Sea: %.1f metres" % height
	if hour == HOUR and height == tide_at(HOUR):
		win("At nine o'clock that beach was nearly three metres under water!")


func _process(dt: float) -> void:
	_t += dt
	_shown = lerpf(_shown, height, 1.0 - exp(-4.0 * dt))
	_view.queue_redraw()


func _y(metres: float) -> float:
	return 250.0 - metres * 42.0


func _draw_view() -> void:
	var s := _view.size
	_view.draw_rect(Rect2(Vector2.ZERO, s), Color(0.13, 0.17, 0.27))
	_view.draw_circle(Vector2(760, 45), 24, Color(0.75, 0.78, 0.8))
	var sand := Color(0.76, 0.65, 0.45)
	_view.draw_colored_polygon([Vector2(0, 270), Vector2(0, _y(5.5)), Vector2(150, _y(5.4)), Vector2(210, _y(SAND)), Vector2(620, _y(SAND)), Vector2(900, _y(0.1)), Vector2(900, 270)], sand)
	var f := Vector2(420, _y(SAND)) # Somebody with binoculars.
	var ink := Color(0.07, 0.07, 0.1)
	_view.draw_line(f, f + Vector2(8, -30), ink, 7)
	_view.draw_line(f + Vector2(18, 0), f + Vector2(8, -30), ink, 7)
	_view.draw_line(f + Vector2(8, -28), f + Vector2(8, -58), ink, 14)
	_view.draw_circle(f + Vector2(8, -72), 10, ink)
	_view.draw_line(f + Vector2(8, -52), f + Vector2(26, -70), ink, 5)
	_view.draw_line(f + Vector2(14, -73), f + Vector2(30, -73), ink, 7)
	var top := PackedVector2Array()
	for i in 46:
		top.append(Vector2(i * 20, _y(_shown) + 3.5 * sin(_t * 1.8 + i * 0.7)))
	var sea := top.duplicate()
	sea.append_array([Vector2(900, 270), Vector2(0, 270)])
	# Only the part to the right of the shore is wet.
	for i in 45:
		for q in [i]:
			var x: float = q * 20.0
			var ground := _y(5.4) if x < 150 else (lerpf(_y(5.4), _y(SAND), clampf((x - 150) / 60.0, 0, 1)) if x < 620 else lerpf(_y(SAND), _y(0.1), (x - 620) / 280.0))
			if ground > top[i].y:
				_view.draw_colored_polygon([top[i], top[i + 1], Vector2(x + 20, maxf(ground, top[i].y + 1)), Vector2(x, maxf(ground, top[i].y + 1))], Color(0.16, 0.42, 0.55, 0.72))
				_view.draw_line(top[i], top[i + 1], Color(0.8, 0.9, 0.95, 0.8), 3)
	for m in range(0, 6):
		_view.draw_line(Vector2(868, _y(m)), Vector2(886, _y(m)), Kit.CREAM, 2)
		Kit.words(_view, "m%d" % m, "%d m" % m, Vector2(840, _y(m)), 50, 17, Kit.CREAM)
	Kit.words(_view, "beach", "The beach", Vector2(300, _y(SAND) + 24), 160, 19, ink)
