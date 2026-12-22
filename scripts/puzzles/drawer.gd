extends Puzzle
## Three-digit desk lock. Answer: the time on the stopped clock.

const ANSWER := [3, 4, 5]
var digits := [0, 0, 0]
var _labels: Array[Label] = []


func setup() -> void:
	title = "The Desk Drawer"
	tip = "A label in your own handwriting: 'Forgotten the number again? Ask the one who never moves with the times.'"
	var row := Kit.hbox(26)
	for i in 3:
		var col := Kit.vbox(6)
		col.add_child(Kit.button("▲", turn.bind(i, 1), 28))
		var l := Kit.label("0", 72, Kit.INK, "SpecialElite-Regular")
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		l.custom_minimum_size = Vector2(92, 0)
		l.add_theme_stylebox_override("normal", Kit.box(Color(0.9, 0.82, 0.62), Color(0.5, 0.36, 0.14), 4, 6, 8))
		_labels.append(l)
		col.add_child(l)
		col.add_child(Kit.button("▼", turn.bind(i, -1), 28))
		row.add_child(col)
	body.add_child(row)


func turn(i: int, d: int) -> void:
	digits[i] = posmod(digits[i] + d, 10)
	_labels[i].text = str(digits[i])
	Sfx.play("tick", randf_range(0.9, 1.1), -6.0)
	if digits == ANSWER:
		win("Click! The drawer slides open.")
