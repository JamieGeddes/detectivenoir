class_name Inspector
extends Control
## Examine a clue: papers lie flat, objects can be turned over to find hidden details.

signal finished

var id := ""
var clue := {}
var found := true
var _pivot: Node3D
var _text: Label
var _btn: Button
var _idle := 0.0


func open(clue_id: String) -> void:
	id = clue_id
	show_data(Story.CLUES[id], id in Game.clues)


func show_data(data: Dictionary, known := true) -> void:
	clue = data
	theme = Kit.theme()
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new()
	bg.color = Color(0.02, 0.025, 0.045, 0.86)
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(bg)
	var row := Kit.hbox(46)
	add_child(Kit.centred(row))
	var image: String = clue.get("image", "")
	if clue.has("model"):
		row.add_child(_viewer(clue.model))
		found = known
	elif image != "":
		var t := TextureRect.new()
		t.texture = load("res://assets/decals/%s.png" % image)
		t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		t.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		var wide: bool = t.texture.get_width() > t.texture.get_height()
		t.custom_minimum_size = Vector2(860, 640) if wide else Vector2(570, 780)
		row.add_child(t)
	var panel := PanelContainer.new()
	panel.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	var col := Kit.vbox(20)
	panel.add_child(col)
	row.add_child(panel)
	col.add_child(Kit.wrap(Kit.label(clue.name, 36, Kit.GOLD, "Limelight-Regular"), 470))
	_text = Kit.wrap(Kit.label(clue.text, 25), 470)
	col.add_child(_text)
	_btn = Kit.button("Make a note", _close, 26)
	col.add_child(_btn)
	if not found:
		_text.text += "\n\nDrag, or use the arrow keys, to turn it over. There may be more to see."
		_btn.disabled = true
		_btn.text = "Keep looking..."
	else:
		if clue.has("detail"):
			_text.text += "\n\n" + clue.detail
		_btn.text = "Make a note" if not known else "Put it down"
		_btn.grab_focus.call_deferred()


func _viewer(model: String) -> Control:
	var c := SubViewportContainer.new()
	c.custom_minimum_size = Vector2(700, 640)
	c.stretch = true
	var v := SubViewport.new()
	v.own_world_3d = true
	v.transparent_bg = true
	v.msaa_3d = Viewport.MSAA_4X
	c.add_child(v)
	var cam := Camera3D.new()
	cam.position.z = 2.0
	cam.fov = 40
	v.add_child(cam)
	for l in [[Vector3(-1.5, 1.8, 2.0), Color(1, 0.86, 0.65), 5.0], [Vector3(2.0, 0.4, 1.0), Color(0.5, 0.65, 1.0), 3.0], [Vector3(0.3, -1.4, 1.5), Color(1, 0.9, 0.8), 1.4]]:
		var o := OmniLight3D.new()
		o.position = l[0]
		o.light_color = l[1]
		o.light_energy = l[2]
		o.omni_range = 7.0
		v.add_child(o)
	var w := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0, 0, 0, 0)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.75, 0.85)
	e.ambient_light_energy = 0.7
	e.tonemap_mode = Environment.TONE_MAPPER_AGX
	w.environment = e
	v.add_child(w)
	_pivot = Node3D.new()
	v.add_child(_pivot)
	var src: Node = load("res://assets/models/items.glb").instantiate()
	var m: MeshInstance3D = src.find_child(model, true, false)
	m.get_parent().remove_child(m)
	m.owner = null
	src.free()
	_pivot.add_child(m)
	Level.dress(_pivot)
	var box := m.get_aabb()
	var s := 1.05 / box.get_longest_axis_size()
	m.scale = Vector3.ONE * s
	m.position = -box.get_center() * s
	_pivot.rotation = Vector3(0.25, -0.35, 0)
	c.gui_input.connect(func(ev: InputEvent):
		if ev is InputEventMouseMotion and ev.button_mask & MOUSE_BUTTON_MASK_LEFT:
			spin(ev.relative * 0.009))
	return c


func spin(d: Vector2) -> void:
	_pivot.global_rotate(Vector3.UP, d.x)
	_pivot.global_rotate(Vector3.RIGHT, d.y)
	_idle = 0.0


func facing() -> float:
	return (_pivot.global_basis.orthonormalized() * (clue.turn as Vector3).normalized()).dot(Vector3.BACK)


func _process(dt: float) -> void:
	if not _pivot:
		return
	var v := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if v != Vector2.ZERO:
		spin(v * dt * 2.4)
	if found:
		return
	_idle += dt
	if facing() > 0.8:
		found = true
		Sfx.play("discover")
		_text.text = clue.text + "\n\n" + clue.detail
		_text.modulate = Color(1.5, 1.3, 0.9)
		create_tween().tween_property(_text, "modulate", Color.WHITE, 1.2)
		_btn.text = "Make a note"
		_btn.disabled = false
		_btn.grab_focus()
	elif _idle > 14.0:
		# Nobody should be stuck here: ease the hidden side into view.
		var target := (_pivot.global_basis.orthonormalized() * (clue.turn as Vector3).normalized())
		var axis := target.cross(Vector3.BACK)
		_pivot.global_rotate(axis.normalized() if axis.length() > 0.05 else Vector3.UP, dt * 0.8)


func _close() -> void:
	if found:
		finished.emit()


func _unhandled_input(e: InputEvent) -> void:
	if e.is_action_pressed("pause") and found:
		get_viewport().set_input_as_handled()
		_close()
