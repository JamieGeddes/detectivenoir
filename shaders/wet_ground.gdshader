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

#include "res://shaders/puddles.gdshaderinc"
void vertex() { wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec2 uv = UV * uv_scale;
	vec3 a = texture(albedo_tex, uv).rgb * tint;
	if (OUTPUT_IS_SRGB) a = pow(a, vec3(2.2)); // the browser renderer hands over undecoded colours
	vec3 arm = texture(arm_tex, uv).rgb;
	float up = smoothstep(0.7, 0.95, (INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).y);
	float lum = dot(a, vec3(0.333));
	float p = puddle_mask(wpos.xz, lum, puddles) * up;
	ALBEDO = a * mix(0.62, 0.3, p);
	if (OUTPUT_IS_SRGB) ALBEDO = pow(ALBEDO, vec3(1.0 / 2.2));
	ROUGHNESS = mix(clamp(arm.g * 0.62, 0.16, 1.0), 0.03, p);
	SPECULAR = 0.6;
	AO = arm.r;
	vec3 nm = texture(normal_tex, uv).rgb;
	nm = mix(nm, vec3(0.5, 0.5, 1.0), p);
	nm.xy += ripples(wpos.xz, TIME) * 0.16 * p * rain;
	NORMAL_MAP = nm;
	NORMAL_MAP_DEPTH = 1.1;
}
