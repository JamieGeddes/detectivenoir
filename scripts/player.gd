class_name Player
extends CharacterBody3D
## First-person detective: walking, looking, torch and interaction ray.

signal focus_changed(target: Node)

const REACH := 2.6
const STEP := 0.38 ## Tallest kerb or stair the player can walk up.
var enabled := false
var target: Node = null
var cam := Camera3D.new()
var torch := SpotLight3D.new()
var surface := "wood"
var raised := [] ## [height, surface] for a stage or similar above the main floor.
var _pitch := 0.0
var _bob := 0.0
var _fov := 72.0
var _step_lag := 0.0
var _climbing := 0.0


func _ready() -> void:
	collision_layer = 4
	collision_mask = 1 | 8
	floor_snap_length = 0.35
	var shape := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.27
	cap.height = 1.72
	shape.shape = cap
	shape.position.y = 0.86
	add_child(shape)
	cam.position.y = 1.62
	cam.near = 0.04
	cam.far = 160.0
	cam.fov = _fov
	add_child(cam)
	torch.light_color = Color(1.0, 0.9, 0.72)
	torch.spot_range = 16.0
	torch.spot_angle = 27.0
	torch.spot_angle_attenuation = 0.7
	torch.shadow_enabled = true
	torch.light_energy = 5.0 * Atmosphere.gain(torch)
	torch.light_volumetric_fog_energy = 0.6
	torch.visible = false
	torch.top_level = true
	add_child(torch)


func place(pos: Vector3, yaw_deg: float) -> void:
	global_position = pos
	velocity = Vector3.ZERO
	_step_lag = 0.0
	rotation.y = deg_to_rad(yaw_deg)
	_pitch = 0.0
	cam.rotation.x = 0.0


func _unhandled_input(e: InputEvent) -> void:
	if enabled and e is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		_look(-e.relative * 0.0022 * Game.settings.sensitivity)


func _look(d: Vector2) -> void:
	rotate_y(d.x)
	_pitch = clampf(_pitch + d.y, -1.45, 1.45)


func face(point: Vector3, time := 0.6) -> void:
	var d := point - cam.global_position
	var yaw := atan2(-d.x, -d.z)
	var t := create_tween().set_parallel().set_trans(Tween.TRANS_SINE)
	t.tween_property(self, "rotation:y", rotation.y + wrapf(yaw - rotation.y, -PI, PI), time)
	t.tween_property(self, "_pitch", atan2(d.y, Vector2(d.x, d.z).length()), time)


func zoom(fov: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(cam, "fov", fov, 0.7)


func _physics_process(dt: float) -> void:
	var v := Vector2.ZERO
	var run := false
	if enabled:
		v = Input.get_vector("left", "right", "fwd", "back")
		run = Input.is_action_pressed("run")
		var stick := Vector2(Input.get_joy_axis(0, JOY_AXIS_RIGHT_X), Input.get_joy_axis(0, JOY_AXIS_RIGHT_Y))
		if stick.length() > 0.15:
			_look(-stick * dt * 2.4 * Game.settings.sensitivity)
	var want := (transform.basis * Vector3(v.x, 0, v.y)) * (4.0 if run else 2.35)
	velocity.x = lerpf(velocity.x, want.x, 1.0 - exp(-10.0 * dt))
	velocity.z = lerpf(velocity.z, want.z, 1.0 - exp(-10.0 * dt))
	velocity.y = velocity.y - 14.0 * dt if not is_on_floor() else -0.5
	_climb(dt)
	move_and_slide()
	var speed := Vector2(velocity.x, velocity.z).length()
	if speed > 0.4 and is_on_floor():
		var before := _bob
		_bob += dt * speed * 2.05
		if floorf(before / PI) != floorf(_bob / PI):
			Sfx.step(underfoot())


func underfoot() -> String:
	return raised[1] if raised and global_position.y > raised[0] else surface


## Lift the player on to kerbs and stairs that a round-bottomed capsule would snag on.
func _climb(dt: float) -> void:
	var flat := Vector3(velocity.x, 0, velocity.z)
	_climbing -= dt
	if not (is_on_floor() or _climbing > 0.0) or flat.length() < 0.1 or not test_move(global_transform, flat * dt):
		return
	var ahead := flat.normalized() * maxf(flat.length() * dt, 0.06)
	var up := global_transform.translated(Vector3.UP * STEP)
	if test_move(global_transform, Vector3.UP * STEP) or test_move(up, ahead):
		return
	# A capsule set down on the edge would slide off, so go by the ground just beyond it.
	var over := up.origin + ahead + flat.normalized() * 0.3
	var ray := PhysicsRayQueryParameters3D.create(over, over + Vector3.DOWN * (STEP + 0.1), collision_mask)
	var ground := get_world_3d().direct_space_state.intersect_ray(ray)
	if ground.is_empty() or ground.normal.y < 0.7:
		return
	var rise: float = ground.position.y + 0.01 - global_position.y
	if rise > 0.012 and rise <= STEP:
		global_position += Vector3.UP * rise + ahead
		velocity.y = 0.0
		_climbing = 0.2
		_step_lag -= rise


func _process(dt: float) -> void:
	_step_lag = lerpf(_step_lag, 0.0, 1.0 - exp(-14.0 * dt))
	cam.rotation.x = _pitch
	var amp: float = 0.018 if Game.settings.bob else 0.0
	var speed := clampf(Vector2(velocity.x, velocity.z).length() / 3.0, 0.0, 1.0)
	cam.position.y = 1.62 + _step_lag + sin(_bob * 2.0) * amp * speed
	cam.position.x = cos(_bob) * amp * 0.6 * speed
	var goal := cam.global_transform.translated_local(Vector3(0.16, -0.14, 0.0))
	torch.global_transform = torch.global_transform.interpolate_with(goal, 1.0 - exp(-14.0 * dt)).orthonormalized()
	_scan()


func toggle_torch() -> void:
	if Game.flag("torch"):
		torch.visible = not torch.visible
		Sfx.play("click")


func _scan() -> void:
	var hit: Node = null
	if enabled:
		var space := get_world_3d().direct_space_state
		var o := cam.global_position
		# A centre ray plus a small ring makes little objects forgiving to aim at.
		for off in [Vector2.ZERO, Vector2(0.03, 0), Vector2(-0.03, 0), Vector2(0, 0.03), Vector2(0, -0.03)]:
			var dir: Vector3 = -cam.global_basis.z + cam.global_basis.x * off.x + cam.global_basis.y * off.y
			var q := PhysicsRayQueryParameters3D.create(o, o + dir.normalized() * REACH, 3)
			var r := space.intersect_ray(q)
			if r and r.collider.has_meta("spot"):
				hit = r.collider
				break
	if hit != target:
		target = hit
		focus_changed.emit(hit)
