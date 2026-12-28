class_name Main
extends Node3D
## Runs the case: loads locations, handles what the player does, and tells the story.

var ui := UI.new()
var player := Player.new()
var level: Level
var busy := true
var playing := false
var eye := false
var _starting := false
var _cut := Camera3D.new()
var _title_t := 0.0
var _eye_amount := 0.0
var _had_mouse := false ## In a browser: whether the mouse has been captured since play resumed.
var _no_mouse_for := 0.0
var _asking := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(ui)
	add_child(player)
	_cut.near = 0.04
	_cut.fov = 62
	add_child(_cut)
	player.focus_changed.connect(_on_focus)
	Game.clue_added.connect(func(id): ui.toast("New clue:  " + Story.CLUES[id].name))
	Game.changed.connect(func():
		if level:
			level.refresh())
	ui.apply()
	show_title()


func show_title() -> void:
	playing = false
	busy = true
	_starting = false
	player.enabled = false
	player.torch.visible = false
	set_eye(false)
	Story.use("star")
	Game.reset()
	Game.flags["power"] = true
	_load_level("street")
	_cut.make_current()
	ui.title(new_case, continue_case)
	Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
	Sfx.scene("theme", "rain_out", -12.0)
	ui.fade(false)


func new_case(story := "star") -> void:
	if Game.persist and Game.free_slot() == 0:
		return # The title screen asks the player to delete a case first.
	if not _starting: # A double click must not start the case twice.
		_starting = true
		await _begin(story)


func _begin(story: String) -> void:
	Story.use(story)
	Game.reset()
	Game.slot = Game.free_slot()
	await ui.fade(true)
	ui.close()
	Sfx.scene(Story.INFO.music[0], Story.INFO.music[1], Story.INFO.music[2])
	Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
	ui.fade(false, "", 0.1)
	await ui.narrate(Story.INFO.opening)
	await go(Story.INFO.levels[0])


func continue_case(slot: int) -> void:
	if _starting:
		return
	_starting = true
	if Game.load_game(slot):
		await go(Game.level)
	else:
		show_title()


# ---------- locations ----------
func _load_level(id: String) -> void:
	if level:
		level.free()
	level = Level.new()
	add_child(level)
	level.build(id, player)


func go(id: String, from := "") -> void:
	busy = true
	player.enabled = false
	set_eye(false)
	await ui.fade(true, Levels.DATA[id].name)
	ui.close()
	_load_level(id)
	var d: Dictionary = Levels.DATA[id]
	var s: Array = d.spawn.get(from, d.spawn[""])
	player.place(Levels.v(s), s[3])
	player.surface = d.surface
	player.raised = d.get("raised", [])
	player.cam.make_current()
	player.cam.fov = 72
	player.torch.visible = false
	Game.level = id
	playing = true
	Game.set_flag("at:" + id)
	ui.refresh_goal() # A continued case may have nothing new to announce.
	Game.save_game()
	Sfx.scene(d.music, d.amb, d.amb_db)
	await get_tree().create_timer(0.9).timeout
	await ui.fade(false, Levels.DATA[id].name, 0.9)
	resume()
	# Following the trail counts as noticing it: the clue is needed to close the case.
	var trail := id == "backstage" and Game.flag("prints") and not Game.check("clue:footprints")
	if trail:
		Game.add_clue("footprints")
	if not Game.flag("seen:" + id):
		Game.set_flag("seen:" + id)
		ui.subtitle(Story.ARRIVE[id], 6.0)
	elif trail:
		ui.subtitle("Those glowing footprints came through here. That's going in my notebook.", 6.0)
	elif id == Story.INFO.finale[0] and Game.check(Story.INFO.finale[1]) and not Game.flag("solved"):
		ui.subtitle(Story.INFO.finale[2], 6.0)


func resume() -> void:
	busy = false
	_had_mouse = false
	_no_mouse_for = 0.0
	player.enabled = true
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


## Browsers let go of the mouse on Esc, and may not hand it over without a click.
func _watch_mouse(dt: float, captured: bool) -> void:
	if not playing or busy:
		return
	if captured:
		if _asking:
			_asking = false
			ui.prompt("")
			player.target = null # So that whatever is in view is announced again.
		_had_mouse = true
		_no_mouse_for = 0.0
	elif _had_mouse:
		_pause()
	else:
		_no_mouse_for += dt
		if _no_mouse_for > 0.4:
			_asking = true
			ui.notice("Click to look around")


func _pause() -> void:
	hold()
	ui.pause_menu(func():
		ui.close()
		resume(), func():
		Game.save_game()
		await ui.fade(true)
		show_title())


func hold() -> void:
	busy = true
	player.enabled = false
	Input.mouse_mode = Input.MOUSE_MODE_VISIBLE


# ---------- input ----------
func _on_focus(t: Node) -> void:
	ui.prompt(t.get_meta("spot").label if t else "")


func _unhandled_input(e: InputEvent) -> void:
	if not playing:
		return
	if busy:
		if e.is_action_pressed("hint") and ui.modal is Puzzle and not ui.modal.done:
			ui.modal.say("Hunch:  " + _hint())
			Sfx.play("hint", 1.0, -8.0)
		return
	if Game.in_browser() and Input.mouse_mode != Input.MOUSE_MODE_CAPTURED and e is InputEventMouseButton:
		if e.pressed:
			Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
		return
	if e.is_action_pressed("use") or (e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT):
		if player.target:
			use(player.target.get_meta("spot"))
	elif e.is_action_pressed("torch"):
		player.toggle_torch()
	elif e.is_action_pressed("eye"):
		if Game.flag("torch"):
			set_eye(not eye)
	elif e.is_action_pressed("hint"):
		Sfx.play("hint", 1.0, -8.0)
		ui.subtitle("Hunch:  " + _hint(), 7.0)
	elif e.is_action_pressed("book"):
		hold()
		ui.notebook(func():
			ui.close()
			resume())
	elif e.is_action_pressed("pause"):
		_pause()


func _hint() -> String:
	var h := Game.next_hint()
	if h == "HINT_SIGN":
		var sign: GDScript = load("res://scripts/puzzles/sign.gd")
		h = sign.hint(ui.modal.on if ui.modal is Puzzle and ui.modal.get_script() == sign else sign.START)
	elif h == "HINT_PRISMS":
		var prisms: GDScript = load("res://scripts/puzzles/prisms.gd")
		h = prisms.hint(ui.modal.on if ui.modal is Puzzle and ui.modal.get_script() == prisms else prisms.START)
	return h


func set_eye(on: bool) -> void:
	if on != eye:
		Sfx.play("eye", 1.0 if on else 0.8, -8.0)
	eye = on


func _process(dt: float) -> void:
	if Game.in_browser():
		_watch_mouse(dt, Input.mouse_mode == Input.MOUSE_MODE_CAPTURED)
	_eye_amount = move_toward(_eye_amount, 1.0 if eye else 0.0, dt * 3.5)
	if level and Level.glow:
		level.set_eye(_eye_amount)
	if not Game.settings.noir:
		ui.post.set_shader_parameter("noir", _eye_amount)
	if not playing:
		_title_t += dt
		var a := sin(_title_t * 0.07) * 0.5
		_cut.position = Levels.v([5.5 + a * 5.0, -3.2 - a * 0.8, 1.55])
		_cut.look_at(Levels.v([-0.6 + a * 1.5, 7.0, 4.7]))


# ---------- actions ----------
func use(s: Dictionary) -> void:
	if not Game.check(s.get("need", "")):
		Sfx.play("locked", 1.0, -6.0)
		ui.subtitle(s.no)
		return
	var p: PackedStringArray = s.do.split(":", true, 2)
	match p[0]:
		"clue": await inspect(p[1])
		"take": _take(p[1])
		"view": await view(p[1], p[2])
		"say": ui.subtitle(s.do.substr(4))
		"talk": await talk(p[1])
		"puzzle": await puzzle(p[1])
		"cat": stroke_cat()
		"accuse": await accuse()
		"go":
			Sfx.play("door")
			await go(p[1], p[2] if p.size() > 2 else "")


## Pick up something useful that isn't a clue.
func _take(id: String) -> void:
	Sfx.play("pickup")
	Game.set_flag(id)
	if id == "torch":
		_got_torch()


func _got_torch() -> void:
	ui.toast("Torch:  press F")
	ui.toast("Detective's Eye:  press Q")
	ui.subtitle("My torch and magnifying glass. When I look with a detective's eye (Q), clues shine like gold.", 8.0)


func inspect(id: String, then_resume := true) -> void:
	hold()
	Sfx.play("paper" if Story.CLUES[id].get("image", "") != "" else "pickup", 1.0, -4.0)
	var i := Inspector.new()
	ui.open(i)
	i.open(id)
	await i.finished
	ui.close()
	Game.add_clue(id)
	if Story.CLUES[id].has("sound"):
		Sfx.play(Story.CLUES[id].sound, 1.0, -4.0)
	if then_resume:
		resume()
	if Story.AFTER.has(id):
		ui.subtitle(Story.AFTER[id], 6.0)


func view(image: String, text: String) -> void:
	hold()
	Sfx.play("paper", 1.0, -4.0)
	var i := Inspector.new()
	ui.open(i)
	i.show_data({"name": "A closer look", "image": image, "text": text})
	await i.finished
	ui.close()
	resume()


func stroke_cat() -> void:
	Sfx.play("purr", 1.0, -2.0)
	ui.subtitle(Story.CATS[level.id])
	if level.id not in Game.cats:
		Game.cats.append(level.id)
		ui.toast("Biscuit found:  %d of 5" % Game.cats.size())
		Game.save_game()


func _actor_for(key: String) -> Actor:
	for a in level.actors:
		if a.visible and (a.spot.talk == key or (key.begins_with("!") and a.who == key.substr(1))):
			return a
	return null


func talk(key: String) -> void:
	hold()
	var t: Dictionary = Story.TALK[key]
	var a := _actor_for(key)
	player.face(a.face_point() + Vector3(0, -0.17, 0))
	player.zoom(31)
	var d := ui.dialogue(a.who)
	if not Game.flag("met:" + key):
		for l in t.hello:
			await ui.speak(d, a.who, l, a)
		Game.set_flag("met:" + key)
	else:
		d.text.text = "Yes, Detective?"
	while true:
		var ids := []
		var names := []
		for i in t.topics.size():
			if Game.check(t.topics[i][1]):
				ids.append(i)
				names.append(t.topics[i][0] + ("" if Game.flag("asked:%s:%d" % [key, i]) else "  ●"))
		names.append("Goodbye")
		var n := await ui.choose(d, names)
		if n >= ids.size():
			break
		for l in t.topics[ids[n]][2]:
			await ui.speak(d, a.who, l, a)
		Game.set_flag("asked:%s:%d" % [key, ids[n]])
	ui.close()
	player.zoom(72)
	resume()


## Show the scene from a set camera while a puzzle or event plays out.
func cutaway(pos: Array, look: Array) -> void:
	_cut.position = Levels.v(pos)
	_cut.look_at(Levels.v(look))
	_cut.make_current()


func puzzle(id: String) -> void:
	hold()
	var p := Puzzle.make(id)
	if id == "lights":
		cutaway([0.6, -2.6, 3.3], [1.6, 7.2, 1.1])
		level.set_stage(Color.BLACK, false)
		p.live.connect(func(c): level.set_stage(c, false))
	elif id == "piano":
		cutaway([12.05, -0.75, 1.7], [12.1, 1.3, 0.45])
	elif id == "sign":
		cutaway([1.2, -2.2, 2.4], [1.9, 6.1, 3.3])
		p.live.connect(func(st): level.set_star(st, false))
	ui.open(p)
	var ok := [false]
	p.solved.connect(func():
		ok[0] = true
		p.closed.emit())
	await p.closed
	ui.close()
	if ok[0]:
		await _solved(id)
	else:
		level.refresh()
	player.cam.make_current()
	resume()


func _solved(id: String) -> void:
	match id:
		"drawer":
			Game.set_flag("torch")
			_got_torch()
		"wires":
			Game.set_flag("power")
			cutaway([4.6, -4.2, 1.5], [-0.8, 7.0, 6.2])
			ui.subtitle("Let there be light!", 4.0)
			await get_tree().create_timer(4.0).timeout
		"lights":
			Game.set_flag("prints")
			ui.subtitle("There! The thief left a trail.", 4.0)
			await get_tree().create_timer(2.2).timeout
		"suits":
			Sfx.play("creak")
			Game.set_flag("cabinet")
			ui.subtitle("Empty, apart from half a sandwich and a sheet of paper.")
		"safe":
			Sfx.play("creak")
			Game.set_flag("safe")
			await inspect("policy", false)
			await inspect("notice", false)
			ui.toast("Brass key:  opens the roof door")
			ui.subtitle("So that's why. And a brass key, with a tag that says ROOF.", 6.0)
		"sign":
			level._gem_moved = true
			Game.set_flag("sign")
			await get_tree().create_timer(3.0).timeout
			level.lower_gem(true)
			ui.subtitle("Four hundred bulbs, and one that shines blue. Let's bring it down.", 5.0)
			await get_tree().create_timer(3.0).timeout


		"valves":
			Game.set_flag("power")
			Sfx.play("whistle", 1.0, -4.0)
			ui.subtitle("Steam's up! Lights and heat, all the way down the train.", 6.0)
		"luggage":
			Game.set_flag("luggage")
			Sfx.play("clunk")
			ui.subtitle("There. And look what was underneath it all.", 5.0)
		"signal":
			Game.set_flag("signal")
			ui.toast("Code word:  WREN")
			ui.subtitle("WREN. That should open the Professor's briefcase.", 6.0)
		"punches":
			Game.set_flag("punches")
			await inspect("punchlist", false)
		"timeline":
			Game.set_flag("timeline")
			ui.subtitle("The clock was twenty minutes fast. So when it struck eleven, it was only 10.40. Nobody's alibi is safe.", 8.0)
		"piano":
			Game.set_flag("song")
			await inspect("bird", false)
		"jugs":
			Game.set_flag("power")
			Sfx.play("engine", 1.0, -4.0)
			ui.subtitle("It coughs, it splutters, and it's off! We have electricity.", 6.0)
		"prisms":
			Game.set_flag("lamp")
			Sfx.play("power")
			cutaway([-1.2, -2.5, 1.7], [0.3, 0.6, 1.75])
			ui.subtitle("There she shines! Every ship for twenty miles can see that.", 5.0)
			await get_tree().create_timer(4.5).timeout
		"chart":
			Game.set_flag("hatch")
			ui.subtitle("Under the barrel in the bottom of the lighthouse. Let's see if the smugglers told the truth.", 6.0)
		"boots":
			Game.set_flag("boots")
			await inspect("stuffing", false)
		"tide":
			Game.set_flag("tide")
			ui.subtitle("Nobody was standing on that beach at nine o'clock, unless they were a fish. I'd like a look in his coat pockets.", 8.0)
		"ropes":
			Game.set_flag("ropes")
			await inspect("bell", false)


func accuse() -> void:
	hold()
	player.zoom(44)
	var line := func(s: String):
		var d := ui.dialogue("quill")
		await ui.speak(d, "quill", s)
	var ok := await ui.accuse(line)
	Game.save_game()
	if not ok:
		player.zoom(72)
		resume()
		return
	var d := ui.dialogue(Story.ENDING[0][0])
	for l in Story.ENDING:
		var a := _actor_for("!" + l[0])
		if a:
			player.face(a.face_point() + Vector3(0, -0.1, 0), 0.8)
		await ui.speak(d, l[0], l[1], a)
	Game.set_flag("solved")
	Sfx.play("applause")
	await ui.fade(true, "", 1.2)
	ui.results(func():
		show_title())
	ui.fade(false, "", 0.8)
