extends Puzzle
## Four tangled ropes run into the pool. Follow the right one from the sack up to its ring.

const RINGS := ["Red", "Blue", "Green", "Yellow"]
const COLOURS := [Color(0.75, 0.2, 0.16), Color(0.2, 0.4, 0.78), Color(0.2, 0.55, 0.3), Color(0.85, 0.68, 0.2)]
const THINGS := ["boot", "sack", "anchor", "pot"]
## For each ring, the columns its rope passes through on the way down. The last is what it is tied to.
const PATHS := [[0, 1, 2, 3, 2], [1, 0, 0, 1, 3], [2, 3, 3, 2, 1], [3, 2, 1, 0, 0]]
const ANSWER := 2
var _view := Control.new()
var _pulled := -1


func setup() -> void:
	title = "Down in the Pool"
	tip = "Four ropes, all in a tangle. One of them is tied to that lumpy sack. Which ring should I pull?"
	_view.custom_minimum_size = Vector2(700, 460)
	_view.draw.connect(_draw_view)
	var row := Kit.hbox(50)
	for i in 4:
		var b := Kit.button(RINGS[i], pick.bind(i), 24)
		b.custom_minimum_size.x = 120
		row.add_child(b)
	body.add_child(row)
	body.add_child(_view)


func _x(col: float) -> float:
	return 95.0 + col * 170.0


## The line a rope takes: smooth from one column to the next.
func _line(i: int) -> PackedVector2Array:
	var pts := PackedVector2Array()
	var rows: int = PATHS[i].size() - 1
	for k in rows:
		for s in 12:
			var t := s / 12.0
			pts.append(Vector2(lerpf(_x(PATHS[i][k]), _x(PATHS[i][k + 1]), smoothstep(0, 1, t)), (k + t) / rows * 360.0))
	pts.append(Vector2(_x(PATHS[i][-1]), 360))
	return pts


func pick(i: int) -> void:
	if done:
		return
	_pulled = i
	_view.queue_redraw()
	if i == ANSWER:
		Sfx.play("creak")
		win("Heavy! Up it comes...")
		return
	Sfx.play("clunk", 0.8, -4.0)
	say({"boot": "One old boot, full of crab. The crab would like it back.", "anchor": "An anchor. It isn't going anywhere, which is rather the point of them.", "pot": "A lobster pot. The lobster looks surprised."}[THINGS[PATHS[i][-1]]])


func _draw_view() -> void:
	_view.draw_rect(Rect2(Vector2.ZERO, _view.size), Color(0.05, 0.13, 0.17))
	_view.draw_rect(Rect2(0, 330, _view.size.x, 130), Color(0.04, 0.2, 0.26))
	var lines := []
	for i in 4:
		lines.append(_line(i))
	# One stretch at a time, so that no rope lies on top all the way down.
	for k in PATHS[0].size() - 1:
		for n in 4:
			var i := (n + k) % 4
			var part: PackedVector2Array = lines[i].slice(maxi(0, k * 12 - 1), k * 12 + 14) # A little overlap hides the joins.
			_view.draw_polyline(part, Color(0.03, 0.05, 0.07), 20, true)
			_view.draw_polyline(part, Color(0.78, 0.68, 0.5) if _pulled != i else Color(1.0, 0.88, 0.55), 11, true)
	for i in 4:
		_view.draw_arc(Vector2(_x(i), 4), 20, 0, TAU, 30, COLOURS[i], 9, true)
	for c in 4:
		_thing(THINGS[c], Vector2(_x(c), 398))


func _thing(k: String, p: Vector2) -> void:
	var ink := Color(0.62, 0.66, 0.62)
	match k:
		"boot":
			_view.draw_colored_polygon([p + Vector2(-22, -38), p + Vector2(8, -38), p + Vector2(10, 4), p + Vector2(38, 14), p + Vector2(40, 34), p + Vector2(-24, 34)], ink)
		"sack":
			for q in [[0, 6, 36], [-16, 14, 26], [16, 14, 26]]:
				_view.draw_circle(p + Vector2(q[0], q[1]), q[2], Color(0.72, 0.6, 0.4))
			_view.draw_colored_polygon([p + Vector2(-10, -24), p + Vector2(10, -24), p + Vector2(18, -42), p + Vector2(-18, -42)], Color(0.72, 0.6, 0.4))
		"anchor":
			_view.draw_line(p + Vector2(0, -36), p + Vector2(0, 36), ink, 8)
			_view.draw_line(p + Vector2(-18, -18), p + Vector2(18, -18), ink, 7)
			_view.draw_arc(p + Vector2(0, 4), 32, 0.2, PI - 0.2, 24, ink, 8, true)
		"pot":
			for q in 5:
				_view.draw_line(p + Vector2(-36 + q * 18, 34), p + Vector2(-26 + q * 13, -30), ink, 4)
			for q in 4:
				_view.draw_line(p + Vector2(-36 + q * 3, 34 - q * 21), p + Vector2(36 - q * 3, 34 - q * 21), ink, 4)
