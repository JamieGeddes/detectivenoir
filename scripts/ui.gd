class_name UI
extends CanvasLayer
## HUD, dialogue, notebook, menus, accusation and ending.

signal advanced
signal picked(i: int)

var hud := Control.new()
var post: ShaderMaterial
var modal: Control
var _back := Callable() ## What Esc, or B on a gamepad, does on the open screen.
var _book := false
var _prompt := Kit.label("", 27)
var _goal := Kit.label("", 23, Kit.CREAM)
var _sub := Kit.label("", 28)
var _dot := Control.new()
var _toasts := Kit.vbox(8)
var _black := ColorRect.new()
var _card := Kit.label("", 58, Kit.GOLD, "Limelight-Regular")
var _sub_id := 0
var _typing := false
var _skip := false


func _ready() -> void:
	layer = 5
	process_mode = Node.PROCESS_MODE_ALWAYS
	var pl := CanvasLayer.new()
	pl.layer = 1
	var r := ColorRect.new()
	r.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	r.mouse_filter = Control.MOUSE_FILTER_IGNORE
	post = ShaderMaterial.new()
	post.shader = load("res://shaders/post.gdshader")
	r.material = post
	pl.add_child(r)
	add_child(pl)
	hud.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	hud.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.theme = Kit.theme()
	add_child(hud)
	_dot.set_anchors_preset(Control.PRESET_CENTER)
	_dot.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_dot.draw.connect(func():
		var on := _prompt.text != ""
		_dot.draw_circle(Vector2.ZERO, 6 if on else 2.5, Color(Kit.GOLD, 0.95) if on else Color(1, 1, 1, 0.55))
		if on:
			_dot.draw_arc(Vector2.ZERO, 14, 0, TAU, 32, Kit.GOLD, 2, true))
	hud.add_child(_dot)
	for l in [_prompt, _sub, _goal, _card]:
		l.add_theme_constant_override("outline_size", 8)
		l.add_theme_color_override("font_outline_color", Color(0.02, 0.02, 0.04, 0.85))
	_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	hud.add_child(Kit.centred(_prompt, 0.6))
	_sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	Kit.wrap(_sub, 1000)
	hud.add_child(Kit.centred(_sub, 0.92))
	_goal.position = Vector2(34, 28)
	hud.add_child(_goal)
	_toasts.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	_toasts.grow_horizontal = Control.GROW_DIRECTION_BEGIN
	_toasts.position = Vector2(-34, 28)
	hud.add_child(_toasts)
	_black.color = Color.BLACK
	_black.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_black.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_black.modulate.a = 0.0
	_black.z_index = 50
	add_child(_black)
	_card.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_black.add_child(Kit.centred(_card))
	Game.changed.connect(refresh_goal)
	refresh_goal()


func refresh_goal() -> void:
	_goal.text = "◆  " + Game.goal() if Game.goal() != "" else ""


func prompt(s: String) -> void:
	_prompt.text = "[E]  " + s if s != "" else ""
	_dot.queue_redraw()


## Like a prompt, but with no key to press.
func notice(s: String) -> void:
	if _prompt.text != s:
		_prompt.text = s
		_dot.queue_redraw()


func subtitle(s: String, secs := 0.0) -> void:
	_sub_id += 1
	var me := _sub_id
	_sub.text = s
	await get_tree().create_timer(secs if secs > 0 else 2.2 + s.length() * 0.055).timeout
	if me == _sub_id:
		_sub.text = ""


func toast(s: String) -> void:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", Kit.box(Color(Kit.INK, 0.92), Kit.GOLD, 1, 5, 14))
	p.add_child(Kit.label(s, 23, Kit.GOLD))
	p.size_flags_horizontal = Control.SIZE_SHRINK_END
	p.modulate.a = 0.0
	_toasts.add_child(p)
	var t := create_tween()
	t.tween_property(p, "modulate:a", 1.0, 0.3)
	t.tween_interval(4.2)
	t.tween_property(p, "modulate:a", 0.0, 0.6)
	t.tween_callback(p.queue_free)


func fade(to_black: bool, card := "", time := 0.6) -> void:
	_card.text = card
	var t := create_tween()
	t.tween_property(_black, "modulate:a", 1.0 if to_black else 0.0, time)
	await t.finished


func open(c: Control) -> void:
	close()
	modal = c
	c.theme = Kit.theme()
	add_child(c)
	hud.visible = false
	_focus_first.call_deferred(c)


## Keyboard and gamepad players need something selected to move from.
func _focus_first(c: Variant) -> void:
	if not is_instance_valid(c) or c != modal:
		return
	var now := get_viewport().gui_get_focus_owner()
	if now and c.is_ancestor_of(now):
		return
	for n: Control in c.find_children("*", "Control", true, false):
		if n.focus_mode == Control.FOCUS_ALL and (n is BaseButton or n is Slider):
			n.grab_focus()
			return


func close() -> void:
	if modal and is_instance_valid(modal):
		modal.queue_free()
	modal = null
	_back = Callable()
	_book = false
	hud.visible = true


func _screen(shade := 0.8) -> Control:
	var c := Control.new()
	c.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new()
	bg.color = Color(0.02, 0.025, 0.045, shade)
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	bg.mouse_filter = Control.MOUSE_FILTER_IGNORE if shade < 0.1 else Control.MOUSE_FILTER_STOP
	c.add_child(bg)
	return c


# ---------- dialogue ----------
func dialogue(who: String) -> Dictionary:
	var c := _screen(0.0)
	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(1080, 250)
	var col := Kit.vbox(12)
	panel.add_child(col)
	var info: Dictionary = Story.SUSPECTS.get(who, {"name": "Detective Quill", "color": Kit.CREAM})
	var nm := Kit.label(info.name, 32, info.color, "Limelight-Regular")
	var tx := Kit.wrap(Kit.label("", 28), 1020)
	tx.custom_minimum_size.y = 84
	var opts := HFlowContainer.new()
	opts.add_theme_constant_override("h_separation", 10)
	opts.add_theme_constant_override("v_separation", 8)
	col.add_child(nm)
	col.add_child(tx)
	col.add_child(opts)
	c.add_child(Kit.centred(panel, 0.965))
	open(c)
	return {"name": nm, "text": tx, "options": opts}


func speak(d: Dictionary, who: String, line: String, actor: Actor = null) -> void:
	var quill := line.begins_with(">") or who == "quill"
	var info: Dictionary = {"name": "Detective Quill", "color": Kit.CREAM, "pitch": 1.1} if quill else Story.SUSPECTS[who]
	d.name.text = info.name
	d.name.add_theme_color_override("font_color", info.color)
	var t: Label = d.text
	t.text = line.trim_prefix(">")
	t.visible_characters = 0
	if actor and not quill:
		actor.talking = true
	_typing = true
	_skip = false
	var i := 0.0
	var last := 0
	while i < t.text.length() and not _skip:
		await get_tree().process_frame
		if not is_instance_valid(t):
			return
		i += get_process_delta_time() * 46.0
		t.visible_characters = int(i)
		if int(i / 3.0) != last:
			last = int(i / 3.0)
			Sfx.blip(info.pitch)
	t.visible_characters = -1
	_typing = false
	if actor:
		actor.talking = false
	await advanced


func choose(d: Dictionary, options: Array) -> int:
	for ch in d.options.get_children():
		ch.queue_free()
	for i in options.size():
		var b := Kit.button(options[i], func(): picked.emit(i), 23)
		d.options.add_child(b)
		if i == 0:
			b.grab_focus.call_deferred()
	var r: int = await picked
	for ch in d.options.get_children():
		ch.queue_free()
	return r


func _input(e: InputEvent) -> void:
	# Handled here, before the focused button can take Tab to mean "next".
	if _back.is_valid() and (e.is_action_pressed("ui_cancel") or e.is_action_pressed("pause") or (_book and e.is_action_pressed("book"))):
		get_viewport().set_input_as_handled()
		_back.call()
		return
	var press: bool = e.is_action_pressed("use") or e.is_action_pressed("ui_accept") or (e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT)
	if press:
		if _typing:
			_skip = true
			get_viewport().set_input_as_handled()
		else:
			advanced.emit()


# ---------- narration on black ----------
func narrate(lines: Array) -> void:
	var c := _screen(1.0)
	var l := Kit.wrap(Kit.label("", 34, Kit.CREAM, "SpecialElite-Regular"), 1000)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	c.add_child(Kit.centred(l))
	c.add_child(Kit.centred(Kit.label("Click or press E to continue", 20, Color(Kit.CREAM, 0.5)), 0.93))
	open(c)
	for s in lines:
		await speak({"name": Kit.label(""), "text": l}, "quill", s)
	close()


# ---------- notebook ----------
func notebook(on_close: Callable) -> void:
	var c := _screen()
	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(1240, 740)
	var col := Kit.vbox(16)
	panel.add_child(col)
	var head := Kit.hbox(18)
	head.alignment = BoxContainer.ALIGNMENT_BEGIN
	head.add_child(Kit.label("Case Notes", 40, Kit.GOLD, "Limelight-Regular"))
	var page := Control.new()
	page.size_flags_vertical = Control.SIZE_EXPAND_FILL
	head.add_child(Kit.button("Clues", func(): _page_clues(page)))
	head.add_child(Kit.button("Suspects", func(): _page_suspects(page)))
	head.add_child(Kit.button("Close", on_close))
	head.add_child(Kit.label("   Biscuit sightings: %d of 5" % Game.cats.size(), 21))
	col.add_child(head)
	col.add_child(Kit.label("Next: " + Game.goal(), 23))
	col.add_child(page)
	c.add_child(Kit.centred(panel))
	open(c)
	_back = on_close
	_book = true
	_page_clues(page)


func _clear(p: Control) -> void:
	for ch in p.get_children():
		ch.queue_free()


func _page_clues(page: Control) -> void:
	_clear(page)
	var row := Kit.hbox(26)
	row.alignment = BoxContainer.ALIGNMENT_BEGIN
	row.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	page.add_child(row)
	var sc := ScrollContainer.new()
	sc.custom_minimum_size = Vector2(390, 0)
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	var list := Kit.vbox(7)
	list.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sc.add_child(list)
	row.add_child(sc)
	var detail := Kit.hbox(24)
	detail.alignment = BoxContainer.ALIGNMENT_BEGIN
	row.add_child(detail)
	if Game.clues.is_empty():
		list.add_child(Kit.wrap(Kit.label("Nothing yet. A good detective looks at everything.", 24), 370))
	for id in Game.clues:
		list.add_child(Kit.button(Story.CLUES[id].name, _clue_detail.bind(detail, id), 22))
	if not Game.clues.is_empty():
		_clue_detail(detail, Game.clues[-1])


func _clue_detail(box: Control, id: String) -> void:
	_clear(box)
	var k: Dictionary = Story.CLUES[id]
	var has_image: bool = k.get("image", "") != ""
	var words := Kit.wrap(Kit.label(k.name + "\n\n" + k.text + ("\n\n" + k.detail if k.has("detail") else ""), 25, Kit.CREAM), 380 if has_image else 700)
	words.size_flags_vertical = Control.SIZE_SHRINK_BEGIN
	box.add_child(words)
	if has_image:
		var t := TextureRect.new()
		t.texture = load("res://assets/decals/%s.png" % k.image)
		t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		t.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		t.custom_minimum_size = Vector2(350, 500)
		box.add_child(t)


func _page_suspects(page: Control) -> void:
	_clear(page)
	var g := GridContainer.new()
	g.columns = 2
	g.add_theme_constant_override("h_separation", 26)
	g.add_theme_constant_override("v_separation", 18)
	page.add_child(g)
	for who in Story.SUSPECTS:
		var s: Dictionary = Story.SUSPECTS[who]
		var v := Kit.vbox(6)
		v.custom_minimum_size = Vector2(560, 250)
		v.add_child(Kit.label(s.name, 28, s.color, "Limelight-Regular"))
		v.add_child(Kit.label(s.role, 20, Color(Kit.CREAM, 0.7)))
		var said := []
		for key in Story.TALK:
			if key.begins_with(who):
				for i in Story.TALK[key].topics.size():
					if Game.flag("asked:%s:%d" % [key, i]):
						said.append("•  " + Story.TALK[key].topics[i][2][0])
		v.add_child(Kit.wrap(Kit.label("\n".join(said.slice(-4)) if said else "Not questioned yet.", 20), 550))
		g.add_child(v)


# ---------- accusation ----------
func accuse(on_line: Callable) -> bool:
	for q in Story.ACCUSE:
		while true:
			var ids: Array = Story.SUSPECTS.keys() if q.kind == "suspect" else Game.clues.filter(func(k): return k not in Story.INFO.not_evidence)
			var c := _screen(0.72)
			var panel := PanelContainer.new()
			var col := Kit.vbox(20)
			panel.add_child(col)
			var h := Kit.wrap(Kit.label(q.q, 36, Kit.GOLD, "Limelight-Regular"), 900)
			h.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
			col.add_child(h)
			var g := GridContainer.new()
			g.columns = 2
			g.add_theme_constant_override("h_separation", 14)
			g.add_theme_constant_override("v_separation", 12)
			for i in ids.size():
				var b := Kit.button(Story.SUSPECTS[ids[i]].name if q.kind == "suspect" else Story.CLUES[ids[i]].name, func(): picked.emit(i), 25)
				b.custom_minimum_size.x = 440
				g.add_child(b)
				if i == 0:
					b.grab_focus.call_deferred()
			col.add_child(g)
			col.add_child(Kit.button("I need to think about it", func(): picked.emit(-1), 20))
			c.add_child(Kit.centred(panel))
			open(c)
			var n: int = await picked
			if n < 0:
				close()
				return false
			var id: String = ids[n]
			if id == q.answer or id in q.get("also", []):
				Sfx.play("success")
				await on_line.call(q.get("right", Story.INFO.named))
				break
			Game.mistakes += 1
			Sfx.play("clunk", 0.8)
			await on_line.call(q.get("wrong", {}).get(id, "Hmm. That's a real clue, but it doesn't answer this question."))
	close()
	return true


# ---------- menus ----------
## on_new is given the name of the case to start, and on_continue the slot number to play.
func title(on_new: Callable, on_continue: Callable) -> void:
	var c := _screen(0.0)
	var col := Kit.vbox(14)
	var a := Kit.label("DETECTIVE QUILL", 96, Kit.GOLD, "Limelight-Regular")
	a.add_theme_constant_override("outline_size", 18)
	a.add_theme_color_override("font_outline_color", Color(0.02, 0.02, 0.05, 0.8))
	a.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	col.add_child(a)
	var b := Kit.label("Mysteries of New Albery", 32)
	b.add_theme_constant_override("outline_size", 10)
	b.add_theme_color_override("font_outline_color", Color(0.02, 0.02, 0.05, 0.8))
	b.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	col.add_child(b)
	c.add_child(Kit.centred(col, 0.13))
	var m := Kit.vbox(12)
	m.custom_minimum_size.x = 360
	var again := func(): title(on_new, on_continue)
	var all := Game.cases()
	if all:
		var latest := Game.latest_case(all)
		m.add_child(Kit.button("Continue the case" if all.size() == 1 else "Continue case %d" % latest, on_continue.bind(latest), 28))
	m.add_child(Kit.button("New case", choose_case.bind(on_new, again) if Game.free_slot() else case_files.bind(on_continue, again, true), 28))
	if all:
		m.add_child(Kit.button("Case files", case_files.bind(on_continue, again), 28))
	m.add_child(Kit.button("Settings", func(): settings(again), 28))
	if not Game.in_browser(): # There, closing the tab does the job.
		m.add_child(Kit.button("Quit", func(): get_tree().quit(), 28))
	c.add_child(Kit.centred(m, 0.94))
	open(c)
	m.get_child(0).grab_focus.call_deferred()


## Which mystery to start.
func choose_case(on_new: Callable, on_back: Callable) -> void:
	var c := _screen(0.6)
	var panel := PanelContainer.new()
	var m := Kit.vbox(14)
	m.custom_minimum_size.x = 860
	panel.add_child(m)
	m.add_child(Kit.label("Choose a mystery", 40, Kit.GOLD, "Limelight-Regular"))
	for id in Story.BOOKS:
		var info: Dictionary = Story.BOOKS[id].INFO
		m.add_child(Kit.button(info.title, on_new.bind(id), 30))
		var l := Kit.wrap(Kit.label(info.blurb, 23), 840)
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		m.add_child(l)
	m.add_child(Kit.button("Back", on_back, 26))
	c.add_child(Kit.centred(panel))
	open(c)
	_back = on_back
	m.get_child(1).grab_focus.call_deferred()


## Every saved case, to play or delete.
func case_files(on_play: Callable, on_back: Callable, full := false) -> void:
	var c := _screen(0.6)
	var panel := PanelContainer.new()
	var m := Kit.vbox(12)
	panel.add_child(m)
	m.add_child(Kit.label("Case files", 40, Kit.GOLD, "Limelight-Regular"))
	if full:
		m.add_child(Kit.label("All %d case files are full. Delete one to start a new case." % Game.MAX_CASES, 25))
	var all := Game.cases()
	var again := func():
		if Game.cases().is_empty():
			on_back.call()
		else:
			case_files(on_play, on_back, full and Game.free_slot() == 0)
	var latest := Game.latest_case(all)
	for n in all:
		var row := Kit.hbox(12)
		var play := Kit.button(case_text(n, all[n]), on_play.bind(n), 25)
		play.alignment = HORIZONTAL_ALIGNMENT_LEFT
		play.custom_minimum_size.x = 1120
		play.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		row.add_child(play)
		row.add_child(Kit.button("Delete", confirm_delete.bind(n, all[n], again), 25))
		m.add_child(row)
		if n == latest:
			play.grab_focus.call_deferred()
	m.add_child(Kit.button("Back", on_back, 26))
	c.add_child(Kit.centred(panel))
	open(c)
	_back = on_back


func case_text(n: int, d: Dictionary) -> String:
	var t := Time.get_datetime_dict_from_unix_time(int(d.saved) + Time.get_time_zone_from_system().bias * 60)
	var month: String = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][t.month - 1]
	var place: String = "Case closed" if d.get("flags", {}).get("solved", false) else Levels.DATA[d.get("level", "office")].name
	var book = Story.BOOKS[d.get("case", "star")]
	return "Case %d:  %s,  %s,  %d of %d clues,  %d %s %02d:%02d" % [n, book.INFO.title, place, d.get("clues", []).size(), book.CLUES.size(), t.day, month, t.hour, t.minute]


func confirm_delete(n: int, d: Dictionary, on_back: Callable) -> void:
	var c := _screen(0.6)
	var panel := PanelContainer.new()
	var m := Kit.vbox(16)
	m.custom_minimum_size.x = 620
	panel.add_child(m)
	m.add_child(Kit.label("Delete case %d?" % n, 40, Kit.GOLD, "Limelight-Regular"))
	m.add_child(Kit.wrap(Kit.label(case_text(n, d) + "\nYou can't get it back.", 25), 620))
	var keep := Kit.button("Keep this case", on_back, 26)
	m.add_child(keep)
	m.add_child(Kit.button("Delete it", func():
		Game.delete_case(n)
		on_back.call(), 26))
	c.add_child(Kit.centred(panel))
	open(c)
	_back = on_back
	keep.grab_focus.call_deferred()


func pause_menu(on_resume: Callable, on_title: Callable) -> void:
	var c := _screen()
	var panel := PanelContainer.new()
	var m := Kit.vbox(14)
	m.custom_minimum_size.x = 620
	panel.add_child(m)
	m.add_child(Kit.label("Paused", 44, Kit.GOLD, "Limelight-Regular"))
	m.add_child(Kit.label("Move: W A S D or arrows      Look: mouse\nUse or talk: E      Run: Shift      Torch: F\nDetective's Eye: Q or right click\nNotebook: Tab      Hint: H", 23))
	m.add_child(Kit.button("Back to the case", on_resume, 26))
	m.add_child(Kit.button("Settings", func(): settings(func(): pause_menu(on_resume, on_title)), 26))
	m.add_child(Kit.button("Save and return to title", on_title, 26))
	c.add_child(Kit.centred(panel))
	open(c)
	_back = on_resume
	m.get_child(2).grab_focus.call_deferred()


func settings(back: Callable) -> void:
	if Game.in_browser(): # Esc leaves full screen without the game being asked.
		Game.settings.fullscreen = DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
	var c := _screen()
	var panel := PanelContainer.new()
	var m := Kit.vbox(14)
	m.custom_minimum_size.x = 640
	panel.add_child(m)
	m.add_child(Kit.label("Settings", 44, Kit.GOLD, "Limelight-Regular"))
	for s in [["Mouse sensitivity", "sensitivity", 0.3, 2.5], ["Volume", "volume", 0.0, 1.0], ["Music", "music", 0.0, 1.0]]:
		var row := Kit.hbox(18)
		var l := Kit.label(s[0], 25)
		l.custom_minimum_size.x = 290
		row.add_child(l)
		var sl := HSlider.new()
		sl.min_value = s[2]
		sl.max_value = s[3]
		sl.step = 0.05
		sl.value = Game.settings[s[1]]
		sl.custom_minimum_size = Vector2(320, 32)
		sl.value_changed.connect(func(v):
			Game.settings[s[1]] = v
			apply())
		row.add_child(sl)
		m.add_child(row)
	for s in [["Black and white film mode", "noir"], ["Larger text", "big_text"], ["Walking camera sway", "bob"], ["Full screen", "fullscreen"]]:
		var cb := CheckButton.new()
		cb.text = s[0]
		Kit.sized(cb, 25)
		cb.button_pressed = Game.settings[s[1]]
		cb.toggled.connect(func(v):
			Game.settings[s[1]] = v
			apply())
		m.add_child(cb)
	var q := OptionButton.new()
	Kit.sized(q, 24)
	for n in ["Graphics: fast", "Graphics: balanced", "Graphics: best"]:
		q.add_item(n)
	q.selected = Game.settings.quality
	q.item_selected.connect(func(i):
		Game.settings.quality = i
		apply())
	m.add_child(q)
	var done := func():
		Game.save_settings()
		back.call()
	m.add_child(Kit.button("Done", done, 26))
	c.add_child(Kit.centred(panel))
	open(c)
	_back = done


func apply() -> void:
	Sfx.apply()
	Kit.rescale(self)
	post.set_shader_parameter("noir", 1.0 if Game.settings.noir else 0.0)
	post.set_shader_parameter("keep_gold", 0.0 if Game.settings.noir else 1.0)
	var vp := get_tree().root
	if Atmosphere.needed():
		vp.msaa_3d = [Viewport.MSAA_DISABLED, Viewport.MSAA_2X, Viewport.MSAA_4X][Game.settings.quality]
		_fit_browser()
		if not vp.size_changed.is_connected(_fit_browser):
			vp.size_changed.connect(_fit_browser)
		get_tree().call_group("atmosphere", "apply_quality")
	else:
		var metal := OS.get_name() == "macOS"
		vp.scaling_3d_mode = Viewport.SCALING_3D_MODE_METALFX_TEMPORAL if metal else Viewport.SCALING_3D_MODE_FSR2
		vp.scaling_3d_scale = [0.5, 0.62, 0.8][Game.settings.quality]
	if DisplayServer.get_name() != "headless":
		var full := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
		if full != Game.settings.fullscreen:
			DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN if Game.settings.fullscreen else DisplayServer.WINDOW_MODE_WINDOWED)


## Draw the 3D view at a set height, however many pixels the screen has. The text stays sharp.
func _fit_browser() -> void:
	var vp := get_tree().root
	vp.scaling_3d_mode = Viewport.SCALING_3D_MODE_BILINEAR
	vp.scaling_3d_scale = clampf([600.0, 864.0, 1200.0][Game.settings.quality] / maxf(vp.size.y, 1.0), 0.25, 1.0)


func results(on_title: Callable) -> void:
	var c := _screen(0.88)
	var col := Kit.vbox(18)
	for l in [["CASE CLOSED", 84, Kit.GOLD, "Limelight-Regular"], [Game.rank(), 46, Kit.CREAM, "Limelight-Regular"], ["Hints used: %d      Wrong guesses: %d      Biscuit sightings: %d of 5" % [Game.hints_used, Game.mistakes, Game.cats.size()], 27, Kit.CREAM, ""], ["You've earned the rank of Honorary Cat Detective!" if Game.cats.size() == 5 else "Biscuit the cat is hiding somewhere in every location. Did you spot them all?", 24, Color(Kit.CREAM, 0.8), ""], [Story.INFO.title + ".  Thank you for playing.", 24, Color(Kit.CREAM, 0.6), ""]]:
		var x := Kit.label(l[0], l[1], l[2], l[3])
		x.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		col.add_child(x)
	var b := Kit.button("Back to the title", on_title, 28)
	col.add_child(b)
	c.add_child(Kit.centred(col))
	open(c)
	b.grab_focus.call_deferred()
