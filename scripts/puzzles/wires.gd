extends Puzzle
## Turn the tiles so the wire runs from battery to bulb.

const W := 5
const H := 3
const SIZE := 104.0
## Sides: 1 north, 2 east, 4 south, 8 west. This is the solved board.
const SOLVED := [
	[6, 12, 6, 10, 12],
	[9, 5, 3, 12, 3],
	[5, 3, 10, 9, 10],
]
const START := [[2, 1, 3, 1, 2], [1, 1, 2, 3, 3], [0, 2, 1, 1, 0]]
var tiles := []
var powered := {}
var _buttons := {}


func setup() -> void:
	title = "The Fuse Box"
	tip = "Click a tile to turn it. Run the wire from the battery on the left to the bulb on the right."
	for y in H:
		var r := []
		for x in W:
			r.append(spin(SOLVED[y][x], START[y][x]))
		tiles.append(r)
	var row := Kit.hbox(10)
	row.add_child(_end(true))
	var g := GridContainer.new()
	g.columns = W
	g.add_theme_constant_override("h_separation", 4)
	g.add_theme_constant_override("v_separation", 4)
	for y in H:
		for x in W:
			var b := Button.new()
			b.custom_minimum_size = Vector2(SIZE, SIZE)
			b.pressed.connect(rotate_tile.bind(x, y))
			b.draw.connect(_draw_tile.bind(b, x, y))
			_buttons[Vector2i(x, y)] = b
			g.add_child(b)
	row.add_child(g)
	row.add_child(_end(false))
	body.add_child(row)
	flow()


static func spin(m: int, times: int) -> int:
	for i in times:
		m = ((m << 1) | (m >> 3)) & 15
	return m


func rotate_tile(x: int, y: int) -> void:
	if done:
		return
	tiles[y][x] = spin(tiles[y][x], 1)
	Sfx.play("tick", randf_range(0.8, 1.0), -4.0)
	flow()
	if powered.has("bulb"):
		Sfx.play("power")
		win("A hum, a spark... and there was light!")


## Flood power from the battery, which feeds the left of the middle row.
func flow() -> void:
	powered = {}
	var todo := []
	if tiles[1][0] & 8:
		todo.append(Vector2i(0, 1))
	while todo:
		var c: Vector2i = todo.pop_back()
		if powered.has(c):
			continue
		powered[c] = true
		var m: int = tiles[c.y][c.x]
		for d in [[1, 0, -1, 4], [2, 1, 0, 8], [4, 0, 1, 1], [8, -1, 0, 2]]:
			if m & d[0]:
				var n := c + Vector2i(d[1], d[2])
				if n == Vector2i(W, 1):
					powered["bulb"] = true
				elif n.x >= 0 and n.x < W and n.y >= 0 and n.y < H and tiles[n.y][n.x] & d[3]:
					todo.append(n)
	for b in _buttons.values():
		b.queue_redraw()


func _draw_tile(b: Button, x: int, y: int) -> void:
	var on := powered.has(Vector2i(x, y))
	var c := b.size / 2
	var m: int = tiles[y][x]
	for d in [[1, Vector2.UP], [2, Vector2.RIGHT], [4, Vector2.DOWN], [8, Vector2.LEFT]]:
		if m & d[0]:
			var e: Vector2 = c + d[1] * (SIZE / 2)
			if on:
				b.draw_line(c, e, Color(1.0, 0.7, 0.2, 0.25), 30)
			b.draw_line(c, e, Color(0.08, 0.05, 0.03), 18)
			b.draw_line(c, e, Color(1.0, 0.8, 0.35) if on else Color(0.5, 0.32, 0.2), 11)
	b.draw_circle(c, 11, Color(1.0, 0.85, 0.45) if on else Color(0.45, 0.3, 0.2))


func _end(battery: bool) -> Control:
	var c := Control.new()
	c.custom_minimum_size = Vector2(84, H * SIZE)
	c.draw.connect(func():
		var m := Vector2(42, c.size.y / 2)
		if battery:
			c.draw_rect(Rect2(m - Vector2(24, 44), Vector2(48, 88)), Color(0.55, 0.12, 0.1))
			c.draw_rect(Rect2(m - Vector2(24, 44), Vector2(48, 26)), Kit.GOLD)
			c.draw_rect(Rect2(m - Vector2(9, 53), Vector2(18, 9)), Color(0.7, 0.7, 0.72))
			c.draw_line(m + Vector2(24, 0), m + Vector2(52, 0), Color(1.0, 0.8, 0.35), 11)
		else:
			var on := powered.has("bulb")
			if on:
				c.draw_circle(m, 52, Color(1.0, 0.8, 0.3, 0.3))
			c.draw_line(m - Vector2(52, 0), m, Color(1.0, 0.8, 0.35) if on else Color(0.5, 0.32, 0.2), 11)
			c.draw_circle(m, 30, Color(1.0, 0.92, 0.6) if on else Color(0.22, 0.22, 0.26))
			c.draw_arc(m, 30, 0, TAU, 32, Kit.GOLD, 3, true))
	_buttons["end%s" % battery] = c
	return c
