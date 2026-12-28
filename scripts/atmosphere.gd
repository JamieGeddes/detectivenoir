class_name Atmosphere
extends MeshInstance3D
## Browser build only: draws the fog, light beams and wet reflections that WebGL lacks.

const MAX_LIGHTS := 28
const HIDDEN_LAYER := 1 << 10 ## Keeps this screen-filling quad out of reflection probes.
## Shadow-casting lights are added after gamma encoding in WebGL, which brightens them.
const SHADOWED := 0.5

var _mat := ShaderMaterial.new()
var _targets: Array[ShaderMaterial] = []
var _lights: Array[Light3D] = []


## True when running on the browser renderer (or with --rendering-method gl_compatibility).
static func needed() -> bool:
	return RenderingServer.get_current_rendering_method() == "gl_compatibility"


## How much to turn a light down to match the desktop. Levels.DATA can override it with "web".
static func gain(l: Light3D) -> float:
	return l.get_meta("web", SHADOWED) if l.shadow_enabled and needed() else 1.0


func setup(data: Dictionary, env: Environment, lights: Array[Light3D]) -> void:
	_lights = lights.filter(func(l): return not l is DirectionalLight3D).slice(0, MAX_LIGHTS)
	add_to_group("atmosphere")
	mesh = QuadMesh.new()
	layers = HIDDEN_LAYER
	extra_cull_margin = 16384.0
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_mat.shader = load("res://shaders/atmosphere.gdshader")
	_mat.render_priority = -100 # Before glass and rain, which are drawn over it.
	material_override = _mat
	_targets = [_mat, Mats.fetch("glass_rain")]
	var tint := env.volumetric_fog_albedo.srgb_to_linear()
	var sky := (env.sky.sky_material as ProceduralSkyMaterial).sky_horizon_color.srgb_to_linear()
	var ambient := sky * env.ambient_light_energy * env.volumetric_fog_ambient_inject * tint
	var w: Array = data.get("window", [])
	for m in _targets:
		m.set_shader_parameter("moon_col", Vector3.ZERO)
		m.set_shader_parameter("density", env.volumetric_fog_density)
		m.set_shader_parameter("haze", Vector3(ambient.r, ambient.g, ambient.b))
		m.set_shader_parameter("exposure", env.tonemap_exposure)
		m.set_shader_parameter("window_rect", Vector4(w[0], w[1], w[2], w[3]) if w else Vector4.ZERO)
		m.set_shader_parameter("window_z", -float(w[4]) if w else -1000.0)
		m.set_shader_parameter("window_open", w[5] if w else 1.0)
	for l in lights:
		if l is DirectionalLight3D:
			var c := l.light_color.srgb_to_linear() * tint * l.light_energy * l.light_volumetric_fog_energy * PI / gain(l)
			for m in _targets:
				m.set_shader_parameter("moon_col", Vector3(c.r, c.g, c.b))
				m.set_shader_parameter("moon_dir", -l.global_basis.z)
	_mat.set_shader_parameter("wet", 1.0 if data.get("outdoor", false) and not data.get("snow", false) and not data.get("dry", false) else 0.0)
	_mat.set_shader_parameter("rain", 1.0 if data.get("rain", false) else 0.35)
	_mat.set_shader_parameter("puddle_road", 0.62)
	apply_quality()


func apply_quality() -> void:
	var q: int = Game.settings.quality
	for m in _targets:
		m.set_shader_parameter("samples", [3, 5, 8][q])
	_mat.set_shader_parameter("steps", [14, 26, 40][q])
	_mat.set_shader_parameter("nook_samples", [5, 9, 14][q])


func _process(_dt: float) -> void:
	var tint := Color(0.82, 0.86, 1.0).srgb_to_linear()
	var pos := PackedVector4Array()
	var col := PackedVector4Array()
	var dir := PackedVector4Array()
	for l in _lights:
		if not is_instance_valid(l) or not l.is_visible_in_tree() or l.light_energy < 0.001:
			continue
		var spot := l is SpotLight3D
		var c := l.light_color.srgb_to_linear() * tint * l.light_energy * l.light_volumetric_fog_energy * PI
		c /= gain(l)
		var p := l.global_position
		var aim := -l.global_basis.z
		pos.append(Vector4(p.x, p.y, p.z, l.spot_range if spot else l.omni_range))
		col.append(Vector4(c.r, c.g, c.b, l.spot_attenuation if spot else l.omni_attenuation))
		dir.append(Vector4(aim.x, aim.y, aim.z, cos(deg_to_rad(l.spot_angle)) if spot else -2.0))
	var n := pos.size()
	for a in [pos, col, dir]:
		a.resize(MAX_LIGHTS)
	for m in _targets:
		m.set_shader_parameter("light_count", n)
		m.set_shader_parameter("light_pos", pos)
		m.set_shader_parameter("light_col", col)
		m.set_shader_parameter("light_dir", dir)
