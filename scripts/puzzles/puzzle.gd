class_name Puzzle
extends Control
## Base for puzzle overlays: a titled panel, a tip, and solved / closed signals.

signal solved
signal closed
signal live(value: Variant)

var title := ""
var tip := ""
var low := false
var side := false
var done := false
var body: VBoxContainer
var _tip: Label


static func make(id: String) -> Puzzle:
	var p: Puzzle = load("res://scripts/puzzles/%s.gd" % id).new()
	return p


func _ready() -> void:
	theme = Kit.theme()
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var panel := PanelContainer.new()
	body = Kit.vbox(16)
	panel.add_child(body)
	setup()
	var head := Kit.label(title, 34, Kit.GOLD, "Limelight-Regular")
	head.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_tip = Kit.label(tip, 21)
	_tip.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	Kit.wrap(_tip, 400 if side else 560)
	body.add_child(head)
	body.move_child(head, 0)
	body.add_child(_tip)
	body.move_child(_tip, 1)
	body.add_child(Kit.button("Step back  (H for a hint)", func(): closed.emit(), 20))
	add_child(Kit.centred(panel, 0.97 if low else 0.5))
	if side:
		panel.anchor_left = 0.79
		panel.anchor_right = 0.79
	_grab.call_deferred()


func _grab() -> void:
	for b in body.find_children("*", "Button", true, false):
		if b.focus_mode != FOCUS_NONE and not b.text.begins_with("Step back"):
			b.grab_focus()
			return


func setup() -> void:
	pass


func say(s: String) -> void:
	_tip.text = s


func win(message := "") -> void:
	if done:
		return
	done = true
	if message != "":
		say(message)
	Sfx.play("success", 1.0, -4.0)
	for b in body.find_children("*", "Button", true, false):
		b.disabled = true
	await get_tree().create_timer(1.3).timeout
	solved.emit()
