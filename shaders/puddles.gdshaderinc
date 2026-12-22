// Where puddles lie and how rain disturbs them. Shared so reflections line up with the ground.
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vnoise(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
vec2 ripples(vec2 p, float time) {
	vec2 n = vec2(0.0);
	for (int k = 0; k < 3; k++) {
		vec2 q = p * (3.0 + float(k)) + float(k) * 17.3;
		vec2 c = floor(q);
		float h = hash(c);
		float t = fract(time * (0.8 + h * 0.5) + h * 9.0);
		vec2 d = fract(q) - 0.5 - (vec2(hash(c + 3.1), hash(c + 7.7)) - 0.5) * 0.4;
		float r = length(d);
		n += normalize(d + 1e-4) * sin((r - t * 0.45) * 55.0) * smoothstep(0.06, 0.0, abs(r - t * 0.45)) * (1.0 - t);
	}
	return n;
}
float puddle_mask(vec2 p, float lum, float amount) {
	float n = vnoise(p * 0.45) * 0.65 + vnoise(p * 1.3 + 9.0) * 0.35;
	return smoothstep(0.62, 0.42, n + lum * 0.35 + (1.0 - amount) * 0.4);
}
