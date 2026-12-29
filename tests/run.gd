extends Node
## Test runner. Args after --: logic | reach LEVEL | play | play2 | play3 | resume3 | resume2 | resume | controls | saves | fps [LEVEL ...]
var fails := 0
var checks := 0

func ok(c: bool, what: String) -> void:
	checks += 1
	if not c:
		fails += 1
		print("  FAIL: ", what)

func _ready() -> void:
	Game.persist = false
	var a := OS.get_cmdline_user_args()
	get_tree().create_timer(240.0 if Game.in_browser() else 55.0, true, false, true).timeout.connect(func():
		print("RESULT %s: TIMED OUT at goal '%s'" % [" ".join(a), Game.goal()])
		OS.kill(OS.get_process_id()))
	match a[0]:
		"logic": logic()
		"reach": await reach(a[1])
		"play": await play()
		"play2": await play2()
		"resume2": await resume2()
		"play3": await play3()
		"resume3": await resume3()
		"resume": await resume()
		"controls": await controls()
		"saves": await saves()
		"fps": await fps(a.slice(1))
	print("RESULT %s: %d checks, %d failed" % [" ".join(a), checks, fails])
	Engine.time_scale = 1.0
	get_tree().quit(1 if fails else 0)

## Frame rate in each location. Only means anything in a window or a browser.
func fps(only: PackedStringArray) -> void:
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	for l in only if only else PackedStringArray(Levels.DATA.keys()):
		Story.use(Story.of_level(l))
		Game.reset()
		for f in ["torch", "power", "lamp"]:
			Game.flags[f] = true
		var t := Time.get_ticks_msec()
		await main.go(l)
		var load_ms := Time.get_ticks_msec() - t
		await get_tree().create_timer(2.5).timeout
		print("PERF %s: %d fps, %d ms to enter" % [l, Engine.get_frames_per_second(), load_ms])

# ---------- logic ----------
func logic() -> void:
	for id in Story.BOOKS:
		Story.use(id)
		ok(Story.INFO.id == id, "case knows its own name: " + id)
		_logic_of_case()
	Story.use("star")
	_puzzles()
	_saving()

## The words and data of the case in use.
func _logic_of_case() -> void:
	var conds := []
	for id in Story.CLUES:
		var c: Dictionary = Story.CLUES[id]
		if c.get("image", "") != "":
			ok(ResourceLoader.exists("res://assets/decals/%s.png" % c.image), "image for " + id)
		if c.has("model"):
			ok(c.has("detail") and c.has("turn"), "turnable clue has a detail: " + id)
	var items: Node = load("res://assets/models/items.glb").instantiate()
	for id in Story.CLUES:
		if Story.CLUES[id].has("model"):
			ok(items.find_child(Story.CLUES[id].model, true, false) != null, "3D model for " + id)
	items.free()
	var cast: Node = load("res://assets/models/%s.glb" % Story.INFO.cast).instantiate()
	for who in Story.SUSPECTS:
		var m := cast.find_child(who + "_mouth", true, false) as MeshInstance3D
		ok(m != null and m.find_blend_shape_by_name("open") == 0, "mouth can open: " + who)
	cast.free()
	var clue_spots := {}
	for l in Story.INFO.levels:
		ok(Story.ARRIVE.has(l), "arrival line for " + l)
		ok(ResourceLoader.exists("res://assets/models/%s.glb" % l), "model for " + l)
		ok(Story.CATS.has(l), "cat line for " + l)
		for s in Levels.DATA[l].spots:
			conds += [s.get("if", ""), s.get("need", "")]
			ok(not s.has("need") or s.has("no"), "locked spot explains itself: " + s.n)
			var p: PackedStringArray = s.do.split(":", true, 2)
			ok(p[0] in ["clue", "view", "say", "talk", "puzzle", "cat", "go", "take"], "known action " + s.do)
			match p[0]:
				"clue":
					ok(Story.CLUES.has(p[1]), "clue exists: " + p[1])
					clue_spots[p[1]] = true
				"view": ok(ResourceLoader.exists("res://assets/decals/%s.png" % p[1]), "view image " + p[1])
				"puzzle": ok(ResourceLoader.exists("res://scripts/puzzles/%s.gd" % p[1]), "puzzle " + p[1])
				"go":
					ok(Levels.DATA.has(p[1]), "exit leads somewhere: " + p[1])
					ok(p.size() < 3 or Levels.DATA[p[1]].spawn.has(p[2]), "arrival point exists: " + s.do)
		for a in Levels.DATA[l].get("actors", []):
			conds.append(a.get("if", ""))
			ok(a.talk == "" or Story.TALK.has(a.talk), "dialogue " + a.talk)
	for k in Story.TALK:
		for t in Story.TALK[k].topics:
			conds.append(t[1])
			ok(t[2].size() > 0, "topic has lines: " + t[0])
	for c in conds:
		for part in c.split(" & "):
			var k: String = part.trim_prefix("!")
			if k.begins_with("clue:"):
				ok(Story.CLUES.has(k.substr(5)), "condition refers to a real clue: " + c)
	for id in Story.CLUES:
		ok(clue_spots.has(id) or id in ["policy", "notice", "punchlist", "bird", "stuffing", "bell"], "clue can be found: " + id)
	for s in Story.STEPS:
		ok(s.hints.size() > 0, "goal has a hint: " + s.goal)
	for k in Story.AFTER:
		ok(Story.CLUES.has(k), "afterthought belongs to a clue: " + k)
	for q in Story.ACCUSE:
		for other in q.get("also", []):
			ok(Story.CLUES.has(other), "other accepted answer exists: " + other)
		ok(q.answer not in Story.INFO.not_evidence, "answer is offered: " + str(q.answer))
		ok(q.answer in (Story.SUSPECTS if q.kind == "suspect" else Story.CLUES), "accusation answer exists")
		if q.kind == "suspect":
			for who in Story.SUSPECTS:
				ok(who == q.answer or q.wrong.has(who), "wrong guess is explained: %s, %s" % [q.q, who])
	print("  %s: %d clues, %d goals" % [Story.INFO.title, Story.CLUES.size(), Story.STEPS.size()])

func _puzzles() -> void:
	var drawn: Font = load("res://assets/fonts/Symbols.ttf")
	for c in "◆●▲▼◀▶":
		ok(drawn.has_char(c.unicode_at(0)), "our own font has " + c)
	# Puzzles
	var sign = load("res://scripts/puzzles/sign.gd")
	for m in 32:
		var st := []
		for i in 5:
			st.append(bool(m & (1 << i)))
		var r: Array = st
		for i in sign.solve(st):
			r = sign.flip(r, i)
		ok(not r.has(false), "star sign solvable from state %d" % m)
	ok(sign.solve(sign.START).size() in [2, 3, 4], "star sign start is neither trivial nor long: %s" % str(sign.solve(sign.START)))
	print("  sign hint: ", sign.hint(sign.START))
	var w: Puzzle = Puzzle.make("wires")
	add_child(w)
	ok(not w.powered.has("bulb"), "fuse box starts unsolved")
	w.tiles = w.SOLVED.duplicate(true)
	w.flow()
	ok(w.powered.has("bulb"), "fuse box solution works")
	w.free()
	var valves = load("res://scripts/puzzles/valves.gd")
	var fits := 0
	for n in 125:
		if valves.levels([n % 5, n / 5 % 5, n / 25]) == [5, 5, 5]:
			fits += 1
	ok(fits == 1 and valves.levels(valves.ANSWER) == [5, 5, 5], "steam wheels have one answer")
	var punches = load("res://scripts/puzzles/punches.gd")
	fits = 0
	for n in 256: # Detective, Professor, Clara, Lady Blythe: 0 star, 1 heart, 2 moon, 3 bell.
		var a := [n % 4, n / 4 % 4, n / 16 % 4, n / 64]
		if range(4).all(func(k): return a.count(k) == 1) and a[0] == 0 and a[1] not in [1, 2] and a[2] != 3 and a[3] != 1:
			fits += 1
			ok(a == punches.ANSWER, "Mr Pike's notes lead to the answer")
	ok(fits == 1, "Mr Pike's notes fit only one answer: %d" % fits)
	var sig = load("res://scripts/puzzles/signal.gd")
	for l in sig.ANSWER:
		ok(sig.CODE.has(l), "signal letter is on the chart: " + l)
	ok(sig.CODE.values().all(func(c): return sig.CODE.values().count(c) == 1), "no two signals look alike")
	var piano = load("res://scripts/puzzles/piano.gd")
	ok(not piano.TUNE.any(func(k): return k in piano.DEAD), "the tune avoids the dead keys")
	var time = load("res://scripts/puzzles/timeline.gd")
	ok(time.BY_CLOCK[1][0] - time.TRUE_TIME[1][0] == time.FAST, "the bumps line up at the right answer")
	_island_puzzles()

func _island_puzzles() -> void:
	var prisms = load("res://scripts/puzzles/prisms.gd")
	ok(prisms.trace(prisms.SOLVED).out and not prisms.trace(prisms.START).out, "the lens starts crooked and can be set straight")
	var fits := 0
	for n in 1 << prisms.AT.size():
		var st: Array = range(prisms.AT.size()).map(func(i): return n >> i & 1)
		if prisms.trace(st).out and prisms.trace(st).lit.size() == prisms.AT.size():
			fits += 1
	ok(fits == 1, "one setting uses every prism: %d" % fits)
	var chart = load("res://scripts/puzzles/chart.gd")
	var spot: Vector2i = chart.WELL
	for leg in chart.RHYME: # South is at the top of this chart.
		spot += Vector2i(-leg[2], leg[1])
		ok(Rect2i(0, 0, chart.COLS, chart.ROWS).has_point(spot), "the rhyme stays on the chart")
	ok(spot == chart.answer(), "the rhyme leads to the answer")
	var boots = load("res://scripts/puzzles/boots.gd")
	var same: Array = range(boots.PAIRS.size()).filter(func(i): return boots.PAIRS[i].slice(1) == boots.PRINT)
	ok(same == [boots.ANSWER], "one pair of boots matches the print")
	var tide = load("res://scripts/puzzles/tide.gd")
	ok(tide.tide_at(tide.HOUR) > tide.SAND, "the beach is under water at the hour in question")
	ok(tide.tide_at(tide.HOUR) in tide.heights(), "and the sea can be set to that height")
	var drawn := true
	for h in range(5, 48): # Tenths of a metre, with the waves at different moments.
		for t in 10:
			drawn = drawn and not Geometry2D.triangulate_polygon(tide.sea(tide.surface(250.0 - h * 4.2, t * 0.35))).is_empty()
	ok(drawn, "the sea can be drawn at every height")
	var ropes = load("res://scripts/puzzles/ropes.gd")
	for k in ropes.PATHS[0].size():
		var cols: Array = ropes.PATHS.map(func(q): return q[k])
		ok(range(4).all(func(c): return c in cols), "no two ropes share a place, row %d" % k)
	ok(ropes.THINGS[ropes.PATHS[ropes.ANSWER][-1]] == "sack", "the right rope ends at the sack")
	# Every state of the two cans that can be reached, and whether 4 litres is among them.
	var seen := {[0, 0]: 0}
	var todo := [[0, 0]]
	while todo:
		var c: Array = todo.pop_front()
		for n in [[5, c[1]], [c[0], 3], [0, c[1]], [c[0], 0], [c[0] - mini(c[0], 3 - c[1]), c[1] + mini(c[0], 3 - c[1])], [c[0] + mini(c[1], 5 - c[0]), c[1] - mini(c[1], 5 - c[0])]]:
			if not seen.has(n):
				seen[n] = seen[c] + 1
				todo.append(n)
	ok(seen.get([4, 0], 99) in range(5, 9) or seen.get([4, 3], 99) in range(5, 9), "4 litres can be measured, but not at once")

func _saving() -> void:
	Game.reset()
	Game.add_clue("telegram")
	ok(Game.step_index() == 1, "reading the telegram moves the case on")
	for i in 5:
		Game.next_hint()
	ok(Game.hints_used == 3, "repeated hints are only counted once each")
	var saved := JSON.stringify({"flags": Game.flags, "clues": Game.clues})
	ok(JSON.parse_string(saved).clues == ["telegram"], "case survives a save")
	Game.reset()
	ok(not Game.check("clue:telegram & torch"), "joined condition: neither")
	Game.flags["torch"] = true
	ok(not Game.check("clue:telegram & torch"), "joined condition: only one")
	Game.clues = ["telegram"]
	ok(Game.check("clue:telegram & torch"), "joined condition: both")
	# Saves from before these steps were compulsory.
	Game.restore({"flags": {"torch": true, "at:street": true}, "clues": ["watch"], "level": "street"})
	ok(Game.check("clue:telegram"), "old save past the office gets the telegram")
	Game.restore({"flags": {"at:theatre": true}, "clues": ["gem"], "level": "rooftop"})
	ok(Game.flag("met:finch"), "old save with the gem is not sent to speak to Finch")
	Game.restore({"flags": {}, "clues": [], "level": "office"})
	ok(Game.clues.is_empty() and Game.flags.is_empty(), "a fresh save is left alone")
	# Two mysteries: each save remembers its own.
	Story.use("nightingale")
	Game.reset()
	ok(Game.level == "sleeper", "the second mystery starts on the train")
	Game.add_clue("snow")
	Game.flags["safe"] = true
	var train := _saved()
	ok(Game.restore({"flags": {}, "clues": ["watch"], "level": "street"}) and Story.INFO.id == "star" and Game.clues == ["watch"], "a save with no mystery named is the first one")
	ok(Game.restore(train) and Story.INFO.id == "nightingale" and Game.clues == ["snow"], "a train save goes back to the train, without the theatre's clues")
	ok(not Game.restore({"case": "star", "level": "cab"}), "a save in the wrong mystery's location is refused")
	Story.use("star")

# ---------- can the player get to everything? ----------
func reach(id: String) -> void:
	Story.use(Story.of_level(id))
	Game.reset()
	for f in ["torch", "power"]:
		Game.flags[f] = true
	var stages := [["torch", "power"], ["prints", "cabinet", "clue:case", "luggage", "lamp", "hatch", "clue:tidetable"], ["safe", "sign", "clue:clock", "at:cave"]]
	var dummy := Node3D.new()
	add_child(dummy)
	var lv := Level.new()
	add_child(lv)
	lv.build(id, dummy)
	for i in 4:
		await get_tree().physics_frame
	var space := get_viewport().world_3d.direct_space_state
	var cap := CapsuleShape3D.new()
	cap.radius = 0.3
	cap.height = 1.3
	var start := Levels.v(Levels.DATA[id].spawn[""])
	var STEP := 0.25
	var seen := {}
	var todo := [Vector2i.ZERO]
	var parent := {}
	seen[Vector2i.ZERO] = _floor(space, start + Vector3.UP * 0.5)
	while todo:
		var c: Vector2i = todo.pop_front()
		for d in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]:
			var n: Vector2i = c + d
			if seen.has(n) or absi(n.x) > 130 or absi(n.y) > 130:
				continue
			var p := Vector3(start.x + n.x * STEP, seen[c] + 0.45, start.z + n.y * STEP)
			var y := _floor(space, p)
			if y == INF or absf(y - seen[c]) > 0.36:
				continue
			var q := PhysicsShapeQueryParameters3D.new()
			q.shape = cap
			q.collision_mask = 1 | 8
			q.transform.origin = Vector3(p.x, y + 1.02, p.z)
			if space.intersect_shape(q, 1).is_empty():
				seen[n] = y
				parent[n] = c
				todo.append(n)
	print("  %s: %.0f square metres walkable" % [id, seen.size() * STEP * STEP])
	ok(seen.size() > 60, "room to walk about")
	for from in Levels.DATA[id].spawn:
		var s := Levels.v(Levels.DATA[id].spawn[from])
		var k := Vector2i(roundi((s.x - start.x) / STEP), roundi((s.z - start.z) / STEP))
		ok(seen.has(k), "arrival point '%s' connects to the rest of the level" % from)
	var bodies := {}
	for s in lv.data.spots:
		bodies[s.n + " " + s.do] = s.body
	for a in lv.actors:
		bodies["actor " + a.who + str(a.position.round())] = a.collider()
	# Every spot is tested in at least one state in which it is switched on.
	var hit := {}
	for stage in stages:
		for f in stage:
			if f.begins_with("clue:"):
				Game.clues.append(f.substr(5))
			else:
				Game.flags[f] = true
		await _sweep(lv, space, seen, start, STEP, bodies, hit)
	for f in stages[0] + stages[1] + stages[2]:
		Game.flags.erase(f)
	Game.clues = []
	await _sweep(lv, space, seen, start, STEP, bodies, hit)
	Game.clues = ["gem", "case", "bird", "bell"]
	await _sweep(lv, space, seen, start, STEP, bodies, hit)
	for n in bodies:
		ok(hit.has(n), "%s can be reached and seen" % n)
	Game.clues = []
	lv.refresh()
	await _walk(id, start, STEP, seen, parent, hit)

## Walk the real player, with real physics, from the entrance to every spot.
func _walk(id: String, start: Vector3, step: float, seen: Dictionary, parent: Dictionary, hit: Dictionary) -> void:
	Engine.physics_ticks_per_second = 600
	Engine.max_physics_steps_per_frame = 60
	Engine.time_scale = 10.0
	var pl := Player.new()
	add_child(pl)
	var goals := {}
	for n in hit:
		goals[n] = hit[n]
	for from in Levels.DATA[id].spawn:
		var s := Levels.v(Levels.DATA[id].spawn[from])
		goals["arrival point '%s'" % from] = Vector2i(roundi((s.x - start.x) / step), roundi((s.z - start.z) / step))
	for n in goals:
		var path := []
		var c: Vector2i = goals[n]
		while c != Vector2i.ZERO:
			path.push_front(c)
			c = parent[c]
		pl.place(start + Vector3.UP * 0.05, 0)
		pl.enabled = true
		var stuck := 0
		for w in path:
			var to := Vector3(start.x + w.x * step, 0, start.z + w.y * step)
			stuck = 0
			while stuck < 90:
				var d := to - Vector3(pl.global_position.x, 0, pl.global_position.z)
				if d.length() < 0.16:
					break
				pl.rotation.y = atan2(-d.x, -d.z)
				Input.action_press("fwd")
				stuck += 1
				await get_tree().physics_frame
			if stuck >= 90:
				ok(false, "player can walk to %s (stuck near x %.1f, y %.1f)" % [n, pl.global_position.x, -pl.global_position.z])
				break
		Input.action_release("fwd")
		if stuck < 90:
			ok(true, "")
	pl.enabled = false

func _sweep(lv: Level, space: PhysicsDirectSpaceState3D, seen: Dictionary, start: Vector3, step: float, bodies: Dictionary, hit: Dictionary) -> void:
	lv.refresh()
	await get_tree().physics_frame
	await get_tree().physics_frame
	for n in bodies:
		if hit.has(n) or bodies[n].collision_layer == 0:
			continue
		var cs: CollisionShape3D = bodies[n].find_children("*", "CollisionShape3D", true, false)[0]
		var t := cs.global_position
		for c in seen:
			var eye := Vector3(start.x + c.x * step, seen[c] + 1.62, start.z + c.y * step)
			if eye.distance_to(t) > Player.REACH + 0.2:
				continue
			var q := PhysicsRayQueryParameters3D.create(eye, eye + (t - eye).normalized() * Player.REACH, 3)
			var r := space.intersect_ray(q)
			if r and r.collider == bodies[n]:
				hit[n] = c
				break

func _floor(space: PhysicsDirectSpaceState3D, p: Vector3) -> float:
	var r := space.intersect_ray(PhysicsRayQueryParameters3D.create(p, p + Vector3.DOWN * 1.2, 1))
	return r.position.y if r else INF

# ---------- a bot plays the whole case ----------
var main: Main
func play() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	main.new_case()
	_helper()
	await until(func(): return not main.busy and main.level and main.level.id == "office")
	await do("P_exit_door", false)
	ok(main.level.id == "office", "door stays shut until you have the torch")
	await do("P_telegram"); await do("P_newspaper"); await do("P_drawer"); await do("P_cat"); await do("P_exit_door")
	ok(main.level.id == "street", "reached the street")
	await do("P_front_door", false)
	ok(main.level.id == "street", "theatre is locked without power")
	await do("dot"); await do("P_fusebox"); await do("P_timer"); await do("P_watch"); await do("P_cat"); await do("P_front_door")
	ok(main.level.id == "theatre", "reached the theatre")
	await do("finch"); await do("P_case"); await do("P_lightplot"); await do("P_lightdesk"); await do("P_cat")
	ok(not Game.check("clue:footprints"), "footprints not noted before leaving the stage")
	await do("P_backstage_door")
	ok(main.level.id == "backstage", "reached backstage")
	await until(func(): return not main.busy)
	ok(Game.check("clue:footprints"), "following the trail records the footprints")
	await do("P_theatre_door"); await do("P_print"); await do("P_backstage_door")
	ok(main.level.id == "backstage" and Game.clues.count("footprints") == 1, "examining them as well does no harm")
	await do("P_roof_door", false)
	ok(main.level.id == "backstage", "roof is locked without the key")
	await do("zoltan"); await do("P_poster_zoltan"); await do("P_cabinet_door"); await do("P_callsheet"); await do("vivienne"); await do("P_vivkey"); await do("P_clocks"); await do("P_safenote"); await do("P_safe"); await do("P_cat"); await do("P_roof_door")
	ok(main.level.id == "rooftop", "reached the roof")
	await do("P_signpanel"); await do("P_gemlamp"); await do("P_cat"); await do("P_down_door"); await do("P_theatre_door")
	ok(main.level.id == "theatre", "back to the stage")
	ok(Game.step_index() == Story.STEPS.size() - 1, "only the accusation is left, but goal is: " + Game.goal())
	await do("finch")
	await until(func(): return Game.flag("solved"))
	ok(Game.flag("solved"), "case solved")
	ok(Game.cats.size() == 5, "all five cats found")
	ok(Game.clues.size() == Story.CLUES.size(), "all clues collected: %d" % Game.clues.size())
	ok(Game.mistakes == 1, "one deliberate wrong guess was counted")

## The second mystery, from the first line to the last.
func play2() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	main.new_case("nightingale")
	_helper()
	await until(func(): return not main.busy and main.level and main.level.id == "sleeper")
	await do("P_dining_door", false)
	ok(main.level.id == "sleeper", "door waits for the torch and Mr Pike")
	await do("P_suitcase"); await do("P_ownticket"); await do("P_cat"); await do("P_musicbook"); await do("P_photo"); await do("pike")
	await do("P_briefcase", false); await do("P_catalogue", false); await do("P_clipboard", false)
	ok(not Game.check("clue:score") and not Game.check("clue:catalogue") and not Game.flag("punches"), "nothing is given away early")
	await do("P_dining_door")
	ok(main.level.id == "dining", "reached the dining car")
	await do("P_side_door", false); await do("P_van_door", false); await do("P_piano", false)
	ok(main.level.id == "dining" and not Game.flag("song"), "side door, van and piano all wait their turn")
	await do("professor"); await do("clara"); await do("blythe"); await do("P_cat"); await do("P_side_door")
	ok(main.level.id == "trackside", "reached the snow")
	await do("P_lantern", false); await do("P_tracks"); await do("P_cat"); await do("P_plate"); await do("P_ladder")
	ok(main.level.id == "cab", "reached the engine")
	await do("P_valves"); await do("P_log"); await do("P_note"); await do("P_cat"); await do("P_ladder"); await do("P_side_door"); await do("P_van_door")
	ok(main.level.id == "van", "reached the luggage van")
	await do("P_fallen"); await do("P_case"); await do("P_ticket"); await do("P_recorder"); await do("P_routemap"); await do("P_cat"); await do("P_dining_door")
	await do("P_clock"); await do("P_clock")
	ok(Game.flag("timeline"), "the clock and the log are compared")
	await do("P_side_door"); await do("P_lantern"); await do("P_side_door"); await do("P_sleeper_door")
	await do("P_briefcase"); await do("P_clipboard"); await do("pike"); await do("P_catalogue"); await do("P_dining_door"); await do("P_piano")
	ok(Game.step_index() == Story.STEPS.size() - 1, "only the accusation is left, but goal is: " + Game.goal())
	await do("blythe")
	await until(func(): return Game.flag("solved"))
	ok(Game.cats.size() == 5, "all five cats found")
	ok(Game.clues.size() == Story.CLUES.size(), "all clues collected: %d" % Game.clues.size())
	ok(Game.mistakes == 1, "one deliberate wrong guess was counted")

## Stopping part way through the second mystery, at the awkward moments.
func resume2() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	_helper()
	Story.use("nightingale")
	Game.reset()
	await main.go("sleeper")
	Game.flags["met:pike"] = true
	Game.flags["torch"] = true
	var saved := _saved()
	main.show_title()
	ok(Story.INFO.id == "star", "the title screen goes back to the theatre")
	ok(Game.restore(saved), "train save loads")
	await main.go(Game.level)
	ok(main.level.id == "sleeper" and main.ui._goal.text.ends_with(Game.goal()), "continued on the train with the right goal")
	# Close the game between a puzzle being solved and its clue being read.
	Game.clues = ["ticket"]
	Game.flags["punches"] = true
	Game.restore(_saved())
	ok(Game.check("clue:punchlist"), "the punch list is not lost")
	Game.flags["song"] = true
	Game.restore(_saved())
	ok(Game.check("clue:bird"), "the bird is not lost")

## The third mystery, from the first line to the last.
func play3() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	main.new_case("gullrock")
	_helper()
	await until(func(): return not main.busy and main.level and main.level.id == "cottage")
	await do("P_front_door_c", false)
	ok(main.level.id == "cottage", "door waits for the torch and Ottoline")
	await do("P_coat"); await do("ottoline"); await do("tull"); await do("P_cat")
	await do("P_tullcoat", false); await do("P_bootrack", false); await do("P_chart", false); await do("P_birdbook", false); await do("P_binoculars", false)
	ok(Game.clues.is_empty() and not Game.flag("hatch") and not Game.flag("boots"), "nothing is given away early")
	await do("P_front_door_c")
	ok(main.level.id == "shore", "reached the shore")
	await do("P_tower_door", false); await do("P_gramophone", false)
	ok(main.level.id == "shore" and Game.clues.is_empty(), "lighthouse and rocks wait their turn")
	await do("captain"); await do("P_bill"); await do("P_cat"); await do("P_tower_door")
	ok(main.level.id == "tower", "reached the lighthouse")
	await do("P_stairs", false)
	await do("P_hook"); await do("P_tap"); await do("P_generator"); await do("P_cat"); await do("P_barrel"); await do("P_stairs")
	ok(main.level.id == "lamproom", "reached the lamp room")
	await do("P_lens", false)
	ok(not Game.flag("lamp"), "the lens waits for its keeper")
	await do("hester"); await do("P_lens"); await do("P_radiolog"); await do("P_boardletter"); await do("P_cat"); await do("P_down")
	await do("P_exit_door_t"); await do("P_gramophone"); await do("P_cottage_door")
	await do("ottoline"); await do("P_chart")
	ok(Game.flag("hatch"), "the rhyme is followed")
	await do("P_front_door_c"); await do("P_tower_door"); await do("P_hatch")
	ok(main.level.id == "cave", "reached the cave")
	await do("P_ropes", false); await do("P_bootprint"); await do("P_cat"); await do("P_up_cottage")
	ok(main.level.id == "cottage", "the short cut works")
	await do("P_bootrack"); await do("P_birdbook"); await do("P_binoculars"); await do("tull")
	await do("P_front_door_c"); await do("P_tideboard"); await do("P_tideboard")
	ok(Game.flag("tide"), "the story is tested against the tide")
	await do("P_cottage_door"); await do("P_tullcoat"); await do("P_logdoor")
	ok(main.level.id == "cave", "the log store leads back down")
	await do("P_ropes")
	ok(Game.step_index() == Story.STEPS.size() - 1, "only the accusation is left, but goal is: " + Game.goal())
	await do("P_up_cottage"); await do("hester")
	await until(func(): return Game.flag("solved"))
	ok(Game.cats.size() == 5, "all five cats found")
	ok(Game.clues.size() == Story.CLUES.size(), "all clues collected: %d" % Game.clues.size())
	ok(Game.mistakes == 1, "one deliberate wrong guess was counted")

## Stopping part way through the third mystery, at the awkward moments.
func resume3() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	_helper()
	Story.use("gullrock")
	Game.reset()
	await main.go("shore")
	for f in ["torch", "met:ottoline", "met:captain", "power", "met:hester", "lamp"]:
		Game.flags[f] = true
	var saved := _saved()
	main.show_title()
	ok(Game.restore(saved) and Story.INFO.id == "gullrock", "island save loads")
	await main.go(Game.level)
	ok(main.level.id == "shore" and main.ui._goal.text.ends_with(Game.goal()), "continued on the island with the right goal")
	var glow = main.level.find_child("N_lensglow", true, false)
	ok(glow != null and glow.visible, "the lighthouse is still lit")
	for p in [["boots", "stuffing"], ["ropes", "bell"]]: # Closed between a puzzle and its clue.
		Game.flags[p[0]] = true
		Game.restore(_saved())
		ok(Game.check("clue:" + p[1]), "clue is not lost: " + p[1])
	await main.go("cottage")
	ok(main.level.actors.filter(func(a): return a.visible).size() == 4, "everyone gathers in the cottage for the ending")
	await main.go("cave")
	ok(main.player.underfoot() == "sand", "footsteps in the cave sound like sand")

## Out-of-order play, and picking a case up again part way through.
func resume() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	_helper()
	Game.reset()
	await main.go("office")
	await do("P_drawer")
	await do("P_exit_door", false)
	ok(main.level.id == "office", "door stays shut until the telegram is read")
	await do("P_telegram"); await do("P_exit_door")
	ok(main.level.id == "street", "door opens with telegram and torch")
	# Continue from the title screen: the goal on screen must match the case.
	var saved := _saved()
	main.show_title()
	main.ui.refresh_goal()
	ok(Game.restore(saved), "save loads")
	await main.go(Game.level)
	ok(Game.goal() != "" and main.ui._goal.text.ends_with(Game.goal()), "continued case shows the right goal: " + main.ui._goal.text)
	Game.set_flag("power")
	await main.go("theatre")
	await do("P_case", false)
	ok(not Game.check("clue:case"), "case waits until Finch has been met")
	await do("finch"); await do("P_case")
	ok(Game.check("clue:case"), "case can be examined after meeting Finch")
	# Boards on the stage, carpet in the stalls and on the steps up.
	for p in [[[0, -4, 0.02], "carpet"], [[6.2, 3.1, 0.55], "carpet"], [[0, 5.0, 1.02], "wood"]]:
		main.player.place(Levels.v(p[0]), 0)
		ok(main.player.underfoot() == p[1], "footsteps at %s sound like %s" % p)
	# Close the game the moment the safe opens, before its papers are read.
	Game.set_flag("prints")
	await main.go("backstage")
	var at_safe := [{}]
	var grab := func():
		if Game.flag("safe") and at_safe[0].is_empty():
			at_safe[0] = _saved()
	Game.changed.connect(grab)
	await do("P_safe")
	Game.changed.disconnect(grab)
	ok(at_safe[0].get("clues", ["policy"]).count("policy") == 0, "saved before the papers were read")
	Game.restore(at_safe[0])
	ok(Game.check("clue:policy & clue:notice"), "papers from the safe are not lost")

## Real key and gamepad presses in the menus.
func controls() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	var owner_of := func(): return get_viewport().gui_get_focus_owner()
	# Double click on "New case".
	main.ui.child_entered_tree.connect(func(c): if c.find_children("*", "Label", true, false).any(func(l): return l.text.begins_with("Click or press E")): _intros += 1)
	main.new_case()
	main.new_case()
	_helper()
	await until(func(): return not main.busy)
	await frames(200)
	ok(_intros == 1, "a double click starts the case once, not %d times" % _intros)
	main.ui.close()
	# Gamepad in the settings.
	var closed := [0]
	main.hold()
	main.ui.settings(func(): closed[0] += 1)
	await frames(3)
	var first = owner_of.call()
	ok(first is HSlider, "settings open with something selected")
	await press(JOY_BUTTON_DPAD_DOWN, true)
	ok(owner_of.call() != null and owner_of.call() != first, "gamepad moves through the settings")
	await press(JOY_BUTTON_B, true)
	ok(closed[0] == 1, "B leaves the settings")
	main.ui.close()
	main.resume()
	# Notebook.
	await press(KEY_TAB)
	ok(main.busy and owner_of.call() is Button, "notebook opens with something selected")
	await press(KEY_TAB)
	ok(not main.busy, "Tab closes the notebook while a button is selected")
	await press(JOY_BUTTON_BACK, true)
	ok(main.busy, "notebook opens from the gamepad")
	await press(KEY_ESCAPE)
	ok(not main.busy and main.ui.modal == null, "Esc closes the notebook")
	# Pause menu, and settings inside it.
	await press(KEY_ESCAPE)
	ok(main.busy, "Esc pauses")
	await press(KEY_ESCAPE)
	ok(not main.busy, "Esc again carries on")
	await press(KEY_ESCAPE)
	for b in main.ui.modal.find_children("*", "Button", true, false):
		if b.text == "Settings":
			b.pressed.emit()
	await frames(3)
	await press(KEY_ESCAPE)
	ok(main.busy and main.ui.modal.find_children("*", "Button", true, false).any(func(b): return b.text == "Back to the case"), "Esc in the settings goes back to the pause menu")
	await press(KEY_ESCAPE)
	ok(not main.busy, "and Esc again carries on")
	await press(JOY_BUTTON_START, true)
	ok(main.busy, "Start pauses")
	await press(JOY_BUTTON_A, true)
	ok(not main.busy, "A presses the selected button")
	# In a browser, Esc frees the mouse without the game seeing the key.
	if not Game.in_browser(): # There, the real mouse would interfere.
		main._watch_mouse(1.0, false)
		ok(not main.busy and main.ui._prompt.text.begins_with("Click"), "asks for a click when the browser keeps the mouse")
		main._watch_mouse(0.1, true)
		ok(main.ui._prompt.text == "", "and stops asking once it has it")
		main._watch_mouse(0.1, false)
		ok(main.busy and main.ui.modal != null, "losing the mouse pauses the game")
		main._watch_mouse(1.0, false)
		await press(KEY_ESCAPE)
		ok(not main.busy, "and it can be resumed")
	# Larger text reaches text that is already on screen, and goes back.
	var size := func(): return main.ui._sub.get_theme_font_size("font_size")
	Game.settings.big_text = false
	main.ui.apply()
	var small: int = size.call()
	Game.settings.big_text = true
	main.ui.apply()
	ok(size.call() > small, "larger text resizes subtitles at once")
	Game.settings.big_text = false
	main.ui.apply()
	ok(size.call() == small, "and back again")
	# Detective's Eye and torch are off on the title screen.
	Game.set_flag("torch")
	main.set_eye(true)
	main.player.torch.visible = true
	main.show_title()
	ok(not main.eye and not main.player.torch.visible, "title screen starts with the eye and torch off")

var _intros := 0

func press(button: int, pad := false) -> void:
	for down in [true, false]:
		var e: InputEvent
		if pad:
			e = InputEventJoypadButton.new()
			e.button_index = button
		else:
			e = InputEventKey.new()
			e.keycode = button
			e.physical_keycode = button
		e.pressed = down
		Input.parse_input_event(e)
		await frames(3)

## The title screen and case files, using a folder of their own so real saves are never touched.
func saves() -> void:
	Engine.time_scale = 8.0
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await frames(5)
	Game.folder = "user://test_saves/"
	DirAccess.make_dir_recursive_absolute(Game.folder)
	for n in range(1, Game.MAX_CASES + 1):
		Game.delete_case(n)
	Game.persist = true
	var started := [0]
	var played := [0]
	var which := [""]
	var begin := func(id: String):
		started[0] += 1
		which[0] = id
	var play_slot := func(n: int): played[0] = n
	var has := func(text: String): return main.ui.modal.find_children("*", "Button", true, false).any(func(b): return b.text.begins_with(text))
	var click := func(text: String):
		for b in main.ui.modal.find_children("*", "Button", true, false):
			if b.text.begins_with(text):
				b.pressed.emit()
				return
		ok(false, "button on screen: " + text)
	main.ui.title(begin, play_slot)
	ok(not has.call("Continue") and not has.call("Case files"), "nothing to continue without a save")
	click.call("New case")
	ok(has.call("The Clockwork Nightingale"), "every mystery is offered")
	ok(has.call("The Phantom of Gull Rock"), "including the newest")
	click.call("The Midnight Star")
	ok(started[0] == 1, "first case starts straight away")
	# Two cases side by side.
	for n in [1, 2]:
		Game.reset()
		Game.slot = Game.free_slot()
		ok(Game.slot == n, "case %d gets its own slot" % n)
		Game.level = ["office", "street"][n - 1]
		Game.save_game()
	Game.add_clue("watch")
	ok(Game.load_game(1) and Game.level == "office" and Game.clues.is_empty(), "case 1 is untouched by case 2")
	ok(Game.load_game(2) and Game.level == "street" and "watch" in Game.clues, "case 2 loads its own progress")
	ok(Game.slot == 2, "loading a case saves back to the same slot")
	# A save from before there were several, which has no time in it.
	Game._write(Game._path(1), {"flags": {}, "clues": [], "level": "office"})
	ok(FileAccess.file_exists(Game.folder + "case.json") and Game.cases()[1].saved > 0, "the original save file is case 1")
	Game.save_game()
	main.ui.title(begin, play_slot)
	click.call("Continue case 2")
	ok(played[0] == 2, "continue picks the latest case")
	click.call("New case")
	click.call("The Midnight Star")
	ok(started[0] == 2, "new case needs no warning when there is room")
	main.ui.title(begin, play_slot)
	click.call("Case files")
	click.call("Case 1:")
	ok(played[0] == 1, "an older case can be chosen")
	# Full: a new case has to wait until one is deleted.
	for n in range(3, Game.MAX_CASES + 1):
		Game.slot = n
		Game.save_game()
	ok(Game.free_slot() == 0, "all slots taken")
	main.ui.title(begin, play_slot)
	click.call("New case")
	ok(started[0] == 2 and has.call("Case 6:"), "new case shows the files when they are full")
	click.call("Delete")
	await frames(3)
	ok(get_viewport().gui_get_focus_owner().text == "Keep this case", "the safe answer is selected")
	await press(KEY_ESCAPE)
	ok(Game.cases().size() == Game.MAX_CASES and has.call("Case 1:"), "Esc keeps the case")
	click.call("Delete")
	click.call("Delete it")
	ok(not Game.cases().has(1) and Game.cases().size() == Game.MAX_CASES - 1, "only the chosen case is deleted")
	click.call("Back")
	click.call("New case")
	click.call("The Clockwork Nightingale")
	ok(started[0] == 3 and which[0] == "nightingale" and Game.free_slot() == 1, "the freed slot can be used")
	# The real thing: a new case through the game itself leaves the others alone.
	var before := Game.cases()
	_helper()
	await main.new_case()
	ok(Game.slot == 1 and Game.cases()[1].level == "office", "a new case is saved in the free slot")
	for n in before:
		ok(Game.cases()[n] == before[n], "case %d is unchanged by a new case" % n)
	main.show_title()
	await main.continue_case(2)
	ok(main.level.id == "street" and Game.slot == 2, "switching to another case works")
	for n in range(1, Game.MAX_CASES + 1):
		Game.delete_case(n)
	DirAccess.remove_absolute(Game.folder)
	Game.persist = false

func _saved() -> Dictionary:
	return JSON.parse_string(JSON.stringify(Game.snapshot()))

func frames(n: int) -> void:
	for i in n:
		await get_tree().process_frame

func until(f: Callable, limit := 4000) -> void:
	var n := 0
	while not f.call() and n < limit:
		n += 1
		await get_tree().process_frame
	ok(n < limit, "waited too long (goal: %s)" % Game.goal())

var _with := "" ## Who the bot is talking to.

func do(what: String, enabled := true) -> void:
	await until(func(): return not main.busy)
	_with = what
	var spot = null
	for s in main.level.data.spots:
		if s.n == what and s.body.collision_layer != 0: # Two spots can share an object.
			spot = s
	for a in main.level.actors:
		if a.who == what and a.visible:
			spot = a.collider().get_meta("spot")
	ok(spot != null, "found, and switched on: " + what)
	if spot == null:
		return
	ok(not enabled or Game.check(spot.get("need", "")), what + " is unlocked")
	main.use(spot)
	await frames(3)
	await until(func(): return not main.busy or Game.flag("solved"))

## Presses whatever a player would: advances text, turns objects, solves puzzles.
func _helper() -> void:
	var asked := {}
	var guessed := false
	while is_instance_valid(main):
		await get_tree().process_frame
		var m := main.ui.modal
		main.ui._skip = true
		main.ui.advanced.emit()
		if not is_instance_valid(m) or m.is_queued_for_deletion():
			continue
		if m is Inspector:
			if not m.found:
				m._pivot.global_basis = Basis(Quaternion((m.clue.turn as Vector3).normalized(), Vector3.BACK))
			else:
				m._close()
		elif m is Puzzle and not m.done:
			match m.get_script().resource_path.get_file():
				"drawer.gd":
					for i in 3:
						if m.digits[i] != m.ANSWER[i]: m.turn(i, 1); break
				"wires.gd":
					var turned := false
					for y in m.H:
						for x in m.W:
							if not turned and not m.done and m.tiles[y][x] != m.SOLVED[y][x]:
								m.rotate_tile(x, y)
								turned = true
				"lights.gd":
					m.move(1.0, "r"); m.move(1.0, "b")
				"suits.gd":
					for i in 4:
						if m.at[i] != m.ANSWER[i]: m.turn(i); break
				"safe.gd":
					if m.value != m.ANSWER[m.entered.size()]: m.nudge(1)
					else: m.enter()
				"luggage.gd":
					for i in 6:
						if m.at[i] != i:
							m.pick(i); m.pick(m.at.find(i)); break
				"valves.gd":
					for i in 3:
						if m.set_to[i] != m.ANSWER[i]: m.turn(i, signi(m.ANSWER[i] - m.set_to[i])); break
				"signal.gd":
					m.pick("T" if m.typed == "" and randf() < 0.3 else m.ANSWER[m.typed.length()])
				"punches.gd":
					for i in 4:
						if m.at[i] != m.ANSWER[i]: m.turn(i); break
				"timeline.gd":
					m.slide(5)
				"piano.gd":
					if m.played == 0 and randf() < 0.3: m.press(3)
					m.press(m.TUNE[m.played])
				"jugs.gd":
					if m.has == [0, 0] or m.has == [0, 2]: m.fill(0)
					elif m.has[1] == 3: m.empty(1)
					else: m.pour(0)
				"prisms.gd":
					for i in m.on.size():
						if m.on[i] != m.SOLVED[i]: m.turn(i); break
				"chart.gd":
					m.pick(m.WELL if randf() < 0.3 else m.answer())
				"boots.gd":
					m.pick(0 if randf() < 0.3 else m.ANSWER)
				"tide.gd":
					if m.hour != m.HOUR: m.turn(1)
					else: m.raise(1)
				"ropes.gd":
					m.pick(0 if randf() < 0.3 else m.ANSWER)
				"sign.gd":
					var s: Array = m.solve(m.on)
					if s: m.press(s[0])
		else:
			var buttons := m.find_children("*", "Button", true, false).filter(func(b): return not b.is_queued_for_deletion())
			if buttons.is_empty():
				continue
			var texts := buttons.map(func(b): return b.text)
			if "I need to think about it" in texts:
				var q: Dictionary = Story.ACCUSE.filter(func(x): return m.find_children("*", "Label", true, false).any(func(l): return l.text == x.q)).front()
				var from: Dictionary = Story.SUSPECTS if q.kind == "suspect" else Story.CLUES
				var pick: String = from[q.answer].name
				if not guessed: # One deliberate mistake.
					pick = from[q.wrong.keys()[0]].name
					guessed = true
				buttons[texts.find(pick)].pressed.emit()
			elif "Goodbye" in texts:
				var i := 0
				while i < texts.size() - 1 and asked.has(_with + texts[i].trim_suffix("  ●")):
					i += 1
				asked[_with + texts[i].trim_suffix("  ●")] = true
				buttons[i].pressed.emit()
