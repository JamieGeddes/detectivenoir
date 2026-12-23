class_name Actor
extends Node3D
## A suspect: breathes, blinks, watches the player and moves their mouth when talking.

var who := ""
var spot := {}
var talking := false
var watch: Node3D
var _head: Node3D
var _lids: Node3D
var _mouth: MeshInstance3D
var _body: Node3D
var _blink := 2.0
var _t := randf() * 9.0


func setup(id: String) -> void:
	who = id
	var src: Node = load("res://assets/models/%s.glb" % Story.INFO.cast).instantiate()
	for part in ["body", "head"]:
		var n: Node3D = src.find_child("%s_%s" % [id, part], true, false)
		n.get_parent().remove_child(n)
		n.owner = null
		add_child(n)
		if part == "head":
			_head = n
		else:
			_body = n
	src.free()
	_lids = _head.find_child(id + "_lids", true, false)
	_mouth = _head.find_child(id + "_mouth", true, false)
	_lids.visible = false
	Level.dress(self)
	var body := StaticBody3D.new()
	var cs := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.34
	cap.height = 1.8
	cs.shape = cap
	cs.position.y = 0.9
	body.add_child(cs)
	body.collision_layer = 3
	add_child(body)
	body.set_meta("actor", self)


func collider() -> StaticBody3D:
	return get_children().filter(func(c): return c is StaticBody3D)[0]


func face_point() -> Vector3:
	return _head.global_position + Vector3(0, 0.0, 0)


func _process(dt: float) -> void:
	_t += dt
	_body.scale = Vector3(1.0 + sin(_t * 1.7) * 0.004, 1.0 + sin(_t * 1.7) * 0.0025, 1.0 + sin(_t * 1.7) * 0.007)
	_blink -= dt
	_lids.visible = _blink < 0.13
	if _blink < 0.0:
		_blink = randf_range(1.8, 5.0)
	var open := absf(sin(_t * 11.0)) * (0.6 + 0.4 * sin(_t * 5.3)) if talking else 0.0
	_mouth.set_blend_shape_value(0, lerpf(_mouth.get_blend_shape_value(0), open, 0.4))
	var yaw := sin(_t * 0.4) * 0.12
	var pitch := sin(_t * 0.63) * 0.02
	if watch:
		var d := to_local(watch.global_position) - _head.position
		if Vector2(d.x, d.z).length() < 5.5 and absf(atan2(d.x, d.z)) < 1.5:
			yaw = clampf(atan2(d.x, d.z), -0.95, 0.95)
			pitch = clampf(-atan2(d.y, Vector2(d.x, d.z).length()), -0.35, 0.35)
	if talking:
		pitch += sin(_t * 4.0) * 0.025
	_head.rotation.y = lerp_angle(_head.rotation.y, yaw, 1.0 - exp(-4.0 * dt))
	_head.rotation.x = lerp_angle(_head.rotation.x, pitch, 1.0 - exp(-4.0 * dt))
