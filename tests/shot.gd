extends Node
## Dev tool: renders stills. Args after --: out_dir then level:x,y,z:yaw:pitch[:flags] ...
var main_cam: Camera3D

func _ready() -> void:
	Game.persist = false
	get_tree().create_timer(75.0).timeout.connect(func(): push_error("watchdog: too slow"); get_tree().quit(1))
	var args := OS.get_cmdline_user_args()
	var out: String = args[0]
	get_window().size = Vector2i(1280, 720)
	var vp := get_viewport()
	vp.scaling_3d_mode = Viewport.SCALING_3D_MODE_BILINEAR
	if Atmosphere.needed():
		vp.msaa_3d = Viewport.MSAA_4X
	else:
		vp.use_taa = true
	var layer := CanvasLayer.new()
	var r := ColorRect.new()
	r.set_anchors_preset(Control.PRESET_FULL_RECT)
	var sm := ShaderMaterial.new()
	sm.shader = load("res://shaders/post.gdshader")
	r.material = sm
	layer.add_child(r)
	add_child(layer)
	var n := 0
	var lv: Level
	var last := ""
	for a in args.slice(1):
		var p := a.split(":")
		Story.use(Story.of_level(p[0]))
		Game.reset()
		var flags := p[4].split("+") if p.size() > 4 else PackedStringArray()
		for f in flags:
			if f.begins_with("clue="):
				Game.clues.append(f.substr(5))
			else:
				Game.flags[f] = true
		var cam := Camera3D.new()
		cam.fov = 40 if "zoom" in flags else 72
		cam.near = 0.03
		add_child(cam)
		var xyz := Array(p[1].split(",")).map(func(s): return float(s))
		cam.position = Levels.v(xyz)
		cam.rotation_degrees = Vector3(float(p[3]), float(p[2]), 0)
		var key := p[0] + (p[4] if p.size() > 4 else "")
		var fresh := key != last
		if fresh:
			if lv:
				lv.queue_free()
				await get_tree().process_frame
			lv = Level.new()
			add_child(lv)
			lv.build(p[0], cam)
			last = key
		cam.make_current()
		sm.set_shader_parameter("noir", 1.0 if "eye" in flags else 0.0)
		lv.set_eye(1.0 if "eye" in flags else 0.0)
		for i in (30 if fresh else 14):
			await get_tree().process_frame
		await RenderingServer.frame_post_draw
		vp.get_texture().get_image().save_png("%s/%s_%02d.png" % [out, p[0], n])
		n += 1
		cam.queue_free()
		await get_tree().process_frame
	OS.kill(OS.get_process_id()) # skips an intermittent engine wait on shutdown
