shader_type spatial;
// Distant tower: brick-toned walls with a grid of softly lit windows.
varying vec3 wpos;
varying vec3 wn;
float hash(vec2 p) { return fract(sin(dot(p, vec2(41.3, 289.1))) * 45758.5453); }
void vertex() {
	wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	wn = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz);
}
void fragment() {
	vec2 q = abs(wn.x) > 0.5 ? wpos.zy : wpos.xy;
	vec2 g = q / vec2(0.95, 1.5);
	vec2 id = floor(g), f = fract(g);
	float side = step(abs(wn.y), 0.5);
	float win = step(0.24, f.x) * step(f.x, 0.76) * step(0.22, f.y) * step(f.y, 0.8) * side;
	float bar = step(abs(f.y - 0.52), 0.02) + step(abs(f.x - 0.5), 0.02);
	float h = hash(id + floor(wpos.z * abs(wn.z) * 0.2) * 3.0);
	float lit = step(0.7, h) * win * (1.0 - clamp(bar, 0.0, 1.0));
	vec3 warm = mix(vec3(1.0, 0.62, 0.25), vec3(0.75, 0.85, 1.0), step(0.95, h));
	ALBEDO = mix(vec3(0.035, 0.034, 0.042), vec3(0.01, 0.012, 0.02), win);
	ROUGHNESS = mix(0.9, 0.25, win);
	EMISSION = warm * lit * (0.25 + 0.75 * hash(id + 5.0)) * (0.55 + 0.45 * f.y) * 1.3;
	if (OUTPUT_IS_SRGB) {
		ALBEDO = pow(ALBEDO, vec3(1.0 / 2.2));
		EMISSION = pow(EMISSION, vec3(1.0 / 2.2));
	}
}
