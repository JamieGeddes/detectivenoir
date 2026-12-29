extends Puzzle
## Which pair of boots left the print in the cave? Compare tread, heel and nails.

## Owner, tread, heel, which nail is missing (0 to 5).
const PAIRS := [["Hester's", "bars", "round", 1], ["The Captain's", "diamonds", "notch", 4], ["Miss Wisp's", "diamonds", "round", 4], ["Dr Tull's", "bars", "notch", 2], ["The spare pair", "diamonds", "notch", 1]]
const PRINT := ["diamonds", "notch", 4]
const ANSWER := 1


func setup() -> void:
	title = "Whose Boots?"
	tip = "I pressed each pair from the rack into the ashes by the fire. Which one matches the print from the cave?"
	var row := Kit.hbox(20)
	var first := Kit.vbox(4)
	var c := Control.new()
	c.custom_minimum_size = Vector2(170, 330)
	c.draw.connect(func():
		c.draw_rect(Rect2(Vector2.ZERO, c.size), Color(0.72, 0.6, 0.4))
		draw_print(c, PRINT[0], PRINT[1], PRINT[2], Color(0.36, 0.27, 0.16), Color(0.72, 0.6, 0.4)))
	first.add_child(c)
	first.add_child(_name("From the cave", Kit.GOLD))
	row.add_child(first)
	var gap := Control.new()
	gap.custom_minimum_size.x = 16
	row.add_child(gap)
	for i in PAIRS.size():
		var col := Kit.vbox(4)
		var b := Button.new()
		b.custom_minimum_size = Vector2(170, 330)
		for s in [["normal", Kit.GOLD.darkened(0.6)], ["hover", Kit.GOLD], ["pressed", Kit.GOLD], ["disabled", Kit.GOLD.darkened(0.6)]]:
			b.add_theme_stylebox_override(s[0], Kit.box(Color(0.5, 0.5, 0.5), s[1], 4))
		b.pressed.connect(pick.bind(i))
		b.draw.connect(func(): draw_print(b, PAIRS[i][1], PAIRS[i][2], PAIRS[i][3], Color(0.16, 0.16, 0.17), Color(0.5, 0.5, 0.5)))
		col.add_child(b)
		col.add_child(_name(PAIRS[i][0], Kit.CREAM))
		row.add_child(col)
	body.add_child(row)


func _name(s: String, c: Color) -> Label:
	var l := Kit.label(s, 21, c)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	return l


static func draw_print(c: CanvasItem, tread: String, heel: String, missing: int, ink: Color, bare: Color) -> void:
	var sole := PackedVector2Array()
	for i in 40:
		var a := TAU * i / 40
		sole.append(Vector2(85, 112) + Vector2(cos(a) * (50 - 9 * maxf(0, sin(a))), sin(a) * 90))
	c.draw_colored_polygon(sole, ink)
	c.draw_colored_polygon([Vector2(48, 232), Vector2(122, 232), Vector2(120, 285), Vector2(105, 304), Vector2(65, 304), Vector2(50, 285)], ink)
	if heel == "notch":
		c.draw_colored_polygon([Vector2(76, 306), Vector2(112, 306), Vector2(94, 272)], bare)
	for k in range(-3, 4):
		var y := 112.0 + k * 22
		var w := 34.0 * sqrt(maxf(0.1, 1.0 - pow(k / 4.0, 2)))
		if tread == "bars":
			c.draw_line(Vector2(85 - w, y), Vector2(85 + w, y), bare, 6)
		else:
			for q in [-1, 0, 1]:
				var p := Vector2(85 + q * w * 0.72, y)
				c.draw_colored_polygon([p + Vector2(0, -8), p + Vector2(8, 0), p + Vector2(0, 8), p + Vector2(-8, 0)], bare)
	for n in 6:
		if n != missing:
			c.draw_circle(Vector2(63 + (n % 3) * 22, 245 + (n / 3) * 18), 5, bare)


func pick(i: int) -> void:
	if done:
		return
	if i == ANSWER:
		win("A perfect match: the Captain's sea boots. But there's something odd inside them...")
		return
	Sfx.play("clunk", 0.9, -6.0)
	var p: Array = PAIRS[i]
	if p[1] != PRINT[0]:
		say("No. The pattern on the sole is different.")
	elif p[2] != PRINT[1]:
		say("Close, but the print from the cave has a notch cut out of the heel.")
	else:
		say("Very close! But count the nails in the heel. A different one is missing.")
