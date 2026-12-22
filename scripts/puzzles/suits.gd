extends Puzzle
## Four suit drums, in the order of Zoltan's rhyme.

const NAMES := ["spade", "diamond", "club", "heart"]
const ANSWER := [3, 2, 1, 0]
var at := [0, 0, 0, 0]
var _b: Array[Button] = []


func setup() -> void:
	title = "The Vanishing Cabinet"
	tip = "Four brass drums, each with a playing-card suit. Zoltan's rhyme gives the order."
	var row := Kit.hbox(18)
	for i in 4:
		var b := Button.new()
		b.custom_minimum_size = Vector2(118, 150)
		b.add_theme_stylebox_override("normal", Kit.box(Color(0.92, 0.87, 0.74), Color(0.5, 0.36, 0.14), 4))
		b.add_theme_stylebox_override("hover", Kit.box(Color(1.0, 0.96, 0.84), Kit.GOLD, 4))
		b.add_theme_stylebox_override("pressed", Kit.box(Color(0.85, 0.78, 0.6), Kit.GOLD, 4))
		b.add_theme_stylebox_override("disabled", Kit.box(Color(0.95, 0.9, 0.72), Kit.GOLD, 4))
		b.pressed.connect(turn.bind(i))
		b.draw.connect(func(): draw_suit(b, NAMES[at[i]], b.size / 2, 36))
		_b.append(b)
		row.add_child(b)
	body.add_child(row)


static func draw_suit(c: CanvasItem, k: String, p: Vector2, s: float) -> void:
	var col := Color(0.7, 0.1, 0.1) if k in ["heart", "diamond"] else Color(0.06, 0.06, 0.08)
	match k:
		"diamond":
			c.draw_colored_polygon([p + Vector2(0, -s * 1.1), p + Vector2(s * 0.75, 0), p + Vector2(0, s * 1.1), p + Vector2(-s * 0.75, 0)], col)
		"heart", "spade":
			var g := 1.0 if k == "heart" else -1.0
			for q in [-1.0, 1.0]:
				c.draw_circle(p + Vector2(q * s * 0.44, -g * s * 0.3), s * 0.48, col)
			c.draw_colored_polygon([p + Vector2(-s * 0.86, -g * s * 0.08), p + Vector2(s * 0.86, -g * s * 0.08), p + Vector2(0, g * s)], col)
		"club":
			for q in [Vector2(0, -0.5), Vector2(-0.48, 0.2), Vector2(0.48, 0.2)]:
				c.draw_circle(p + q * s, s * 0.43, col)
	if k in ["spade", "club"]:
		c.draw_colored_polygon([p, p + Vector2(s * 0.32, s * 1.05), p + Vector2(-s * 0.32, s * 1.05)], col)


func turn(i: int) -> void:
	at[i] = (at[i] + 1) % 4
	_b[i].queue_redraw()
	Sfx.play("tick", 0.8 + 0.1 * at[i], -5.0)
	if at == ANSWER:
		win("Abracadabra! The door swings open.")
