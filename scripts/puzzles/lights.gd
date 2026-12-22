extends Puzzle
## Three light levers. Moondust glows under red and blue with no green.

var levels := {"r": 0.0, "g": 0.0, "b": 0.0}


func setup() -> void:
	low = true
	title = "The Lighting Desk"
	tip = "Mix the stage lights. Which colours wake up moondust?"
	var row := Kit.hbox(38)
	for k in [["r", "Red", Color(1, 0.25, 0.2)], ["g", "Green", Color(0.3, 1, 0.35)], ["b", "Blue", Color(0.35, 0.5, 1)]]:
		var col := Kit.vbox(6)
		var l := Kit.label(k[1], 24, k[2])
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		col.add_child(l)
		var s := HSlider.new()
		s.custom_minimum_size = Vector2(210, 36)
		s.max_value = 1.0
		s.step = 0.05
		s.modulate = k[2].lightened(0.4)
		s.value_changed.connect(move.bind(k[0]))
		col.add_child(s)
		row.add_child(col)
	body.add_child(row)


func _grab() -> void:
	body.find_children("*", "HSlider", true, false)[0].grab_focus()


func move(v: float, k: String) -> void:
	if done:
		return
	levels[k] = v
	live.emit(Color(levels.r, levels.g, levels.b))
	if levels.r > 0.7 and levels.b > 0.7 and levels.g < 0.15:
		Sfx.play("magic")
		win("Moondust! Glowing footprints, all across the stage.")
	elif levels.r > 0.7 and levels.g > 0.7 and levels.b < 0.15:
		say("Golden sunshine. Pretty, but nothing's glowing.")
	elif levels.g > 0.7 and levels.b > 0.7 and levels.r < 0.15:
		say("A deep sea green. No moondust yet.")
	elif levels.r > 0.7 and levels.g > 0.7 and levels.b > 0.7:
		say("All three make plain white light.")
