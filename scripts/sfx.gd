extends Node
## Autoload: sound effects, footsteps, ambience and music with cross-fades.

var _pool: Array[AudioStreamPlayer] = []
var _amb := AudioStreamPlayer.new()
var _music := AudioStreamPlayer.new()
var _next := 0


func _ready() -> void:
	for b in ["Music", "Ambience"]:
		AudioServer.add_bus()
		AudioServer.set_bus_name(AudioServer.bus_count - 1, b)
	for i in 10:
		var p := AudioStreamPlayer.new()
		add_child(p)
		_pool.append(p)
	_amb.bus = "Ambience"
	_music.bus = "Music"
	add_child(_amb)
	add_child(_music)
	apply()


func apply() -> void:
	AudioServer.set_bus_volume_db(0, linear_to_db(maxf(Game.settings.volume, 0.0001)))
	AudioServer.set_bus_volume_db(AudioServer.get_bus_index("Music"), linear_to_db(maxf(Game.settings.music, 0.0001)))


func _stream(n: String) -> AudioStream:
	for ext in ["ogg", "wav"]:
		var p := "res://assets/audio/%s.%s" % [n, ext]
		if ResourceLoader.exists(p):
			return load(p)
	return null


func play(n: String, pitch := 1.0, db := 0.0) -> void:
	var s := _stream(n)
	if s:
		var p := _pool[_next]
		_next = (_next + 1) % _pool.size()
		p.stream = s
		p.pitch_scale = pitch
		p.volume_db = db
		p.play()


func step(surface: String) -> void:
	play("step_" + surface, randf_range(0.88, 1.12), -13.0)


func blip(pitch: float) -> void:
	play("blip", pitch * randf_range(0.9, 1.12), -17.0)


func scene(music: String, ambience: String, ambience_db: float) -> void:
	_fade(_music, music, -9.0)
	_fade(_amb, ambience, ambience_db)


func _fade(p: AudioStreamPlayer, n: String, db: float) -> void:
	var s := _stream(n) if n != "" else null
	if s and p.stream == s and p.playing:
		create_tween().tween_property(p, "volume_db", db, 1.0)
		return
	var t := create_tween()
	if p.playing:
		t.tween_property(p, "volume_db", -60.0, 0.7)
	t.tween_callback(func():
		p.stop()
		if s:
			if s is AudioStreamOggVorbis:
				s.loop = true
			p.stream = s
			p.volume_db = -40.0
			p.play())
	if s:
		t.tween_property(p, "volume_db", db, 1.5)
