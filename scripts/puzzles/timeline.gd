extends Puzzle
## Slide the dining car clock's times back until its bump lines up with the driver's.

const FAST := 20 ## The answer, in minutes.
const FROM := 630 ## 10.30, in minutes.
const SPAN := 80.0
const BY_CLOCK := [[660, "Card game and music end", true], [700, "BUMP!", false]]
const TRUE_TIME := [[660, "Van door opens", true], [680, "BUMP!", false]]
var back := 0
var _chart := Control.new()
var _read: Label


func setup() -> void:
	title = "What Time Was It Really?"
	tip = "The train only hit the snow once, but the clock and the driver disagree about when. Slide the clock's times until the two bumps line up."
	_chart.custom_minimum_size = Vector2(980, 300)
	_chart.draw.connect(_draw_chart)
	body.add_child(_chart)
	var row := Kit.hbox()
	row.add_child(Kit.button("◀", slide.bind(5), 28))
	_read = Kit.label("", 26, Kit.GOLD)
	_read.custom_minimum_size.x = 420
	_read.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	row.add_child(_read)
	row.add_child(Kit.button("▶", slide.bind(-5), 28))
	body.add_child(row)
	slide(0)


func slide(d: int) -> void:
	if done:
		return
	back = clampi(back + d, -5, 30)
	_read.text = "The clock is right" if back == 0 else "The clock is %d minutes %s" % [absi(back), "fast" if back > 0 else "slow"]
	if d:
		Sfx.play("tick", 1.0, -6.0)
	_chart.queue_redraw()
	if back == FAST:
		win("The bumps line up. When the clock struck eleven, it was really 10.40!")


static func time_text(m: int) -> String:
	return "%d.%02d" % [m / 60, m % 60]


func _x(m: float) -> float:
	return 40.0 + (m - FROM) / SPAN * (_chart.size.x - 80.0)


## Each row: events, minutes to take off, y of the words, y of the dots, heading.
func _rows() -> Array:
	return [[BY_CLOCK, back, 70, 126, "By the dining car clock", 24], [TRUE_TIME, 0, 246, 174, "By the driver's log and the bell recorder", 290]]


func _draw_chart() -> void:
	_chart.draw_rect(Rect2(Vector2.ZERO, _chart.size), Color(0.92, 0.86, 0.7))
	for m in range(FROM, FROM + int(SPAN) + 1, 10):
		for y in [[128, 138], [162, 172]]:
			_chart.draw_line(Vector2(_x(m), y[0]), Vector2(_x(m), y[1]), Kit.INK, 2)
	for row in _rows():
		for e in row[0]:
			var x := _x(e[0] - row[1])
			_chart.draw_line(Vector2(x, row[2] + (8 if row[2] < 150 else -24)), Vector2(x, row[3]), _ink(e), 5)
			_chart.draw_circle(Vector2(x, row[3]), 8, _ink(e))
	_place_words()


func _ink(e: Array) -> Color:
	return Kit.INK if e[2] else Color(0.65, 0.12, 0.1)


func _place_words() -> void:
	for m in range(FROM, FROM + int(SPAN) + 1, 10):
		Kit.words(_chart, "time%d" % m, time_text(m), Vector2(_x(m), 151), 80, 19, Color(0.45, 0.35, 0.2))
	for row in _rows():
		Kit.words(_chart, "row%d" % row[3], row[4], Vector2(14, row[5] - 6), 0, 19, Color(0.45, 0.3, 0.12))
		for e in row[0]:
			Kit.words(_chart, "event%d%s" % [row[3], e[1].left(1)], e[1], Vector2(_x(e[0] - row[1]), row[2] - 6), 300, 21, _ink(e))
