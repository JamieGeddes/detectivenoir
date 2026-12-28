extends Puzzle
## Work out from the conductor's notes which punch belongs to which passenger.

const PEOPLE := ["Detective Quill", "Professor Thrupp", "Clara Lark", "Lady Blythe"]
const SHAPES := ["star", "heart", "moon", "bell"]
const ANSWER := [0, 3, 1, 2]
const NOTES := "Four passengers, four shapes, one each.\n\n•  The star went to the detective. Seemed right.\n•  The Professor got neither the moon nor the heart.\n•  Miss Lark would not have the bell. She said it was out of tune.\n•  Lady Blythe told me that hearts are soppy."
var at := [0, 0, 0, 0]
var _b: Array[Button] = []


func setup() -> void:
	title = "Mr Pike's Ticket Punches"
	tip = "Click a ticket to change its shape. Which punch belongs to whom?"
	var n := Kit.wrap(Kit.label(NOTES, 22, Kit.INK, "SpecialElite-Regular"), 740)
	n.add_theme_stylebox_override("normal", Kit.box(Color(0.92, 0.86, 0.7), Color(0.5, 0.36, 0.14), 3, 4, 16))
	body.add_child(n)
	var row := Kit.hbox(14)
	for i in 4:
		var col := Kit.vbox(4)
		var b := Button.new()
		b.custom_minimum_size = Vector2(180, 120)
		for s in [["normal", Color(0.62, 0.72, 0.62)], ["hover", Color(0.7, 0.82, 0.7)], ["pressed", Color(0.55, 0.64, 0.55)], ["disabled", Color(0.72, 0.84, 0.72)]]:
			b.add_theme_stylebox_override(s[0], Kit.box(s[1], Kit.GOLD if s[0] == "hover" else Color(0.25, 0.32, 0.25), 3))
		b.pressed.connect(turn.bind(i))
		b.draw.connect(func(): draw_shape(b, SHAPES[at[i]], b.size / 2, 34, Color(0.08, 0.09, 0.1)))
		_b.append(b)
		col.add_child(b)
		var l := Kit.label(PEOPLE[i], 20)
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		col.add_child(l)
		row.add_child(col)
	body.add_child(row)


static func draw_shape(c: CanvasItem, k: String, p: Vector2, s: float, col: Color) -> void:
	var pts := PackedVector2Array()
	match k:
		"star":
			for i in 10:
				pts.append(p + Vector2.UP.rotated(TAU * i / 10) * (s if i % 2 == 0 else s * 0.42))
		"heart":
			for i in 40:
				var a := TAU * i / 40
				pts.append(p + Vector2(16 * pow(sin(a), 3), -(13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a))) * s / 16.0)
		"moon":
			for i in 25: # Outer edge, then back along the inner one.
				pts.append(p + Vector2.from_angle(lerpf(-2.2, 2.2, i / 24.0) + PI) * s)
			for i in range(1, 24):
				pts.append(p + Vector2(s * 0.42, 0) + Vector2.from_angle(lerpf(2.2, -2.2, i / 24.0) + PI) * s * 0.81)
		"bell":
			for q in [[-0.95, 0.6], [-0.6, 0.3], [-0.55, -0.3], [-0.3, -0.75], [0, -0.9], [0.3, -0.75], [0.55, -0.3], [0.6, 0.3], [0.95, 0.6]]:
				pts.append(p + Vector2(q[0], q[1]) * s)
			c.draw_circle(p + Vector2(0, s * 0.75), s * 0.2, col)
	c.draw_colored_polygon(pts, col)


func turn(i: int) -> void:
	if done:
		return
	at[i] = (at[i] + 1) % 4
	_b[i].queue_redraw()
	Sfx.play("click", 1.3)
	if at == ANSWER:
		win("That fits every note. The crescent moon is Lady Blythe's.")
