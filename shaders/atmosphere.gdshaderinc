// Browser build only: fog, light beams and wet reflections that Godot's WebGL renderer lacks.
// The scattering follows Godot's own volumetric fog, but solves each light along the view ray.
const int MAX_LIGHTS = 28;
const float FOG_END = 38.0;
const float PHASE_G = 0.35;
uniform vec4 light_pos[MAX_LIGHTS]; // world position, range
uniform vec4 light_col[MAX_LIGHTS]; // linear colour x strength, distance falloff
uniform vec4 light_dir[MAX_LIGHTS]; // aim, cosine of the cone angle (-2 for a bulb)
uniform int light_count = 0;
uniform int samples = 5;
uniform float density = 0.01;
uniform vec3 haze = vec3(0.0); // ambient light held in the fog
uniform vec3 moon_col = vec3(0.0);
uniform vec3 moon_dir = vec3(0.0, -1.0, 0.0);
uniform float exposure = 1.0;
uniform vec4 window_rect = vec4(0.0); // left, right, bottom, top
uniform float window_z = -1000.0; // lights beyond this only shine in through the window
uniform float window_open = 1.0;

vec3 to_linear(vec3 c) { return mix(pow((c + 0.055) / 1.055, vec3(2.4)), c / 12.92, lessThan(c, vec3(0.04045))); }
vec3 to_srgb(vec3 c) { return mix(1.055 * pow(max(c, vec3(0.0)), vec3(1.0 / 2.4)) - 0.055, c * 12.92, lessThan(c, vec3(0.0031308))); }

float phase(float c) { return 0.0795775 * (1.0 - PHASE_G * PHASE_G) / pow(1.0 + PHASE_G * PHASE_G - 2.0 * PHASE_G * c, 1.5); }

// Narrow lo..hi to the part of the ray inside a spotlight's cone.
void clip_cone(vec3 w, vec3 d, vec3 aim, float cosine, inout float lo, inout float hi) {
	float c2 = cosine * cosine;
	float da = dot(d, aim), wa = dot(w, aim);
	float a = da * da - c2;
	float b = da * wa - c2 * dot(d, w);
	float c = wa * wa - c2 * dot(w, w);
	float disc = b * b - a * c;
	if (abs(a) < 1e-5) return;
	if (disc < 0.0) {
		if (a < 0.0) hi = lo;
		return;
	}
	float q = sqrt(disc);
	float r0 = min((-b - q) / a, (-b + q) / a), r1 = max((-b - q) / a, (-b + q) / a);
	if (a < 0.0) {
		lo = max(lo, r0);
		hi = min(hi, r1);
	} else if (da > 0.0) {
		lo = max(lo, r1);
	} else {
		hi = min(hi, r0);
	}
	if (wa + da * (lo + hi) * 0.5 < 0.0) hi = lo;
}

// rgb: light scattered towards the eye. a: how much of the background survives.
vec4 fog_along(vec3 eye, vec3 d, float dist) {
	float end = min(dist, FOG_END);
	vec3 total = vec3(0.0);
	for (int i = 0; i < light_count; i++) {
		vec3 l = light_pos[i].xyz;
		float range = light_pos[i].w;
		vec3 w = eye - l;
		float mid = -dot(w, d);
		float gap2 = max(dot(w, w) - mid * mid, 0.0);
		float h2 = range * range - gap2;
		if (h2 <= 0.0) continue;
		float lo = max(mid - sqrt(h2), 0.0), hi = min(mid + sqrt(h2), end);
		if (hi <= lo) continue;
		float cone = light_dir[i].w;
		if (cone > -1.5) {
			clip_cone(w, d, light_dir[i].xyz, cone, lo, hi);
			if (hi <= lo) continue;
		}
		// Spread samples evenly by angle as seen from the light, where the brightness is.
		float gap = sqrt(gap2 + 0.0025);
		float a0 = atan((lo - mid) / gap), a1 = atan((hi - mid) / gap);
		float da = (a1 - a0) / float(samples);
		float sum = 0.0;
		for (int s = 0; s < samples; s++) {
			float off = gap * tan(a0 + da * (float(s) + 0.5));
			float t = mid + off;
			vec3 p = eye + d * t;
			vec3 v = p - l;
			float r = max(length(v), 0.05);
			float nd = r / range;
			nd *= nd;
			nd = max(1.0 - nd * nd, 0.0);
			float f = nd * nd * pow(r, -light_col[i].w);
			if (cone > -1.5) {
				float rim = max(0.0001, (1.0 - max(dot(v / r, light_dir[i].xyz), cone)) / (1.0 - cone));
				f *= 1.0 - pow(rim, 0.6);
			}
			if (l.z < window_z && p.z > window_z) {
				vec2 g = mix(l.xy, p.xy, (window_z - l.z) / (p.z - l.z));
				vec2 e = smoothstep(vec2(-0.7), vec2(0.4), g - window_rect.xz) * smoothstep(vec2(-0.7), vec2(0.4), window_rect.yw - g);
				f *= e.x * e.y * window_open;
			}
			sum += f * phase(dot(-v / r, d)) * exp(-density * t) * (off * off + gap * gap) / gap;
		}
		total += light_col[i].rgb * sum * da;
	}
	float through = exp(-density * end);
	return vec4(total * density + (haze + moon_col * phase(dot(d, -moon_dir))) * (1.0 - through), through);
}
