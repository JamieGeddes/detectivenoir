shader_type spatial;
render_mode cull_disabled, depth_draw_never;
// Window pane with running droplets that bend the lights beyond.
uniform sampler2D screen : hint_screen_texture, filter_linear_mipmap, repeat_disable;
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
#include "res://shaders/atmosphere.gdshaderinc"
#endif
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
vec3 drops(vec2 uv, float s, float sp) {
	vec2 g = uv * vec2(s, s * 0.45);
	float col = floor(g.x);
	g.y += TIME * sp * (0.3 + hash(vec2(col, 2.0))) + hash(vec2(col, 9.0)) * 20.0;
	vec2 id = floor(g), f = fract(g) - 0.5;
	f -= (vec2(hash(id), hash(id + 4.0)) - 0.5) * 0.5;
	f.y *= 2.2;
	float r = 0.08 + 0.13 * hash(id + 1.7);
	float d = smoothstep(r, r * 0.4, length(f)) * step(0.45, hash(id + 6.0));
	return vec3(f * d, d);
}
void fragment() {
	vec3 a = drops(UV, 9.0, 0.25) + drops(UV + 3.3, 19.0, 0.08) + drops(UV + 7.1, 38.0, 0.0);
	vec2 off = -a.xy * 0.22;
	vec3 c = textureLod(screen, SCREEN_UV + off, mix(2.2, 0.0, clamp(a.z, 0.0, 1.0))).rgb;
	ALBEDO = vec3(0.0);
	EMISSION = c * 0.92 + a.z * 0.004;
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	vec3 eye = INV_VIEW_MATRIX[3].xyz;
	vec3 there = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz - eye;
	vec4 fog = fog_along(eye, normalize(there), FOG_END);
	EMISSION = to_srgb((to_linear(c) * 0.92 + a.z * 0.004) / exposure * fog.a + fog.rgb);
#endif
	ROUGHNESS = 0.05;
	SPECULAR = 0.4;
}
