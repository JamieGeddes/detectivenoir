extends Puzzle
## A lamp flashes four letters. Match each pattern to the chart. The marks stay on screen, so nothing depends on timing.

const CODE := {"A": ".-", "B": "-...", "E": ".", "I": "..", "K": "-.-", "L": ".-..", "N": "-.", "O": "---", "R": ".-.", "S": "...", "T": "-", "W": ".--"}
const ANSWER := "WREN"
var typed := ""
var _t := 0.0
var _lamp := Control.new()
var _slots := Control.new()


func setup() -> void:
	title = "The Signal Lamp"
	tip = "Four letters, sent in short and long flashes. Match each one to the chart, and pick the letters in order."
	_lamp.custom_minimum_size = Vector2(760, 120)
	_lamp.draw.connect(_draw_lamp)
	body.add_child(_lamp)
	_slots.custom_minimum_size = Vector2(760, 96)
	_slots.draw.connect(_draw_slots)
	body.add_child(_slots)
	var g := GridContainer.new()
	g.columns = 6
	g.add_theme_constant_override("h_separation", 10)
	g.add_theme_constant_override("v_separation", 10)
	for l in CODE:
		var b := Kit.button(l, pick.bind(l), 28)
		b.custom_minimum_size = Vector2(118, 84)
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.draw.connect(func(): marks(b, CODE[l], Vector2(46, b.size.y / 2), 3.8, Kit.GOLD))
		g.add_child(b)
	var c := Kit.hbox()
	c.add_child(g)
	body.add_child(c)


static func marks(c: CanvasItem, code: String, p: Vector2, r: float, col: Color) -> void:
	for ch in code:
		var w := r * 2 if ch == "." else r * 4.4
		c.draw_rect(Rect2(p.x, p.y - r, w, r * 2), col)
		p.x += w + r


func pick(l: String) -> void:
	if done:
		return
	if ANSWER[typed.length()] == l:
		typed += l
		Sfx.play("click")
		if typed == ANSWER:
			win("WREN! A code word fit for a bird man.")
	else:
		Sfx.play("clunk", 0.9, -6.0)
		say("Not %s. Compare the marks under letter %d with the chart." % [l, typed.length() + 1])
	_slots.queue_redraw()


## The whole message as [on or off, length] beats.
static func beats() -> Array:
	var all := []
	for l in ANSWER:
		for ch in CODE[l]:
			all.append([true, 1.0 if ch == "." else 3.0])
			all.append([false, 1.0])
		all.append([false, 3.0])
	all.append([false, 5.0])
	return all


func _process(dt: float) -> void:
	_t += dt / 0.24
	_lamp.queue_redraw()


func _draw_lamp() -> void:
	var total := 0.0
	for b in beats():
		total += b[1]
	var t := fmod(_t, total)
	var on := false
	for b in beats():
		if t < b[1]:
			on = b[0]
			break
		t -= b[1]
	var c := Vector2(_lamp.size.x / 2, 60)
	if on:
		for r in [56, 48]:
			_lamp.draw_circle(c, r, Color(1.0, 0.8, 0.4, 0.2))
	_lamp.draw_circle(c, 38, Color(1.0, 0.86, 0.5) if on else Color(0.16, 0.15, 0.17))
	_lamp.draw_arc(c, 40, 0, TAU, 40, Kit.GOLD, 4, true)


func _draw_slots() -> void:
	for i in 4:
		var r := Rect2(_slots.size.x / 2 - 370 + i * 188, 4, 176, 88)
		_slots.draw_rect(r, Color(0.92, 0.86, 0.7))
		_slots.draw_rect(r, Kit.GOLD if i == typed.length() else Kit.INK, false, 4)
		marks(_slots, CODE[ANSWER[i]], r.position + Vector2(18, 66), 6.0, Kit.INK)
		Kit.words(_slots, "letter%d" % i, typed[i] if i < typed.length() else "?", r.position + Vector2(88, 32), 176, 38, Kit.INK)
