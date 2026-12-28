class_name Kit
## Shared look for all interface elements.

const GOLD := Color(0.86, 0.68, 0.36)
const CREAM := Color(0.94, 0.89, 0.77)
const INK := Color(0.045, 0.055, 0.09)
static var _theme: Theme


static func font(n: String) -> Font:
	var f: Font = load("res://assets/fonts/%s.ttf" % n)
	if f.fallbacks.is_empty(): # Browsers have no system font to take arrows and markers from.
		f.fallbacks = [load("res://assets/fonts/Symbols.ttf")]
	return f


static func scale() -> float:
	return 1.25 if Game.settings.big_text else 1.0


static func box(bg: Color, border := Color.TRANSPARENT, width := 0, radius := 6, pad := 14) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(width)
	s.set_corner_radius_all(radius)
	s.set_content_margin_all(pad)
	return s


static func theme() -> Theme:
	if _theme:
		return _theme
	var t := Theme.new()
	t.default_font = font("QuillSans")
	t.default_font_size = 24
	t.set_color("font_color", "Label", CREAM)
	for c in ["Button", "CheckButton", "OptionButton"]:
		t.set_color("font_color", c, CREAM)
		t.set_color("font_hover_color", c, Color.WHITE)
		t.set_color("font_focus_color", c, Color.WHITE)
		t.set_color("font_disabled_color", c, Color(CREAM, 0.35))
		t.set_stylebox("normal", c, box(Color(0.1, 0.12, 0.19, 0.92), Color(GOLD, 0.45), 1, 5, 12))
		t.set_stylebox("hover", c, box(Color(0.2, 0.19, 0.2, 0.96), GOLD, 2, 5, 12))
		t.set_stylebox("pressed", c, box(Color(0.32, 0.24, 0.12, 0.96), GOLD, 2, 5, 12))
		t.set_stylebox("disabled", c, box(Color(0.08, 0.09, 0.13, 0.7), Color(GOLD, 0.15), 1, 5, 12))
		t.set_stylebox("focus", c, box(Color(1, 0.8, 0.4, 0.08), Color(1.0, 0.85, 0.5), 3, 5, 12))
	t.set_stylebox("panel", "PanelContainer", box(Color(INK, 0.95), GOLD, 2, 8, 26))
	t.set_stylebox("slider", "HSlider", box(Color(0.22, 0.24, 0.32), Color(GOLD, 0.6), 1, 5, 5))
	t.set_stylebox("grabber_area", "HSlider", box(Color(GOLD, 0.75), GOLD, 0, 5, 5))
	t.set_stylebox("grabber_area_highlight", "HSlider", box(GOLD, GOLD, 0, 5, 5))
	_theme = t
	return t


## Set a font size that follows the "Larger text" setting.
static func sized(c: Control, size: int) -> void:
	c.set_meta("font_size", size)
	c.add_theme_font_size_override("font_size", int(size * scale()))


static func rescale(root: Node) -> void:
	for c: Control in root.find_children("*", "Control", true, false):
		if c.has_meta("font_size"):
			sized(c, c.get_meta("font_size"))


static func label(s: String, size := 24, color := CREAM, f := "") -> Label:
	var l := Label.new()
	l.text = s
	sized(l, size)
	l.add_theme_color_override("font_color", color)
	if f != "":
		l.add_theme_font_override("font", font(f))
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l


static func wrap(l: Label, width: float) -> Label:
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.custom_minimum_size.x = width
	return l


static func button(s: String, fn: Callable, size := 24) -> Button:
	var b := Button.new()
	b.text = s
	sized(b, size)
	b.pressed.connect(func():
		Sfx.play("click", 1.0, -8.0)
		fn.call())
	return b


static func vbox(gap := 12) -> VBoxContainer:
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", gap)
	return v


static func hbox(gap := 12) -> HBoxContainer:
	var v := HBoxContainer.new()
	v.add_theme_constant_override("separation", gap)
	v.alignment = BoxContainer.ALIGNMENT_CENTER
	return v


static func centred(child: Control, anchor_y := 0.5) -> Control:
	var root := Control.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(child)
	child.set_anchors_preset(Control.PRESET_CENTER)
	child.anchor_top = anchor_y
	child.anchor_bottom = anchor_y
	child.grow_horizontal = Control.GROW_DIRECTION_BOTH
	child.grow_vertical = Control.GROW_DIRECTION_BOTH if anchor_y == 0.5 else (Control.GROW_DIRECTION_BEGIN if anchor_y > 0.5 else Control.GROW_DIRECTION_END)
	return root


## Words placed by hand on a drawing: a real label, made on first use and then updated. Text drawn with
## draw_string can come out as solid blocks after plain shapes. `at` is the middle of the line,
## or its left end when width is 0. Not enlarged by the larger text setting, as the drawing is a fixed size.
static func words(on: Control, key: String, s: String, at: Vector2, width: float, size: int, color: Color, f := "SpecialElite-Regular") -> void:
	var l: Label = on.get_node_or_null(key)
	if not l:
		l = Label.new()
		l.name = key
		l.mouse_filter = Control.MOUSE_FILTER_IGNORE
		l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER if width > 0.0 else HORIZONTAL_ALIGNMENT_LEFT
		l.add_theme_font_override("font", font(f))
		l.add_theme_font_size_override("font_size", size)
		on.add_child(l)
	l.text = s
	l.add_theme_color_override("font_color", color)
	l.size = Vector2(width, 40)
	l.position = at - Vector2(width / 2.0, 20)
