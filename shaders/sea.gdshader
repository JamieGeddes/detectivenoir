shader_type spatial;
// Night sea: rolling swell, small ripples and a pale edge on the crests. Works in both renderers.
uniform float swell = 0.13;
uniform vec3 deep : source_color = vec3(0.012, 0.035, 0.055);
uniform vec3 crest : source_color = vec3(0.3, 0.4, 0.46);
uniform float glow = 0.0;
varying vec3 wpos;

float wave(vec2 p, float t) {
	return sin(p.x * 0.55 + t * 0.8) * 0.45 + sin(p.y * 0.8 - t * 0.65 + p.x * 0.2) * 0.35 + sin((p.x + p.y) * 1.4 + t * 1.3) * 0.2;
}

float ripple(vec2 p, float t) {
	return sin(p.x * 4.1 + t * 1.7 + sin(p.y * 2.3)) + sin(p.y * 5.3 - t * 1.4 + sin(p.x * 3.1 + t * 0.4)) + sin((p.x - p.y) * 9.0 + t * 2.3) * 0.5;
}

void vertex() {
	wpos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	VERTEX.y += wave(wpos.xz, TIME) * swell;
}

void fragment() {
	vec2 p = wpos.xz;
	float e = 0.05;
	float near = exp(-length(VERTEX) * 0.05);
	float big = max(swell, 0.03) * 1.1;
	float h = wave(p, TIME) * big + ripple(p, TIME) * 0.012 * near;
	float hx = wave(p + vec2(e, 0.0), TIME) * big + ripple(p + vec2(e, 0.0), TIME) * 0.012 * near;
	float hz = wave(p + vec2(0.0, e), TIME) * big + ripple(p + vec2(0.0, e), TIME) * 0.012 * near;
	vec3 n = normalize(vec3((h - hx) / e, 1.0, (h - hz) / e));
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	float foam = smoothstep(0.62, 0.95, wave(p, TIME) + 0.12 * ripple(p * 1.7, TIME)) * step(0.05, swell);
	vec3 c = mix(deep, crest, foam * 0.5);
	ALBEDO = c; // Colours from uniforms need no conversion in either renderer.
	ROUGHNESS = mix(0.12, 0.7, foam);
	SPECULAR = 0.6;
	EMISSION = deep * glow;
}
