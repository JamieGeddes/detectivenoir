shader_type spatial;
render_mode cull_disabled;
// Black outside, crimson lining.
void fragment() {
	ALBEDO = FRONT_FACING ? vec3(0.15, 0.006, 0.014) : vec3(0.012, 0.012, 0.016);
	if (OUTPUT_IS_SRGB) ALBEDO = pow(ALBEDO, vec3(1.0 / 2.2));
	ROUGHNESS = FRONT_FACING ? 0.35 : 0.8;
	RIM = 0.4;
}
