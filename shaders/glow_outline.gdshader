shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never;
// Overlay for clues seen through the Detective's Eye.
uniform float amount = 0.0;
void fragment() {
	float f = pow(1.0 - clamp(dot(NORMAL, VIEW), 0.0, 1.0), 1.4);
	float pulse = 0.85 + 0.15 * sin(TIME * 4.0);
	ALBEDO = vec3(1.0, 0.5, 0.04) * (0.9 + f * 2.2) * pulse;
	if (OUTPUT_IS_SRGB) ALBEDO = pow(ALBEDO, vec3(1.0 / 2.2));
	ALPHA = amount * 0.82;
}
