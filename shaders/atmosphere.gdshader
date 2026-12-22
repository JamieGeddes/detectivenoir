shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
// Browser build only: redraws the solid scene with fog, beams and puddle reflections.
#include "res://shaders/atmosphere.gdshaderinc"
#include "res://shaders/puddles.gdshaderinc"
uniform sampler2D screen : hint_screen_texture, filter_linear_mipmap, repeat_disable;
uniform sampler2D depth_tex : hint_depth_texture, filter_nearest, repeat_disable;
uniform float wet = 0.0; // ground that mirrors the scene
uniform float rain = 1.0;
uniform float puddle_road = 0.6;
uniform float puddle_path = 0.4;
uniform int steps = 28;
uniform int nook_samples = 8;

vec3 view_at(vec2 uv, mat4 inv_proj) {
	vec4 p = inv_proj * vec4(vec3(uv, textureLod(depth_tex, uv, 0.0).r) * 2.0 - 1.0, 1.0);
	return p.xyz / p.w;
}

// Soft shade in corners and under furniture. Done here so that fog is laid over it, not under.
float nook_shade(vec2 uv, vec3 v, vec3 n, mat4 inv_proj, vec2 spread) {
	float turn = fract(52.9829189 * fract(dot(uv / fwidth(uv), vec2(0.06711056, 0.00583715)))) * TAU;
	float shut = 0.0;
	for (int i = 0; i < nook_samples; i++) {
		float r = (float(i) + 0.5) / float(nook_samples);
		float a = turn + float(i) * 2.39996;
		vec3 to = view_at(uv + vec2(cos(a), sin(a)) * spread * r, inv_proj) - v;
		float d2 = dot(to, to);
		shut += max(dot(to, n) / sqrt(d2 + 1e-5) - 0.12, 0.0) * max(1.0 - d2 / 0.36, 0.0);
	}
	return clamp(1.0 - shut / float(nook_samples) * 1.5, 0.35, 1.0);
}

vec3 mirror(vec3 from, vec3 dir, float blur, mat4 proj, mat4 inv_proj) {
	float t = 0.12;
	float stride = 0.16;
	for (int i = 0; i < steps; i++) {
		vec3 p = from + dir * t;
		vec4 c = proj * vec4(p, 1.0);
		vec2 uv = c.xy / c.w * 0.5 + 0.5;
		if (c.w < 0.0 || any(lessThan(uv, vec2(0.0))) || any(greaterThan(uv, vec2(1.0)))) return vec3(0.0);
		float behind = view_at(uv, inv_proj).z - p.z;
		if (behind > 0.0 && behind < stride * 1.6 + 0.1) {
			for (int k = 0; k < 4; k++) { // close in on the surface
				stride *= 0.5;
				t += behind > 0.0 ? -stride : stride;
				p = from + dir * t;
				c = proj * vec4(p, 1.0);
				uv = c.xy / c.w * 0.5 + 0.5;
				behind = view_at(uv, inv_proj).z - p.z;
			}
			vec2 e = smoothstep(vec2(0.0), vec2(0.08), uv) * smoothstep(vec2(0.0), vec2(0.08), 1.0 - uv);
			return to_linear(textureLod(screen, uv, blur).rgb) * e.x * e.y * exp(-t * 0.1);
		}
		t += stride;
		stride *= 1.17;
	}
	return vec3(0.0);
}

void vertex() { POSITION = vec4(VERTEX.xy * 2.0, 1.0, 1.0); }

void fragment() {
	vec3 c = to_linear(textureLod(screen, SCREEN_UV, 0.0).rgb);
	vec3 v = view_at(SCREEN_UV, INV_PROJECTION_MATRIX);
	vec3 world = (INV_VIEW_MATRIX * vec4(v, 1.0)).xyz;
	vec3 eye = INV_VIEW_MATRIX[3].xyz;
	vec3 flat_n = normalize(cross(dFdx(world), dFdy(world)));
	if (wet > 0.0 && world.y > -0.05 && world.y < 0.16 && abs(flat_n.y) > 0.9 && length(v) < 30.0) {
		float p = puddle_mask(world.xz, 0.05, world.y < 0.05 ? puddle_road : puddle_path);
		vec3 n = vec3(0.0, 1.0, 0.0);
		n.xz += ripples(world.xz, TIME) * 0.1 * p * rain * smoothstep(14.0, 3.0, length(v));
		n = normalize(n);
		vec3 d = normalize(world - eye);
		vec3 r = normalize(reflect(d, n));
		float fresnel = 0.05 + 0.95 * pow(1.0 - max(dot(-d, n), 0.0), 5.0);
		vec3 m = mirror(v, normalize((VIEW_MATRIX * vec4(r, 0.0)).xyz), mix(3.5, 1.3, p), PROJECTION_MATRIX, INV_PROJECTION_MATRIX);
		c += m * fresnel * mix(0.25, 0.6, p) * wet;
	}
	float dist = length(v);
	if (dist < 20.0) {
		vec3 n = normalize(cross(dFdx(v), dFdy(v)));
		n *= -sign(dot(n, v));
		vec2 spread = min(vec2(PROJECTION_MATRIX[0][0], abs(PROJECTION_MATRIX[1][1])) * 0.25 / -v.z, vec2(0.12));
		c *= mix(nook_shade(SCREEN_UV, v, n, INV_PROJECTION_MATRIX, spread), 1.0, smoothstep(10.0, 20.0, dist));
	}
	vec4 fog = fog_along(eye, (world - eye) / max(dist, 1e-4), dist);
	// The scene arrives with exposure applied, and this pass has it applied again on the way out.
	ALBEDO = to_srgb(c / exposure * fog.a + fog.rgb);
}
