extends Node
## Dev tool: real-window captures of the running game's interface. Args: out_dir part
var main: Main
var out := ""
var n := 0

func _ready() -> void:
	Game.persist = false
	get_tree().create_timer(60.0).timeout.connect(func(): OS.kill(OS.get_process_id()))
	var a := OS.get_cmdline_user_args()
	out = a[0]
	main = load("res://scenes/main.tscn").instantiate()
	add_child(main)
	await get_tree().create_timer(2.5).timeout
	var i := Inspector
	match a[1]:
		"a":
			await snap("title")
			await enter("office", ["torch"], ["telegram"])
			await snap("office_hud")
			main.puzzle("drawer"); await snap("drawer")
			main.ui.modal.closed.emit()
			await get_tree().create_timer(0.3).timeout
			main.inspect("telegram"); await snap("telegram")
			main.ui.modal._close()
			await get_tree().create_timer(0.3).timeout
			main.player.place(Levels.v([1.2, -1.2, 0]), 20); main.set_eye(true)
			await snap("eye")
		"b":
			await enter("street", ["torch"], ["telegram"])
			main.puzzle("wires"); await snap("wires"); main.ui.modal.closed.emit()
			await get_tree().create_timer(0.3).timeout
			main.player.place(Levels.v([8.0, 10.9, 0.1]), 0)
			main.talk("dot_street"); await get_tree().create_timer(1.0).timeout; await snap("talk")
			main.inspect("timer"); await snap("timer")
		"c":
			await enter("theatre", ["torch", "power"], ["telegram", "newspaper", "watch", "timer", "case"])
			main.puzzle("lights"); await get_tree().create_timer(0.3).timeout
			main.ui.modal.move(1.0, "r"); main.ui.modal.move(0.6, "b"); await snap("lights"); main.ui.modal.closed.emit()
			await get_tree().create_timer(0.3).timeout
			Game.set_flag("prints"); main.player.place(Levels.v([-0.6, 4.7, 1.02]), -40); await snap("prints")
			main.hold(); main.ui.notebook(func(): pass); await snap("notebook")
			main.ui.accuse(func(_s): pass); await snap("accuse")
		"e":
			await enter("backstage", ["torch", "power", "prints", "met:vivienne", "met:zoltan"], ["telegram", "timer", "case", "footprints"])
			main.player.place(Levels.v([5.2, 3.9, 0]), 0); main.talk("vivienne"); await get_tree().create_timer(0.8).timeout; await snap("talk_viv")
			main.ui.close(); main.player.place(Levels.v([7.3, -2.9, 0]), 180); main.talk("zoltan"); await get_tree().create_timer(0.8).timeout; await snap("talk_zoltan")
			await enter("theatre", ["torch", "power"], ["telegram", "timer", "case"])
			main.player.place(Levels.v([1.9, 0.5, 0]), 0); main.talk("finch"); await get_tree().create_timer(1.2).timeout; await snap("talk_finch")
		"saves":
			Game.folder = "user://shot_saves/"
			DirAccess.make_dir_recursive_absolute(Game.folder)
			for k in Game.MAX_CASES:
				Game.slot = k + 1
				Game.reset()
				Game.level = Levels.DATA.keys()[k % 5]
				Game.clues = Story.CLUES.keys().slice(0, k * 3)
				Game.flags = {"solved": k == 5}
				Game.persist = true; Game.save_game(); Game.persist = false
			for big in [false, true]:
				Game.settings.big_text = big
				var tag := "_big" if big else ""
				main.show_title(); await snap("title_saves" + tag)
				main.ui.case_files(func(_n): pass, func(): pass, true); await snap("case_files" + tag)
				main.ui.confirm_delete(4, Game.cases()[4], func(): pass); await snap("delete" + tag)
			for k in Game.MAX_CASES: Game.delete_case(k + 1)
			DirAccess.remove_absolute(Game.folder)
		"fps":
			for l in ["street", "theatre", "rooftop", "backstage", "office"]:
				await enter(l, ["torch", "power"], [])
				DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
				await get_tree().create_timer(2.2).timeout
				print("PERF ", l, " fps=", Engine.get_frames_per_second(), " draws=", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME))
		"train1", "train2":
			Story.use("nightingale")
			var all := Story.CLUES.keys()
			await enter("dining", ["torch", "power", "luggage", "met:professor", "met:clara", "met:blythe", "met:pike"], all.slice(0, 5))
			if a[1] == "train1":
				for p in ["luggage", "valves", "signal", "punches", "timeline", "piano"]:
					main.puzzle(p); await snap(p); main.ui.modal.closed.emit()
					await get_tree().create_timer(0.3).timeout
				main.hold(); main.ui.choose_case(func(_s): pass, func(): pass); await snap("choose")
			else:
				for w in [["professor", [4.6, 0.0]], ["clara", [10.8, -0.1]], ["blythe", [8.2, 0.1]]]:
					main.player.place(Levels.v([w[1][0], w[1][1], 0]), 0); main.talk(w[0]); await get_tree().create_timer(1.0).timeout; await snap("talk_" + w[0]); main.ui.close()
				for c in ["case", "photo", "bird"]:
					main.inspect(c); await snap("item_" + c)
					main.ui.modal._pivot.global_basis = Basis(Quaternion((main.ui.modal.clue.turn as Vector3).normalized(), Vector3.BACK)); await snap("item_%s_turned" % c); main.ui.modal._close()
					await get_tree().create_timer(0.3).timeout
				await enter("sleeper", ["torch", "power", "met:pike"], [])
				main.player.place(Levels.v([14.75, -0.2, 0]), 0); main.talk("pike"); await get_tree().create_timer(1.0).timeout; await snap("talk_pike")
		"island1", "island2":
			Story.use("gullrock")
			var all := Story.CLUES.keys()
			await enter("cottage", ["torch", "power", "lamp", "met:ottoline", "met:tull"], all.slice(0, 9))
			if a[1] == "island1":
				for p in ["jugs", "prisms", "chart", "boots", "tide", "ropes"]:
					main.puzzle(p)
					if p == "jugs": main.ui.modal.fill(0); main.ui.modal.pour(0)
					if p == "tide": main.ui.modal.turn(1); main.ui.modal.raise(1)
					await snap(p); main.ui.modal.closed.emit()
					await get_tree().create_timer(0.3).timeout
				Game.clues = all.duplicate(); main.hold(); main.ui.notebook(func(): pass); await snap("notebook")
				main.ui.choose_case(func(_s): pass, func(): pass); await snap("choose")
			else:
				for w in [["ottoline", [1.6, 0.8]], ["tull", [-0.45, 0.9]]]:
					main.player.place(Levels.v([w[1][0], w[1][1], 0]), 0); main.talk(w[0]); await get_tree().create_timer(1.0).timeout; await snap("talk_" + w[0]); main.ui.close()
				for c in ["record", "binoculars", "bell", "radiolog", "stuffing", "order"]:
					main.inspect(c); await snap("item_" + c)
					if Story.CLUES[c].has("turn"):
						main.ui.modal._pivot.global_basis = Basis(Quaternion((main.ui.modal.clue.turn as Vector3).normalized(), Vector3.BACK)); await snap("item_%s_turned" % c)
					main.ui.modal._close()
					await get_tree().create_timer(0.3).timeout
				await enter("shore", ["torch", "power", "met:ottoline"], [])
				main.player.place(Levels.v([4.4, -2.9, 0]), 180); main.talk("captain"); await get_tree().create_timer(1.0).timeout; await snap("talk_captain")
		"d":
			await enter("rooftop", ["torch", "power", "prints", "cabinet", "safe"], [])
			main.puzzle("sign"); await snap("sign"); main.ui.modal.closed.emit()
			await get_tree().create_timer(0.3).timeout
			main.inspect("gem"); await snap("gem"); main.ui.close()
			main.hold(); main.puzzle("suits"); await snap("suits"); main.ui.modal.closed.emit()
			await get_tree().create_timer(0.3).timeout
			main.puzzle("safe"); await snap("safe")
	var fps := []
	print("FPS ", Engine.get_frames_per_second())
	OS.kill(OS.get_process_id())

func enter(id: String, flags: Array, clues: Array) -> void:
	Game.reset()
	for f in flags: Game.flags[f] = true
	Game.clues = clues.duplicate()
	await main.go(id)
	await get_tree().create_timer(0.6).timeout

func snap(what: String) -> void:
	await get_tree().create_timer(0.9).timeout
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png("%s/%s.png" % [out, what])
	print(what, " fps=", Engine.get_frames_per_second())
