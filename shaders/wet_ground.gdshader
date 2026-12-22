shader_type spatial;
// Rain-soaked ground: scanned surface, noise-driven puddles and drop ripples.
uniform sampler2D albedo_tex : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D normal_tex : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D arm_tex : filter_linear_mipmap_anisotropic, repeat_enable;
uniform float uv_scale = 0.4;
uniform vec3 tint : source_color = vec3(1.0);
uniform float puddles = 0.5;
uniform float rain = 1.0;
varying vec3 wpos;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vnoise(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
vec2 ripples(vec2 p) {
	vec2 n = vec2(0.0);
	for (int k = 0; k < 3; k++) {
		vec2 q = p * (3.0 + float(k)) + float(k) * 17.3;
		vec2 c = floor(q);
		float h = hash(c);
		float t = fract(TIME * (0.8 + h * 0.5) + h * 9.0);
		vec2 d = fract(q) - 0.5 - (vec2(hash(c + 3.1), hash(c + 7.7)) - 0.5) * 0.4;
		float r = length(d);
		n += normalize(d + 1e-4) * sin((r - t * 0.45) * 55.0) * smoothstep(0.06, 0.0, abs(r - t * 0.45)) * (1.0 - t);
	}
	return n;
}
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 uv = UV * uv_scale;
	vec3 a = texture(albedo_tex, uv).rgb * tint;
	vec3 arm = texture(arm_tex, uv).rgb;
	float n = vnoise(wpos.xz * 0.45) * 0.65 + vnoise(wpos.xz * 1.3 + 9.0) * 0.35;
	float up = smoothstep(0.7, 0.95, (INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).y);
	float lum = dot(a, vec3(0.333));
	float p = smoothstep(0.62, 0.42, n + lum * 0.35 + (1.0 - puddles) * 0.4) * up;
	ALBEDO = a * mix(0.62, 0.3, p);
	ROUGHNESS = mix(clamp(arm.g * 0.62, 0.16, 1.0), 0.03, p);
	SPECULAR = 0.6;
	AO = arm.r;
	vec3 nm = texture(normal_tex, uv).rgb;
	nm = mix(nm, vec3(0.5, 0.5, 1.0), p);
	nm.xy += ripples(wpos.xz) * 0.16 * p * rain;
	NORMAL_MAP = nm;
	NORMAL_MAP_DEPTH = 1.1;
}
