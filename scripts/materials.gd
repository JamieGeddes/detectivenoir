class_name Mats
## Builds every surface from the material names set in Blender.

static var _cache := {}

## name: [scan, metres per tile, tint, roughness multiplier, metallic, normal strength]
const SCANS := {
	"floorboards": ["floorboards", 2.4, Color(0.95, 0.72, 0.52), 0.62, 0.0, 1.0],
	"stage": ["stage", 2.0, Color(0.62, 0.5, 0.42), 0.55, 0.0, 1.0],
	"walnut": ["walnut", 1.0, Color(0.5, 0.29, 0.17), 0.62, 0.0, 1.0],
	"mahogany": ["mahogany", 1.6, Color(0.62, 0.45, 0.4), 0.5, 0.0, 1.0],
	"ceiling": ["ceiling", 1.6, Color(0.9, 0.84, 0.72), 1.0, 0.0, 0.7],
	"plaster_cream": ["plaster", 2.0, Color(0.88, 0.78, 0.6), 1.0, 0.0, 1.0],
	"plaster_green": ["plaster", 2.0, Color(0.32, 0.45, 0.39), 1.0, 0.0, 1.0],
	"plaster_rose": ["plaster", 2.0, Color(0.72, 0.42, 0.42), 1.0, 0.0, 1.0],
	"plaster_red": ["plaster", 2.0, Color(0.42, 0.1, 0.11), 0.9, 0.0, 1.0],
	"plaster_navy": ["plaster", 2.0, Color(0.16, 0.24, 0.55), 0.9, 0.0, 1.0],
	"brick_red": ["brick_red", 1.2, Color(0.72, 0.62, 0.6), 0.75, 0.0, 1.2],
	"brick_dark": ["brick_dark", 1.2, Color(0.75, 0.72, 0.72), 0.75, 0.0, 1.2],
	"brick_brown": ["brick_brown", 1.2, Color(0.5, 0.42, 0.38), 0.75, 0.0, 1.2],
	"concrete": ["concrete", 2.7, Color(0.72, 0.72, 0.74), 0.85, 0.0, 1.0],
	"limestone": ["limestone", 3.0, Color(0.8, 0.76, 0.7), 0.8, 0.0, 1.0],
	"marble": ["marble", 1.5, Color(0.95, 0.88, 0.8), 0.35, 0.0, 0.5],
	"velvet_red": ["velvet", 0.4, Color(0.62, 0.3, 0.32), 1.0, 0.0, 1.0],
	"curtain_red": ["velvet", 0.6, Color(0.6, 0.22, 0.26), 1.0, 0.0, 1.0],
	"leather_brown": ["leather", 0.4, Color(0.72, 0.5, 0.42), 0.8, 0.0, 1.0],
	"painted_blue": ["painted_metal", 1.6, Color(0.8, 0.85, 0.9), 0.8, 0.2, 1.0],
	"rust": ["rust", 1.0, Color(0.24, 0.19, 0.17), 1.0, 0.2, 1.0],
	"corrugated": ["worn_metal", 40.0, Color(0.9, 0.95, 1.0), 0.7, 0.7, 0.0],
	"tread": ["worn_metal", 0.5, Color(0.7, 0.7, 0.75), 0.8, 0.6, 1.2],
	"rock": ["limestone", 2.6, Color(0.34, 0.36, 0.37), 0.6, 0.0, 1.6],
	"white_wall": ["plaster", 1.8, Color(0.92, 0.92, 0.88), 0.9, 0.0, 1.2],
	"flagstone": ["concrete", 2.0, Color(0.5, 0.5, 0.5), 0.7, 0.0, 1.0],
	"crate": ["crate", 1.3, Color(1.0, 0.8, 0.6), 0.9, 0.0, 1.2],
}
## Flat colour over a scan's relief: [scan, metres, colour, roughness, metallic]
const RELIEFS := {
	"leather_green": ["leather", 0.35, Color(0.05, 0.12, 0.08), 0.42, 0.0],
	"painted_green": ["plaster", 1.0, Color(0.09, 0.15, 0.12), 0.38, 0.35],
	"painted_cream": ["plaster", 1.0, Color(0.55, 0.5, 0.4), 0.45, 0.0],
	"gold": ["plaster", 0.5, Color(1.0, 0.77, 0.38), 0.34, 0.92],
	"brass": ["plaster", 0.4, Color(0.88, 0.7, 0.4), 0.28, 0.95],
	"iron": ["plaster", 0.6, Color(0.05, 0.052, 0.06), 0.5, 0.6],
	"steel": ["plaster", 0.5, Color(0.42, 0.43, 0.46), 0.35, 1.0],
	"silk_blue": ["jacquard", 0.3, Color(0.05, 0.16, 0.36), 0.38, 0.0],
	"gown": ["jacquard", 0.25, Color(0.02, 0.24, 0.3), 0.34, 0.15],
	"wool_dark": ["velvet", 0.3, Color(0.03, 0.03, 0.036), 0.9, 0.0],
	"snow": ["plaster", 3.0, Color(0.72, 0.77, 0.86), 0.8, 0.0],
	"comet_blue": ["plaster", 1.4, Color(0.025, 0.075, 0.17), 0.24, 0.2],
	"loco_black": ["plaster", 0.9, Color(0.022, 0.024, 0.028), 0.34, 0.5],
	"copper": ["plaster", 0.4, Color(0.85, 0.42, 0.26), 0.3, 0.95],
	"velvet_blue": ["velvet", 0.4, Color(0.06, 0.12, 0.3), 0.9, 0.0],
	"linen": ["velvet", 0.3, Color(0.7, 0.67, 0.6), 0.95, 0.0],
	"sand": ["plaster", 1.6, Color(0.34, 0.26, 0.16), 0.75, 0.0],
	"grass": ["concrete", 0.7, Color(0.07, 0.1, 0.05), 0.95, 0.0],
	"slate": ["concrete", 1.4, Color(0.07, 0.08, 0.1), 0.5, 0.0],
	"lamp_red": ["plaster", 1.4, Color(0.42, 0.045, 0.035), 0.4, 0.1],
	"rope": ["velvet", 0.05, Color(0.36, 0.28, 0.16), 0.95, 0.0],
	"cat_fur": ["velvet", 0.12, Color(0.03, 0.028, 0.03), 0.65, 0.0],
}
const PLAIN := {
	"bakelite": [Color(0.012, 0.012, 0.014), 0.16, 0.0], "chrome": [Color(0.8, 0.82, 0.85), 0.12, 1.0],
	"rubber": [Color(0.02, 0.02, 0.022), 0.75, 0.0], "paper": [Color(0.72, 0.65, 0.5), 0.95, 0.0],
	"blind": [Color(0.6, 0.53, 0.4), 0.5, 0.0], "leaf": [Color(0.05, 0.14, 0.05), 0.45, 0.0],
	"mirror": [Color(0.9, 0.92, 0.95), 0.03, 1.0], "hair_red": [Color(0.3, 0.065, 0.025), 0.32, 0.0], "glass_black": [Color(0.01, 0.012, 0.016), 0.05, 0.3],
	"white_paint": [Color(0.75, 0.73, 0.68), 0.5, 0.0],
}
const EMIT := {
	"em_warm": [Color(1.0, 0.66, 0.32), 6.0], "em_bulb": [Color(1.0, 0.75, 0.42), 5.0],
	"em_neon_red": [Color(1.0, 0.07, 0.04), 5.0], "em_neon_blue": [Color(0.12, 0.45, 1.0), 5.0],
	"em_neon_gold": [Color(1.0, 0.55, 0.1), 5.0], "em_window": [Color(1.0, 0.6, 0.25), 1.1],
	"em_moon": [Color(0.75, 0.82, 1.0), 2.2], "em_moondust": [Color(0.35, 0.55, 1.0), 3.5],
	"em_cat": [Color(0.75, 0.85, 0.2), 0.8], "em_red": [Color(1.0, 0.1, 0.06), 3.0],
	"em_sapphire": [Color(0.08, 0.25, 1.0), 1.4], "em_green": [Color(0.15, 1.0, 0.3), 2.0],
	"em_shop": [Color(1.0, 0.62, 0.3), 0.28], "em_headlamp": [Color(1.0, 0.92, 0.75), 0.6],
	"em_sign": [Color(1.0, 0.9, 0.7), 1.4], "em_marquee": [Color(1.0, 0.88, 0.66), 0.95],
	"em_moonwin": [Color(0.16, 0.24, 0.42), 0.9],
	"em_fire": [Color(1.0, 0.32, 0.06), 5.0], "em_flame": [Color(1.0, 0.72, 0.3), 7.0],
	"em_exit": [Color(0.2, 1.0, 0.45), 1.6], "em_white": [Color(1.0, 0.95, 0.85), 3.0], "em_beam": [Color(1.0, 0.9, 0.68), 9.0],
}
const DECAL_TILE := {"wallpaper": 1.25, "carpet_deco": 0.7, "carpet_train": 0.8}


static func fetch(n: String) -> Material:
	if not _cache.has(n):
		_cache[n] = _build(n)
	return _cache[n]


static func _tex(path: String) -> Texture2D:
	return load(path) if ResourceLoader.exists(path) else null


static func _scan(m: StandardMaterial3D, scan: String, metres: float, depth := 1.0) -> void:
	var base := "res://assets/textures/%s_" % scan
	m.normal_enabled = depth > 0.0
	m.normal_texture = _tex(base + "normal.jpg")
	m.normal_scale = depth
	var arm := _tex(base + "arm.jpg")
	m.ao_enabled = true
	m.ao_texture = arm
	m.ao_texture_channel = BaseMaterial3D.TEXTURE_CHANNEL_RED
	m.roughness_texture = arm
	m.roughness_texture_channel = BaseMaterial3D.TEXTURE_CHANNEL_GREEN
	m.uv1_scale = Vector3.ONE / metres


static func _wet(scan: String, metres: float, tint: Color, puddles: float) -> ShaderMaterial:
	var s := ShaderMaterial.new()
	s.shader = load("res://shaders/wet_ground.gdshader")
	for k in ["albedo", "normal", "arm"]:
		s.set_shader_parameter(k + "_tex", _tex("res://assets/textures/%s_%s.jpg" % [scan, k]))
	s.set_shader_parameter("uv_scale", 1.0 / metres)
	s.set_shader_parameter("tint", tint)
	s.set_shader_parameter("puddles", puddles)
	return s


static func _shader(file: String) -> ShaderMaterial:
	var s := ShaderMaterial.new()
	s.shader = load("res://shaders/%s.gdshader" % file)
	return s


## Moving water. A pool barely stirs, and glows a little.
static func _sea(calm: bool) -> ShaderMaterial:
	var s := _shader("sea")
	if calm:
		s.set_shader_parameter("swell", 0.012)
		s.set_shader_parameter("deep", Color(0.01, 0.09, 0.1))
		s.set_shader_parameter("glow", 0.35)
	return s


static func _build(n: String) -> Material:
	var m := _surface(n)
	if m is StandardMaterial3D and m.emission_enabled and Atmosphere.needed():
		# WebGL applies the strength before decoding the colour, so undo the difference.
		m.emission_energy_multiplier = pow(m.emission_energy_multiplier, 1.0 / 2.2)
	return m


static func _surface(n: String) -> Material:
	if n.begins_with("skin") and Atmosphere.needed():
		return _shader("skin")
	match n:
		"asphalt_wet": return _wet("asphalt", 3.0, Color(0.7, 0.72, 0.78), 0.62)
		"cobble_wet": return _wet("cobble", 2.2, Color(0.55, 0.55, 0.6), 0.5)
		"paving_wet": return _wet("paving", 1.8, Color(0.6, 0.6, 0.64), 0.4)
		"roof_wet": return _wet("roofing", 2.2, Color(0.9, 0.9, 1.0), 0.62)
		"concrete_wet": return _wet("concrete", 2.7, Color(0.5, 0.5, 0.54), 0.25)
		"cape": return _shader("cape")
		"sea", "pool": return _sea(n == "pool")
		"building": return _shader("building")
		"glass_rain": return _shader("rain_glass")
	var m := StandardMaterial3D.new()
	m.resource_name = n
	if SCANS.has(n):
		var s: Array = SCANS[n]
		_scan(m, s[0], s[1], s[5])
		m.albedo_texture = _tex("res://assets/textures/%s_albedo.jpg" % s[0])
		m.albedo_color = s[2]
		m.roughness = s[3]
		m.metallic = s[4]
		if n.contains("velvet") or n.contains("curtain"):
			m.rim_enabled = true
			m.rim = 0.5
			m.rim_tint = 0.7
			m.cull_mode = BaseMaterial3D.CULL_DISABLED
	elif RELIEFS.has(n):
		var s: Array = RELIEFS[n]
		_scan(m, s[0], s[1], 0.5)
		m.roughness_texture = null
		m.albedo_color = s[2]
		m.roughness = s[3]
		m.metallic = s[4]
		if n in ["silk_blue", "wool_dark", "cat_fur", "gown"]:
			m.rim_enabled = true
			m.rim = 0.4
			m.rim_tint = 0.4
	elif PLAIN.has(n):
		var s: Array = PLAIN[n]
		m.albedo_color = s[0]
		m.roughness = s[1]
		m.metallic = s[2]
		if n in ["leaf", "blind", "paper"]:
			m.cull_mode = BaseMaterial3D.CULL_DISABLED
		if n == "blind":
			m.backlight_enabled = true
			m.backlight = Color(0.25, 0.2, 0.12)
	elif EMIT.has(n):
		m.albedo_color = EMIT[n][0] * 0.4
		m.emission_enabled = true
		m.emission = EMIT[n][0]
		m.emission_energy_multiplier = EMIT[n][1]
		m.roughness = 0.4
	elif n == "em_dial":
		m.albedo_texture = _tex("res://assets/decals/dial.png")
		m.emission_enabled = true
		m.emission_texture = m.albedo_texture
		m.emission_energy_multiplier = 1.5
	elif n == "crystal_glass": # The great lens: clear, with bright edges.
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		m.albedo_color = Color(0.62, 0.82, 0.86, 0.3)
		m.roughness = 0.04
		m.metallic = 0.3
		m.metallic_specular = 1.0
		m.rim_enabled = true
		m.rim = 0.6
		m.cull_mode = BaseMaterial3D.CULL_DISABLED
	elif n in ["crystal", "sapphire"]:
		m.albedo_color = Color(0.9, 0.95, 1.0) if n == "crystal" else Color(0.02, 0.09, 0.62)
		m.roughness = 0.03
		m.metallic = 0.35
		m.metallic_specular = 1.0
		m.clearcoat_enabled = true
		m.emission_enabled = true
		m.emission = Color(1.0, 0.85, 0.6) if n == "crystal" else Color(0.02, 0.14, 1.0)
		m.emission_energy_multiplier = 0.25 if n == "crystal" else 0.1
	elif n.begins_with("glass"):
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		m.roughness = 0.05
		m.metallic_specular = 0.7
		m.cull_mode = BaseMaterial3D.CULL_DISABLED
		m.albedo_color = Color(0.7, 0.8, 0.85, 0.1)
		if n.begins_with("glass_frosted"):
			m.albedo_color = Color(0.4, 0.38, 0.32, 0.88)
			m.roughness = 0.7
			m.emission_enabled = true
			m.emission = Color(1.0, 0.7, 0.4)
			m.emission_energy_multiplier = 1.2 if n.ends_with("warm") else 0.16
		elif n == "glass_green":
			m.albedo_color = Color(0.02, 0.28, 0.13, 0.9)
			m.emission_enabled = true
			m.emission = Color(0.05, 0.55, 0.22)
			m.emission_energy_multiplier = 0.35
		elif n == "glass_dark":
			m.albedo_color = Color(0.02, 0.025, 0.035, 0.85)
	elif n.begins_with("skin"):
		m.vertex_color_use_as_albedo = true
		m.roughness = 0.55
		m.subsurf_scatter_enabled = true
		m.subsurf_scatter_strength = 0.25
		m.subsurf_scatter_skin_mode = true
	elif n.begins_with("c_"):
		var p := n.split("_")
		m.albedo_color = Color.html(p[1])
		m.roughness = float(p[2]) / 100.0
		m.metallic = float(p[3]) / 100.0
		m.cull_mode = BaseMaterial3D.CULL_DISABLED
	elif n.begins_with("d_"):
		var key := n.substr(2)
		m.albedo_texture = _tex("res://assets/decals/%s.png" % key)
		m.roughness = 0.85
		m.cull_mode = BaseMaterial3D.CULL_DISABLED
		if DECAL_TILE.has(key):
			m.uv1_scale = Vector3.ONE / DECAL_TILE[key]
			if key == "wallpaper":
				m.roughness = 0.6
		if key == "backdrop":
			m.emission_enabled = true
			m.emission_texture = m.albedo_texture
			m.emission_energy_multiplier = 0.35
	else:
		push_warning("Unknown material: " + n)
		m.albedo_color = Color.MAGENTA
	return m
