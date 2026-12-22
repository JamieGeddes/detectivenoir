shader_type canvas_item;
// Final grade: vignette, film grain, and the monochrome "Detective's Eye" that keeps gold.
uniform sampler2D screen : hint_screen_texture, filter_linear, repeat_disable;
uniform float noir = 0.0;
uniform float keep_gold = 1.0;
uniform float grain = 0.035;
float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void fragment() {
	vec3 c = texture(screen, SCREEN_UV).rgb;
	float l = dot(c, vec3(0.32, 0.55, 0.13));
	float gold = smoothstep(0.16, 0.34, c.r - c.b) * smoothstep(0.22, 0.4, c.g) * keep_gold;
	vec3 bw = vec3(smoothstep(-0.02, 0.92, l)) * vec3(1.0, 0.99, 0.965);
	c = mix(c, mix(bw, vec3(1.12, 0.76, 0.26) * (0.25 + l), gold), noir);
	vec2 d = SCREEN_UV - 0.5;
	c *= 1.0 - dot(d, d) * (0.75 + noir * 0.7);
	c += (hash(SCREEN_UV * 900.0 + fract(TIME) * 61.0) - 0.5) * (grain + noir * 0.03);
	COLOR = vec4(c, 1.0);
}
