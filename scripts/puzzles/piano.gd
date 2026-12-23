extends Puzzle
## Play the bird's five notes. F and B are dead, because of what is hidden inside.

const KEYS := ["C", "D", "E", "F", "G", "A", "B", "C'"]
const SEMITONES := [0, 2, 4, 5, 7, 9, 11, 12]
const DEAD := [3, 6]
const TUNE := [4, 2, 0, 1, 5]
var played := 0
var _notes := Control.new()


func setup() -> void:
	low = true
	title = "Clara's Piano"
	tip = "Play the Nightingale's song: G, E, C, D, A."
	_notes.custom_minimum_size = Vector2(700, 44)
	_notes.draw.connect(func():
		for i in TUNE.size():
			var p := Vector2(_notes.size.x / 2 + (i - 2) * 70, 22)
			_notes.draw_circle(p, 18, Kit.GOLD if i < played else Color(0.16, 0.16, 0.2))
			Kit.words(_notes, "note%d" % i, KEYS[TUNE[i]], p, 36, 22, Kit.INK if i < played else Kit.CREAM, "QuillSans"))
	body.add_child(_notes)
	var row := Kit.hbox(4)
	for i in KEYS.size():
		var b := Button.new()
		b.text = "\n\n\n" + KEYS[i]
		b.custom_minimum_size = Vector2(84, 170)
		for c in ["font_color", "font_hover_color", "font_focus_color", "font_pressed_color", "font_disabled_color"]:
			b.add_theme_color_override(c, Kit.INK)
		b.add_theme_stylebox_override("normal", Kit.box(Color(0.93, 0.9, 0.82), Color(0.3, 0.25, 0.2), 2, 4))
		b.add_theme_stylebox_override("hover", Kit.box(Color(1.0, 0.97, 0.88), Kit.GOLD, 3, 4))
		b.add_theme_stylebox_override("pressed", Kit.box(Color(0.82, 0.78, 0.68), Kit.GOLD, 3, 4))
		b.add_theme_stylebox_override("disabled", Kit.box(Color(0.93, 0.9, 0.82), Color(0.3, 0.25, 0.2), 2, 4))
		b.pressed.connect(press.bind(i))
		row.add_child(b)
	body.add_child(row)


func press(i: int) -> void:
	if done:
		return
	if i in DEAD:
		played = 0
		Sfx.play("clunk", 1.4)
		say("Thunk. There's something in there, leaning on the strings.")
	else:
		Sfx.play("piano_note", pow(2.0, SEMITONES[i] / 12.0), -2.0)
		played = played + 1 if i == TUNE[played] else (1 if i == TUNE[0] else 0)
		if played == TUNE.size():
			Sfx.play("birdsong")
			win("Something inside the piano is singing!")
	_notes.queue_redraw()
