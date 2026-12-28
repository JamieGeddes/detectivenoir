extends Puzzle
## Six bags to put in the order of the train's stops. Click two to swap them.

const ORDER := ["Marsh End", "Tolling", "Harrow Bank", "Pinewick", "Owlcote", "Frostwick"]
const COLOURS := [Color(0.45, 0.2, 0.14), Color(0.16, 0.3, 0.24), Color(0.5, 0.36, 0.16), Color(0.2, 0.22, 0.4), Color(0.4, 0.16, 0.3), Color(0.3, 0.3, 0.32)]
var at := [3, 5, 0, 4, 2, 1]
var held := -1
var _b: Array[Button] = []


func setup() -> void:
	title = "The Fallen Luggage"
	tip = "First stop on the left, last stop on the right. Click two bags to swap them. The route map is on the wall, and below."
	var map := TextureRect.new()
	map.texture = load("res://assets/decals/routemap.png")
	map.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	map.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	map.custom_minimum_size = Vector2(900, 290)
	body.add_child(map)
	var row := Kit.hbox(12)
	for i in ORDER.size():
		var b := Button.new()
		b.custom_minimum_size = Vector2(160, 150)
		for s in ["normal", "hover", "pressed", "disabled", "focus"]:
			b.add_theme_stylebox_override(s, StyleBoxEmpty.new())
		b.pressed.connect(pick.bind(i))
		b.draw.connect(_draw_bag.bind(i))
		b.focus_entered.connect(b.queue_redraw)
		b.focus_exited.connect(b.queue_redraw)
		_b.append(b)
		row.add_child(b)
	body.add_child(row)


func pick(i: int) -> void:
	if done:
		return
	Sfx.play("click")
	if held < 0:
		held = i
	else:
		var t: int = at[held]
		at[held] = at[i]
		at[i] = t
		held = -1
		Sfx.play("clunk", 1.3, -8.0)
	for b in _b:
		b.queue_redraw()
	if at == range(ORDER.size()):
		win("All in order, and the way is clear.")


func _draw_bag(i: int) -> void:
	var b := _b[i]
	var up := -10.0 if held == i else 0.0
	var c: Color = COLOURS[at[i]]
	var r := Rect2(6, 34 + up, b.size.x - 12, 106)
	b.draw_arc(Vector2(b.size.x / 2, 36 + up), 24, PI, TAU, 20, Color(0.75, 0.6, 0.3), 7, true)
	b.draw_rect(r, c)
	b.draw_rect(r, Kit.GOLD if held == i or b.has_focus() or b.is_hovered() else c.darkened(0.5), false, 4)
	for x in [26, b.size.x - 40]:
		b.draw_rect(Rect2(x, 34 + up, 14, 106), c.darkened(0.4))
	var tag := Rect2(12, 66 + up, b.size.x - 24, 40)
	b.draw_rect(tag, Color(0.92, 0.86, 0.7))
	Kit.words(b, "tag", ORDER[at[i]], tag.get_center(), tag.size.x, 20, Kit.INK)
