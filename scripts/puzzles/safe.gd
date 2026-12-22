extends Puzzle
## Dial safe: set three numbers in order.

const ANSWER := [8, 24, 3]
const MARKS := 30
var entered: Array = []
var value := 0
var _angle := 0.0
var _dial := Control.new()
var _lamps := Control.new()
var _read: Label


func setup() -> void:
	title = "The Manager's Safe"
	tip = "Turn the dial with the arrows, the mouse wheel or by dragging. Press Set to enter each of the three numbers."
	_dial.custom_minimum_size = Vector2(330, 330)
	_dial.draw.connect(_draw_dial)
	_dial.gui_input.connect(_drag)
	var c := Kit.hbox()
	c.add_child(_dial)
	body.add_child(c)
	_lamps.custom_minimum_size = Vector2(0, 34)
	_lamps.draw.connect(func():
		for i in 3:
			var p := Vector2(_lamps.size.x / 2 + (i - 1) * 46, 17)
			_lamps.draw_circle(p, 12, Color(1.0, 0.75, 0.3) if i < entered.size() else Color(0.16, 0.16, 0.2))
			_lamps.draw_arc(p, 12, 0, TAU, 24, Kit.GOLD, 2, true))
	body.add_child(_lamps)
	var row := Kit.hbox()
	row.add_child(Kit.button("◀", nudge.bind(-1), 28))
	_read = Kit.label("0", 44, Kit.GOLD)
	_read.custom_minimum_size.x = 90
	_read.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	row.add_child(_read)
	row.add_child(Kit.button("▶", nudge.bind(1), 28))
	row.add_child(Kit.button("Set number", enter, 26))
	body.add_child(row)


func nudge(d: int) -> void:
	value = posmod(value + d, MARKS)
	_angle = -TAU * value / MARKS
	_read.text = str(value)
	_dial.queue_redraw()
	Sfx.play("tick", 1.3, -9.0)


func _drag(e: InputEvent) -> void:
	if done:
		return
	if e is InputEventMouseButton and e.pressed:
		if e.button_index == MOUSE_BUTTON_WHEEL_UP:
			nudge(1)
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN:
			nudge(-1)
	elif e is InputEventMouseMotion and e.button_mask & MOUSE_BUTTON_MASK_LEFT:
		var c := _dial.size / 2
		_angle += (e.position - e.relative - c).angle_to(e.position - c)
		var v := posmod(roundi(-_angle / TAU * MARKS), MARKS)
		if v != value:
			value = v
			_read.text = str(v)
			Sfx.play("tick", 1.3, -9.0)
		_dial.queue_redraw()


func enter() -> void:
	entered.append(value)
	Sfx.play("clunk", 1.0 + entered.size() * 0.1)
	_lamps.queue_redraw()
	if entered.size() < 3:
		return
	if entered == ANSWER:
		win("Clunk. The safe is open.")
		return
	var right := 0
	for i in 3:
		right += 1 if entered[i] == ANSWER[i] else 0
	say(["Nothing. None of those numbers felt right.", "One of those numbers felt right.", "So close! Two of those numbers felt right."][right])
	entered = []
	_lamps.queue_redraw()


func _draw_dial() -> void:
	var c := _dial.size / 2
	_dial.draw_circle(c, 160, Color(0.13, 0.17, 0.16))
	_dial.draw_arc(c, 160, 0, TAU, 64, Kit.GOLD, 4, true)
	_dial.draw_circle(c, 146, Color(0.06, 0.06, 0.075))
	var f := Kit.font("QuillSans")
	for i in MARKS:
		var d := Vector2.UP.rotated(_angle + TAU * i / MARKS)
		var big := i % 5 == 0
		_dial.draw_line(c + d * 144, c + d * (124 if big else 133), Kit.CREAM, 3 if big else 2, true)
		if big or i % 2 == 0 and false:
			_dial.draw_string(f, c + d * 104 + Vector2(-20, 9), str(i), HORIZONTAL_ALIGNMENT_CENTER, 40, 25, Kit.CREAM)
	_dial.draw_circle(c, 66, Color(0.6, 0.62, 0.66))
	_dial.draw_circle(c, 56, Color(0.42, 0.44, 0.48))
	for i in 24:
		var d := Vector2.UP.rotated(_angle + TAU * i / 24)
		_dial.draw_line(c + d * 57, c + d * 66, Color(0.2, 0.2, 0.23), 3)
	_dial.draw_colored_polygon([c + Vector2(0, -140), c + Vector2(-11, -166), c + Vector2(11, -166)], Color(0.95, 0.25, 0.15))
