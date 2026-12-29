extends Puzzle
## Measure exactly four litres of fuel with a five litre can and a three litre can.

const SIZE := [5, 3]
const WANT := 4
var has := [0, 0]
var _shown := [0.0, 0.0]
var _cans: Array[Control] = []


func setup() -> void:
	title = "The Empty Fuel Tank"
	tip = "The generator starts on exactly 4 litres. There are two cans, one holding 5 litres and one holding 3, and a big drum to fill them from."
	var row := Kit.hbox(60)
	for i in 2:
		var col := Kit.vbox(8)
		var c := Control.new()
		c.custom_minimum_size = Vector2(260, 300)
		c.draw.connect(_draw_can.bind(c, i))
		_cans.append(c)
		col.add_child(c)
		col.add_child(Kit.button("Fill from the drum", fill.bind(i), 23))
		col.add_child(Kit.button("Tip back into the drum", empty.bind(i), 23))
		col.add_child(Kit.button("Pour into the other can", pour.bind(i), 23))
		row.add_child(col)
	body.add_child(row)


func fill(i: int) -> void:
	_change(i, SIZE[i])


func empty(i: int) -> void:
	_change(i, 0)


func pour(i: int) -> void:
	var n := mini(has[i], SIZE[1 - i] - has[1 - i])
	if done or n == 0:
		Sfx.play("locked", 1.2, -10.0)
		return
	has[1 - i] += n
	_change(i, has[i] - n)


func _change(i: int, n: int) -> void:
	if done:
		return
	has[i] = n
	Sfx.play("pour", randf_range(0.9, 1.1), -5.0)
	if has[0] == WANT:
		win("Exactly 4 litres. In it goes!")


func _process(dt: float) -> void:
	for i in 2:
		_shown[i] = lerpf(_shown[i], has[i], 1.0 - exp(-7.0 * dt))
		_cans[i].queue_redraw()


func _draw_can(c: Control, i: int) -> void:
	var unit := 42.0
	var r := Rect2(50, 262 - SIZE[i] * unit, 160, SIZE[i] * unit)
	c.draw_rect(r, Color(0.12, 0.16, 0.15))
	var h: float = _shown[i] * unit
	c.draw_rect(Rect2(r.position.x, r.end.y - h, r.size.x, h), Color(0.85, 0.55, 0.18))
	for k in range(1, SIZE[i] + 1):
		var y := r.end.y - k * unit
		c.draw_line(Vector2(r.position.x, y), Vector2(r.position.x + 28, y), Kit.CREAM, 3)
		Kit.words(c, "mark%d" % k, str(k), Vector2(r.position.x + 44, y + 10), 30, 20, Kit.CREAM)
	c.draw_rect(r, Color(0.7, 0.25, 0.18), false, 7)
	c.draw_arc(Vector2(130, r.position.y - 3), 34, PI, TAU, 20, Color(0.7, 0.25, 0.18), 8, true)
	Kit.words(c, "now", "%d of %d litres" % [has[i], SIZE[i]], Vector2(130, r.end.y + 22), 200, 20, Color.WHITE)
