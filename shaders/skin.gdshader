shader_type spatial;
// Browser build only: skin from linear vertex colours, which WebGL would otherwise darken.
void fragment() {
	ALBEDO = pow(COLOR.rgb, vec3(1.0 / 2.2));
	ROUGHNESS = 0.55;
	RIM = 0.15;
	RIM_TINT = 0.8;
}
