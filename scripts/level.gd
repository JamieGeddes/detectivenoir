class_name Level
extends Node3D
## Turns a Blender .glb plus Levels.DATA into a playable, lit location.

static var _dressed := {}
static var glow: ShaderMaterial

var id := ""
var data := {}
var props := {}
var lights := {}
var actors: Array[Actor] = []
var env: Environment
var atmosphere: Atmosphere
var _all_lights: Array[Light3D] = []
var _powered: Array = []
var _pulses: Array = []
var _spins: Array = [] ## [node, degrees a second]
var _when: Array = [] ## [light, condition for it to be on]
var _t := 0.0
var _rain: GPUParticles3D
var _gem_moved := false


static func dress(root: Node) -> void:
	for m: MeshInstance3D in root.find_children("*", "MeshInstance3D", true, false):
		var key := m.mesh.get_rid()
		if _dressed.has(key):
			continue
		_dressed[key] = m.mesh
		for i in m.mesh.get_surface_count():
			var src := m.mesh.surface_get_material(i)
			if src:
				m.mesh.surface_set_material(i, Mats.fetch(src.resource_name))


func build(level_id: String, player: Node3D) -> void:
	id = level_id
	data = Levels.DATA[id].duplicate(true)
	if not glow:
		glow = ShaderMaterial.new()
		glow.shader = load("res://shaders/glow_outline.gdshader")
	var scene: Node3D = load("res://assets/models/%s.glb" % id).instantiate()
	add_child(scene)
	dress(scene)
	for m: MeshInstance3D in scene.find_children("*", "MeshInstance3D", true, false):
		_setup(m)
	_environment()
	for l in data.lights:
		_light(l)
	_pw_all()
	for s in data.spots:
		_spot(s)
	for a in data.get("actors", []):
		var act := Actor.new()
		add_child(act)
		act.setup(a.who)
		act.position = Levels.v(a.at)
		act.rotation_degrees.y = a.yaw
		act.spot = a
		act.watch = player
		act.collider().set_meta("spot", {"label": "Talk to " + Story.SUSPECTS[a.who].name if a.talk != "" else "Name the culprit", "do": "talk:" + a.talk if a.talk != "" else "accuse"})
		actors.append(act)
	for w in data.get("walls", []):
		var b := StaticBody3D.new()
		var c := CollisionShape3D.new()
		var box := BoxShape3D.new()
		box.size = Vector3(0.4, 6, 30)
		c.shape = box
		b.add_child(c)
		b.position = Vector3(w[0], 3, -w[1])
		add_child(b)
	if data.get("rain", false):
		_make_rain()
	if data.get("snow", false):
		_make_snow()
	if Atmosphere.needed():
		_suit_browser(player)
	refresh()


func _setup(m: MeshInstance3D) -> void:
	var n := str(m.name)
	m.gi_mode = GeometryInstance3D.GI_MODE_STATIC
	if n.begins_with("P_"):
		props[n] = m
	elif n.begins_with("S_"):
		_collide(m, m.mesh.create_trimesh_shape())
	elif n.begins_with("B_"):
		# Layer 8 stops the player but not the interaction ray, as these boxes are only approximate.
		_collide(m, _box_shape(m, 0.0), m.get_aabb().get_center(), 8)
	elif n.begins_with("C_"):
		_collide(m, m.mesh.create_trimesh_shape())
		m.visible = false
	elif n.begins_with("H_"):
		props[n] = m
		m.visible = false
	else:
		if n.begins_with("N_pw_"):
			_powered.append(m)
		props[n] = m
	if n.begins_with("N_glass"):
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var small := m.get_aabb().size.length() < 0.9 and not n.begins_with("P_")
	if small:
		m.visibility_range_end = 26.0


func _box_shape(m: MeshInstance3D, grow: float) -> BoxShape3D:
	var b := BoxShape3D.new()
	b.size = m.get_aabb().size + Vector3.ONE * grow
	return b


func _collide(m: MeshInstance3D, shape: Shape3D, offset := Vector3.ZERO, layer := 1) -> StaticBody3D:
	var b := StaticBody3D.new()
	b.collision_layer = layer
	b.collision_mask = 0
	var c := CollisionShape3D.new()
	c.shape = shape
	c.position = offset
	b.add_child(c)
	m.add_child(b)
	return b


func _spot(s: Dictionary) -> void:
	var m: MeshInstance3D = props.get(s.n)
	if not m:
		push_error("Missing prop %s in %s" % [s.n, id])
		return
	var shape := _box_shape(m, 0.07)
	if s.has("grow"):
		shape.size += Vector3(s.grow[0], s.grow[2], s.grow[1])
	var b := _collide(m, shape, m.get_aabb().get_center(), 2)
	b.set_meta("spot", s)
	s["body"] = b
	m.material_overlay = glow


## The browser renderer has fewer effects built in, so supply the missing ones.
func _suit_browser(player: Node3D) -> void:
	for l in _all_lights:
		if l.shadow_enabled:
			l.shadow_opacity = 0.94
			if l is OmniLight3D:
				l.shadow_blur = 2.2
				l.shadow_bias = 0.08
	env.tonemap_exposure *= 0.86
	env.glow_intensity = 1.0
	env.glow_hdr_threshold = 0.9
	env.glow_hdr_scale = 0.9
	if player is Player:
		_all_lights.append(player.torch)
	atmosphere = Atmosphere.new()
	add_child(atmosphere)
	atmosphere.setup(data, env, _all_lights)
	if _rain and data.get("rain", false): # Alpha blending is stronger there too.
		(_rain.draw_pass_1.surface_get_material(0) as StandardMaterial3D).albedo_color.a = 0.13


## Show, hide and enable things to match what the player knows.
func refresh() -> void:
	var lit := {}
	for s in data.spots:
		var m: MeshInstance3D = props.get(s.n)
		if not m or not s.has("body") or not is_instance_valid(s.body):
			continue
		var on := Game.check(s.get("if", ""))
		s.body.collision_layer = (3 if s.get("solid", false) else 2) if on else 0
		lit[s.n] = lit.get(s.n, false) or on # Two spots can share an object, one at a time.
		m.material_overlay = glow if lit[s.n] else null
	for a in actors:
		var on := Game.check(a.spot.get("if", ""))
		a.visible = on
		a.collider().collision_layer = 3 if on else 0
	var show: Dictionary = data.get("show", {})
	for n in show:
		props[n].visible = Game.check(show[n])
	for n in ["P_timer"]:
		if props.has(n):
			props[n].visible = not Game.check("clue:timer")
	for n in ["H_prints", "H_prints_001"]:
		if props.has(n):
			props[n].visible = Game.flag("prints")
	for n in ["P_print", "P_front_door"]:
		if props.has(n):
			props[n].visible = false
	if props.has("P_cabinet_door"):
		props["P_cabinet_door"].rotation.y = PI + (deg_to_rad(-112) if Game.flag("cabinet") else 0.0)
	if props.has("P_safe"):
		props["P_safe"].rotation.y = deg_to_rad(-105) if Game.flag("safe") else 0.0
	if props.has("P_drawer") and Game.flag("torch"):
		props["P_drawer"].position.z = Levels.v([0, 1.135, 0]).z - 0.24
	if id == "theatre":
		var v := Game.flag("prints")
		set_stage(Color(0.9, 0.0, 0.9) if v else Color.BLACK, not v or Game.check("clue:gem"))
	if id == "rooftop":
		set_star([true, true, true, true, true] if Game.flag("sign") else [false, false, false, false, false], Game.flag("sign"))
		if Game.flag("sign") and not _gem_moved:
			lower_gem(false)
		props["P_gemlamp"].visible = not Game.check("clue:gem")
	_pw_all()
	for w in _when:
		w[0].visible = Game.check(w[1])


## Winch the odd lamp down to where the detective can reach it.
func lower_gem(slow: bool) -> void:
	var to := Levels.v([0, 5.2, 1.5])
	_gem_moved = true
	if slow:
		create_tween().set_trans(Tween.TRANS_SINE).tween_property(props["P_gemlamp"], "position", to, 2.6)
	else:
		props["P_gemlamp"].position = to


func _pw_all() -> void:
	var on := Game.flag("power")
	for m: MeshInstance3D in _powered:
		for i in m.mesh.get_surface_count():
			m.set_surface_override_material(i, null if on else Mats.fetch("c_2a2622_40_0"))
	for l in lights.get("pw", []):
		l.visible = on


func set_stage(c: Color, white: bool) -> void:
	for k in ["r", "g", "b"]:
		_power(lights[k], {"r": c.r, "g": c.g, "b": c.b}[k] * 60.0)
	_power(lights["white"], 45.0 if white else 0.0)


func set_star(states: Array, beam: bool) -> void:
	var lit := 0
	for k in 5:
		var m: MeshInstance3D = props["N_arm_%d" % k]
		m.set_surface_override_material(0, null if states[k] else Mats.fetch("c_2e2a24_30_0"))
		lit += 1 if states[k] else 0
	_power(lights["star"], lit * 1.7)
	_power(lights["beam"], 40.0 if beam else 0.0)


func set_eye(amount: float) -> void:
	glow.set_shader_parameter("amount", amount)


func _power(l: Light3D, energy: float) -> void:
	l.light_energy = energy * Atmosphere.gain(l)


func _light(l: Array) -> void:
	var o: Dictionary = l[5]
	var n: Light3D
	match l[0]:
		"omni":
			n = OmniLight3D.new()
			n.omni_range = l[4]
			n.omni_attenuation = 1.3
		"spot":
			n = SpotLight3D.new()
			n.spot_range = l[4]
			n.spot_angle = o.get("angle", 30.0)
			n.spot_attenuation = 0.8
			n.spot_angle_attenuation = 0.6
		"dir":
			n = DirectionalLight3D.new()
			n.directional_shadow_max_distance = 45.0
	add_child(n)
	_all_lights.append(n)
	n.position = Levels.v(l[1])
	if o.has("to"):
		n.look_at(Levels.v(o.to), Vector3.UP if absf((Levels.v(o.to) - n.position).normalized().y) < 0.99 else Vector3.RIGHT)
	n.light_color = l[2]
	n.light_specular = data.get("specular", 1.0)
	n.shadow_enabled = o.get("shadow", false)
	if o.has("web"):
		n.set_meta("web", o.web)
	_power(n, l[3])
	n.shadow_bias = 0.04
	n.shadow_blur = 1.4
	n.light_size = 0.04 if l[0] != "dir" else 0.6
	n.light_volumetric_fog_energy = o.get("fog_web", o.get("fog", 0.25)) if Atmosphere.needed() else o.get("fog", 0.25)
	if l[0] != "dir":
		n.distance_fade_enabled = true
		n.distance_fade_begin = 34.0
		n.distance_fade_length = 10.0
		n.distance_fade_shadow = 24.0
	if o.has("id"):
		lights[o.id] = n
	if o.get("pw", false):
		lights.get_or_add("pw", []).append(n)
	if o.has("if"):
		_when.append([n, o["if"]])
	if o.has("spin"):
		_spins.append([n, float(o.spin)])
	if o.has("pulse"):
		_pulses.append([n, float(l[3]), float(o.pulse)])


func _environment() -> void:
	env = Environment.new()
	var q: int = Game.settings.quality
	var web := Atmosphere.needed()
	env.background_mode = Environment.BG_SKY
	var sky := Sky.new()
	var sm := ProceduralSkyMaterial.new()
	sm.sky_top_color = Color(0.012, 0.018, 0.045)
	sm.sky_horizon_color = Color(0.07, 0.075, 0.13) if data.get("outdoor", false) else Color(0.05, 0.06, 0.1)
	if data.has("sky"):
		sm.sky_top_color = data.sky[0]
		sm.sky_horizon_color = data.sky[1]
	sm.ground_bottom_color = Color(0.01, 0.01, 0.015)
	sm.ground_horizon_color = sm.sky_horizon_color
	sm.sun_angle_max = 0.0
	sky.sky_material = sm
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = data.ambient[0]
	env.ambient_light_energy = data.ambient[1]
	env.tonemap_mode = Environment.TONE_MAPPER_AGX
	env.tonemap_exposure = data.exposure
	env.tonemap_agx_contrast = 1.3
	env.glow_enabled = true
	env.glow_intensity = 0.55
	env.glow_bloom = 0.04
	env.glow_hdr_threshold = 1.1
	env.glow_blend_mode = Environment.GLOW_BLEND_MODE_SCREEN
	env.ssao_enabled = not web
	env.ssao_radius = 0.7
	env.ssao_intensity = 2.2
	env.ssil_enabled = q >= 1 and not web
	env.ssil_intensity = 0.9
	env.ssr_enabled = q >= 1 and not web
	env.ssr_max_steps = 56
	env.ssr_fade_in = 0.1
	env.ssr_depth_tolerance = 0.4
	env.volumetric_fog_enabled = not web
	env.volumetric_fog_density = data.fog
	env.volumetric_fog_albedo = Color(0.82, 0.86, 1.0)
	env.volumetric_fog_length = 38.0
	env.volumetric_fog_anisotropy = 0.35
	env.volumetric_fog_ambient_inject = 0.25
	env.adjustment_enabled = true
	env.adjustment_contrast = 1.06
	env.adjustment_saturation = 1.06
	var w := WorldEnvironment.new()
	w.environment = env
	add_child(w)
	if data.has("probe"):
		var p := ReflectionProbe.new()
		p.position = Levels.v(data.probe[0])
		p.size = Vector3(data.probe[1][0], data.probe[1][2], data.probe[1][1])
		p.box_projection = true
		p.interior = true
		p.ambient_mode = ReflectionProbe.AMBIENT_DISABLED
		p.enable_shadows = web # WebGL leaves shadow-casting lights out of the probe otherwise.
		p.cull_mask &= ~Atmosphere.HIDDEN_LAYER
		add_child(p)


func _make_rain() -> void:
	_rain = GPUParticles3D.new()
	_rain.amount = 9000
	_rain.lifetime = 0.8
	_rain.preprocess = 1.0
	_rain.visibility_aabb = AABB(Vector3(-14, -12, -14), Vector3(28, 20, 28))
	var pm := ParticleProcessMaterial.new()
	pm.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	pm.emission_box_extents = Vector3(12, 0.5, 12)
	pm.direction = Vector3(0.08, -1, 0.02)
	pm.spread = 1.0
	pm.initial_velocity_min = 11.0
	pm.initial_velocity_max = 14.0
	pm.gravity = Vector3.ZERO
	pm.collision_mode = ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT
	_rain.process_material = pm
	var q := QuadMesh.new()
	q.size = Vector2(0.007, 0.5)
	var mat := StandardMaterial3D.new()
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.albedo_color = Color(0.75, 0.82, 1.0, 0.34)
	mat.billboard_mode = BaseMaterial3D.BILLBOARD_FIXED_Y
	mat.roughness = 0.2
	mat.backlight_enabled = true
	mat.backlight = Color(0.5, 0.5, 0.55)
	mat.distance_fade_mode = BaseMaterial3D.DISTANCE_FADE_PIXEL_ALPHA
	mat.distance_fade_min_distance = 0.7
	mat.distance_fade_max_distance = 2.2
	q.material = mat
	_rain.draw_pass_1 = q
	add_child(_rain)
	# Keep rain out from under roofs and awnings.
	var h := GPUParticlesCollisionHeightField3D.new()
	h.size = Vector3(44, 20, 38)
	h.position = Vector3(0, 9.5, -5)
	h.resolution = GPUParticlesCollisionHeightField3D.RESOLUTION_1024
	add_child(h)


func _make_snow() -> void:
	_rain = GPUParticles3D.new()
	_rain.amount = 2600
	_rain.lifetime = 9.0
	_rain.preprocess = 9.0
	_rain.visibility_aabb = AABB(Vector3(-16, -12, -16), Vector3(32, 20, 32))
	var pm := ParticleProcessMaterial.new()
	pm.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	pm.emission_box_extents = Vector3(14, 0.5, 14)
	pm.direction = Vector3(0.25, -1, 0.1)
	pm.spread = 14.0
	pm.initial_velocity_min = 0.7
	pm.initial_velocity_max = 1.3
	pm.gravity = Vector3.ZERO
	pm.scale_min = 0.6
	pm.scale_max = 1.5
	pm.collision_mode = ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT
	_rain.process_material = pm
	var q := QuadMesh.new()
	q.size = Vector2(0.022, 0.022)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	var g := Gradient.new()
	g.set_color(0, Color.WHITE)
	g.set_color(1, Color(1, 1, 1, 0))
	var dot := GradientTexture2D.new()
	dot.gradient = g
	dot.fill = GradientTexture2D.FILL_RADIAL
	dot.fill_from = Vector2(0.5, 0.5)
	dot.fill_to = Vector2(0.5, 0.0)
	dot.width = 32
	dot.height = 32
	mat.albedo_texture = dot
	mat.albedo_color = Color(0.62, 0.7, 0.9, 0.75)
	mat.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
	mat.billboard_keep_scale = true
	mat.distance_fade_mode = BaseMaterial3D.DISTANCE_FADE_PIXEL_ALPHA
	mat.distance_fade_min_distance = 0.4
	mat.distance_fade_max_distance = 1.2
	q.material = mat
	_rain.draw_pass_1 = q
	add_child(_rain)
	var h := GPUParticlesCollisionHeightField3D.new()
	h.size = Vector3(60, 14, 34)
	h.position = Vector3(6, 6.5, 0)
	h.resolution = GPUParticlesCollisionHeightField3D.RESOLUTION_1024
	add_child(h)


func _process(dt: float) -> void:
	_t += dt
	for p in _pulses:
		var flick := 1.0
		if p[2] > 5.0:
			flick = 0.35 if sin(_t * 1.3) > 0.93 and fmod(_t * 17.0, 1.0) > 0.4 else 1.0
		else:
			flick = 1.0 if fmod(_t, p[2] * 2.0) < p[2] * 1.4 else 0.12
		p[0].light_energy = lerpf(p[0].light_energy, p[1] * flick * Atmosphere.gain(p[0]), minf(1.0, dt * 14.0))
	for s in _spins:
		s[0].global_rotate(Vector3.UP, deg_to_rad(s[1]) * dt)
	var turning: Dictionary = data.get("turning", {})
	for n in turning:
		if Game.check(turning[n][0]):
			props[n].rotate_y(deg_to_rad(turning[n][1]) * dt)
	if props.has("N_fan"):
		props["N_fan"].rotate_y(dt * 1.1)
	if _rain:
		var c := get_viewport().get_camera_3d()
		if c:
			_rain.global_position = c.global_position + Vector3(0, 6.5, 0)
