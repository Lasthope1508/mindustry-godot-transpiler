extends RefCounted
class_name SourceRendererState

# Renderer field reads (N2612, batch C8-27
# SLOT-A2 -- Tier A). Six pure accessors of
# Renderer.java. Renderer is a live object,
# but these six methods only read fields
# (landTime/camerascale/targetscale/
# launching) -- the frame supplies the field
# values already read, and the GD functions
# are pure. Function order follows the Java
# order (257 -> 545).

# Java float fields are float32; GD floats are double, so
# shake/scale/land results are rounded through a float32
# round-trip to pin the Java precision.
static func _renderer_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]

# Java Math.max propagates NaN; GD maxf does not guarantee
# that, so the shake update mirrors it explicitly.
static func _renderer_math_max(a: float, b: float) -> float:
	if is_nan(a) or is_nan(b):
		return NAN
	return a if a >= b else b

# Renderer.shake(float, float) (Renderer.java:85-89, N2700):
# Frame: pure float state; arc Mathf.clamp(v, 0, 100) is
# max(min(v, 100), 0); shakeReduction divides the UPDATED
# fields, so zero shakeTime gives inf/NaN like Java. Stem
# renderer_camera_shake: renderer_shake hits a field
# consumer. No drawing.
static func source_renderer_camera_shake_state(shake_intensity: float, shake_time: float, intensity: float, duration: float) -> Dictionary:
	var clamped: float = _renderer_math_max(minf(intensity, 100.0), 0.0)
	var new_intensity: float = _renderer_f32(_renderer_math_max(shake_intensity, clamped))
	var new_time: float = _renderer_f32(_renderer_math_max(shake_time, duration))
	return {"shake_intensity": new_intensity, "shake_time": new_time, "shake_reduction": _renderer_f32(new_intensity / new_time)}

# Renderer.addEnvRenderer(int, Runnable) (Renderer.java:91-93, N2700):
# Frame: descriptor list; the Runnable is a token stored by
# identity in an {env, renderer} descriptor (the EnvRenderer
# fields), never invoked; input list never mutated.
static func source_renderer_add_env_renderer_state(env_renderers: Array, mask: int, render: Variant) -> Dictionary:
	var result: Array = env_renderers.duplicate()
	var descriptor: Dictionary = {"env": mask, "renderer": render}
	result.append(descriptor)
	return {"env_renderers": result, "env_renderer": descriptor}

# Renderer.addCustomBackground(String, Runnable)
# (Renderer.java:95-97, N2700):
# Frame: registry Dictionary; ObjectMap.put overwrites an
# existing name; the Runnable token is stored by identity,
# never invoked; input never mutated.
static func source_renderer_add_custom_background_state(custom_backgrounds: Dictionary, name: String, render: Variant) -> Dictionary:
	var result: Dictionary = custom_backgrounds.duplicate()
	result[name] = render
	return {"custom_backgrounds": result, "name": name}


# Renderer.init() (Renderer.java:99-129, N2945):
# Frame: descriptor atlas/event-listener ops
# (main-thread confirmed precedent). Planets
# constructs first and overwrites the old
# token; the bloom setting defaults true when
# absent and only then setupBloom runs; env
# renderers init before sixteen bubble and
# twelve splash atlas finds in Java order, a
# missing region taking the error region or
# throwing the arc message with earlier slots
# kept. Fluid frames load, then the client
# listener, the clouds asset loaded callback
# and the world listener register in order,
# listeners accumulating across runs. A throw
# at any stage keeps earlier ops and stops
# later registration; registered lambdas can
# still fire afterwards, unregistered never.
static func source_renderer_init_state(prior_planets: Variant, new_planets: Variant, planets_throws: bool, bloom_setting: Variant, settings_throws: bool, prior_bloom: Variant, bloom_after_setup: Variant, bloom_after_setup_throw: Variant, setup_bloom_throws: bool, env_renderers_throws: bool, atlas_regions: Dictionary, error_region: Variant, prior_bubbles: Array, prior_splashes: Array, prior_fluid_frames: Variant, fluid_frames_after_load: Variant, fluid_frames_after_load_throw: Variant, load_fluid_frames_throws: bool, prior_client_listeners: int, client_listener_throws: bool, assets_load_throws: bool, prior_world_listeners: int, world_listener_throws: bool, invoke_events: bool, fluid_frames_after_reload: Variant, reload_fluid_frames_throws: bool, texture_wrap_throws: bool, texture_filter_throws: bool, background_buffer: Variant, background_dispose_throws: bool) -> Dictionary:
	var ops: Array = []
	var result: Dictionary = {"ops": ops, "planets": prior_planets, "bloom_setting_resolved": null, "bloom": prior_bloom, "env_renderers_initialized": false, "bubbles": prior_bubbles.duplicate(), "splashes": prior_splashes.duplicate(), "fluid_frames": prior_fluid_frames, "client_load_listeners": prior_client_listeners, "clouds_loaded_assigned": false, "world_load_listeners": prior_world_listeners, "background_buffer": background_buffer, "client_lambda_result": null, "clouds_lambda_result": null, "world_lambda_result": null, "thrown_error": null, "thrown_stage": null}
	ops.append(["planets_create"])
	if planets_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "planets_create"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	result["planets"] = new_planets
	ops.append(["settings_get_bool", "bloom", true])
	if settings_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "settings_get_bool"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	var bloom_on: bool = true if bloom_setting == null else bloom_setting == true
	result["bloom_setting_resolved"] = bloom_on
	if bloom_on:
		ops.append(["setup_bloom"])
		if setup_bloom_throws:
			result["bloom"] = bloom_after_setup_throw
			result["thrown_error"] = "callee_throw"
			result["thrown_stage"] = "setup_bloom"
			return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
		result["bloom"] = bloom_after_setup
	ops.append(["env_renderers_init"])
	if env_renderers_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "env_renderers_init"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	result["env_renderers_initialized"] = true
	for spec in [["bubbles", "bubble-"], ["splashes", "splash-"]]:
		var slots: Array = result[spec[0]]
		for i in range(slots.size()):
			var region_name: String = str(spec[1]) + str(i)
			ops.append(["atlas_find", region_name])
			if atlas_regions.has(region_name) and atlas_regions.get(region_name) != null:
				slots[i] = atlas_regions.get(region_name)
			elif not atlas_regions.has(region_name) and error_region != null:
				slots[i] = error_region
			else:
				result["thrown_error"] = "IllegalArgumentException: The region \"" + region_name + "\" does not exist!"
				result["thrown_stage"] = "atlas_find_" + region_name.replace("-", "_")
				return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	ops.append(["load_fluid_frames"])
	if load_fluid_frames_throws:
		result["fluid_frames"] = fluid_frames_after_load_throw
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "load_fluid_frames"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	result["fluid_frames"] = fluid_frames_after_load
	ops.append(["events_on", "ClientLoadEvent"])
	if client_listener_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "events_on_client_load"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	result["client_load_listeners"] = prior_client_listeners + 1
	ops.append(["assets_load", "sprites/clouds.png", "Texture"])
	if assets_load_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "assets_load"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	ops.append(["clouds_loaded_assign"])
	result["clouds_loaded_assigned"] = true
	ops.append(["events_on", "WorldLoadEvent"])
	if world_listener_throws:
		result["thrown_error"] = "callee_throw"
		result["thrown_stage"] = "events_on_world_load"
		return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)
	result["world_load_listeners"] = prior_world_listeners + 1
	return _renderer_init_events(result, invoke_events, fluid_frames_after_reload, reload_fluid_frames_throws, texture_wrap_throws, texture_filter_throws, background_dispose_throws)

static func _renderer_init_events(result: Dictionary, invoke_events: bool, fluid_frames_after_reload: Variant, reload_fluid_frames_throws: bool, texture_wrap_throws: bool, texture_filter_throws: bool, background_dispose_throws: bool) -> Dictionary:
	if not invoke_events:
		return result
	var ops: Array = result["ops"]
	if result["client_load_listeners"] > 0 and _renderer_init_registered(ops, "ClientLoadEvent"):
		ops.append(["client_lambda_load_fluid_frames"])
		if reload_fluid_frames_throws:
			result["client_lambda_result"] = "throws"
		else:
			result["fluid_frames"] = fluid_frames_after_reload
			result["client_lambda_result"] = "load_fluid_frames"
	if result["clouds_loaded_assigned"] == true:
		ops.append(["clouds_set_wrap", "repeat"])
		if texture_wrap_throws:
			result["clouds_lambda_result"] = "throws_set_wrap"
		else:
			ops.append(["clouds_set_filter", "linear"])
			result["clouds_lambda_result"] = "throws_set_filter" if texture_filter_throws else "wrap_repeat_filter_linear"
	if _renderer_init_registered(ops, "WorldLoadEvent"):
		if result["background_buffer"] != null:
			ops.append(["background_buffer_dispose", result["background_buffer"]])
			if background_dispose_throws:
				result["world_lambda_result"] = "throws_dispose"
			else:
				result["background_buffer"] = null
				result["world_lambda_result"] = "disposed_and_nulled"
		else:
			result["world_lambda_result"] = "noop_null_buffer"
	return result

static func _renderer_init_registered(ops: Array, event_name: String) -> bool:
	for op in ops:
		if op[0] == "events_on" and op[1] == event_name:
			return true
	return false

# Renderer.loadFluidFrames() (N2815, Renderer.
# java:131-142): atlas descriptor -- the region
# map and error region token are precomputed,
# find ops run liquid row then gas row in exact
# Java order. A missing region resolves to the
# error region when one is defined and throws
# the exact arc message otherwise, keeping the
# partially filled rows; a negative frame count
# throws before any find. Frame confirmed by
# main thread at numbering 2026-12-16:
# entity/atlas descriptor; Renderer runtime
# state is verifiable, not withdrawn to C11.
static func source_renderer_load_fluid_frames_state(atlas_regions: Dictionary, error_region: Variant, animation_frames: int) -> Dictionary:
	if animation_frames < 0:
		return {"fluid_frames": [], "ops": [], "throws": true, "error": "NegativeArraySizeException"}
	var fluid_frames: Array = [[], []]
	var ops: Array = []
	var fluid_types: Array = ["liquid", "gas"]
	for i in range(fluid_types.size()):
		fluid_frames[i].resize(animation_frames)
		for j in range(animation_frames):
			var region_name: String = "fluid-" + str(fluid_types[i]) + "-" + str(j)
			ops.append(["atlas_find", region_name])
			if atlas_regions.has(region_name):
				var region: Variant = atlas_regions.get(region_name)
				if region == null:
					return {"fluid_frames": fluid_frames, "ops": ops, "throws": true, "error": "IllegalArgumentException: The region \"" + region_name + "\" does not exist!"}
				fluid_frames[i][j] = region
			elif error_region != null:
				fluid_frames[i][j] = error_region
			else:
				return {"fluid_frames": fluid_frames, "ops": ops, "throws": true, "error": "IllegalArgumentException: The region \"" + region_name + "\" does not exist!"}
	return {"fluid_frames": fluid_frames, "ops": ops, "throws": false, "error": null}

# Renderer.getFluidFrames() (Renderer.java:144-149,
# N2765): frame is a fluid-frames descriptor -- the
# present flag, the first frame texture disposed flag
# and the current/loaded frame tokens by identity.
# The guard short-circuits: a null field never reads
# the disposed flag (guard_evaluated pins it); either
# leg reloads via the loadFluidFrames descriptor op
# and returns the loaded token, otherwise the current
# token is returned untouched. Main thread decided
# 2026-12-14 this slot is NOT withdrawn to C11: the
# settings/flag/delegate state is verifiable runtime
# state, SourceRendererState precedent exists.
static func source_renderer_get_fluid_frames_state(fluid_frames_present: bool, first_texture_disposed: bool, fluid_frames: Variant, loaded_fluid_frames: Variant) -> Dictionary:
	if not fluid_frames_present:
		return {"fluid_frames": loaded_fluid_frames, "ops": [["load_fluid_frames"]], "reloaded": true, "guard_evaluated": 1}
	if first_texture_disposed:
		return {"fluid_frames": loaded_fluid_frames, "ops": [["load_fluid_frames"]], "reloaded": true, "guard_evaluated": 2}
	return {"fluid_frames": fluid_frames, "ops": [], "reloaded": false, "guard_evaluated": 2}

# Renderer.update() (Renderer.java:152-249, N2948):
# descriptor frame, pure-draw cluster frame confirmed
# once by the main thread at numbering per the
# ops-descriptor precedent of MirrorFilter.draw
# (N2923), Planet.drawClouds and RainWeather (N2924);
# no new frame. Settings, camera and event work are
# descriptor ops in exact Java order; the unported
# draw() callee is an op only, its body is not ported
# here. PerfCounter.render begins first and ends
# last with no try-finally, so any throw between
# leaves the counter unended. The destination scale
# rounds baseTarget toward zero in half steps, then
# clamps through the ported minScale and maxScale
# callees read with the prior in-game zoom fields,
# before the twelve settings reads overwrite them.
# A null launch animator zeroes landTime before the
# branch, so the weather leg runs and endLaunch is
# skipped; a present animator with landTime at or
# below zero still ends, including the frame the
# landing timer runs out. Menu clears black and
# never touches minimap, shake or draw; game adds
# the shake offset before draw and subtracts it
# after, so a draw throw leaves the camera offset.
# The GL error probe runs only under the error cap
# on every tenth frame id.
static func _renderer_update_clamp(value: float, low: float, high: float) -> float:
	if is_nan(value) or is_nan(low) or is_nan(high):
		return NAN
	return maxf(minf(value, high), low)

static func _renderer_update_lerp_delta(from_value: float, to_value: float, progress: float, delta: float) -> float:
	var amount: float = _renderer_update_clamp(_renderer_f32(progress * delta), 0.0, 1.0)
	return _renderer_f32(from_value + _renderer_f32(_renderer_f32(to_value - from_value) * amount))

static func source_renderer_update_state(targetscale: float, camerascale: float, logic_cutscene: bool, logic_cutscene_zoom: float, min_zoom: float, max_zoom: float, min_zoom_in_game: float, max_zoom_in_game: float, scl: float, debug_scale: float, delta: float, settings: Dictionary, settings_throw_key: String, prior_fields: Dictionary, launch_animator_present: bool, land_time: float, weather_alpha: float, paused: bool, zoom_launch: float, update_launch_throws: bool, zoom_launch_throws: bool, end_launch_throws: bool, graphics_width: int, graphics_height: int, prior_camera_width: float, prior_camera_height: float, lod_throws: bool, is_menu: bool, clear_throws: bool, minimap_throws: bool, shake_time: float, shake_intensity: float, shake_reduction: float, random_direction_x: float, random_direction_y: float, random_intensity: float, camera_position_x: float, camera_position_y: float, cam_shake_offset_x: float, cam_shake_offset_y: float, pixelate_draw_throws: bool, draw_throws: bool, gl_errors: int, frame_id: int, gl_error: int, gl_get_error_throws: bool, log_err_throws: bool, perf_begin_throws: bool) -> Dictionary:
	var ops: Array = []
	var fields: Dictionary = prior_fields.duplicate()
	var base_target: float = targetscale
	var dest: float = 0.0
	var scale_now: float = camerascale
	var weather_now: float = weather_alpha
	var land_now: float = land_time
	var animator_now: bool = launch_animator_present
	var cam_w: float = prior_camera_width
	var cam_h: float = prior_camera_height
	var pos_x: float = camera_position_x
	var pos_y: float = camera_position_y
	var off_x: float = cam_shake_offset_x
	var off_y: float = cam_shake_offset_y
	var shake_time_now: float = shake_time
	var shake_intensity_now: float = shake_intensity
	var gl_errors_now: int = gl_errors
	var gl_message: Variant = null
	var thrown_stage: Variant = null
	ops.append(["perf_begin"])
	if perf_begin_throws:
		thrown_stage = "perf_begin"
	else:
		ops.append(["color_white_set", 1.0, 1.0, 1.0, 1.0])
		if logic_cutscene:
			base_target = _renderer_f32(min_zoom + _renderer_f32(_renderer_f32(max_zoom - min_zoom) * logic_cutscene_zoom))
		var rounded: float = _renderer_f32(float(int(clampf(base_target / 0.5, -2147483648.0, 2147483647.0))) * 0.5)
		var min_scale: float = source_renderer_min_scale_state(logic_cutscene, min_zoom, min_zoom_in_game, scl, debug_scale).get("min_scale")
		var max_scale: float = source_renderer_max_scale_state(logic_cutscene, max_zoom, max_zoom_in_game, scl, debug_scale).get("max_scale")
		dest = _renderer_update_clamp(rounded, min_scale, max_scale)
		scale_now = _renderer_update_lerp_delta(scale_now, dest, 0.1, delta)
		if absf(scale_now - dest) <= 0.001:
			scale_now = dest
		var setting_keys: Array = ["unitlaseropacity", "lasersopacity", "bridgeopacity", "animatedshields", "animatedwater", "blockstatus", "effects", "hidedisplays", "maxzoomingamemultiplier", "minzoomingamemultiplier", "drawlight", "showpings", "showotherbuildplans", "pixelate"]
		for key in setting_keys:
			ops.append(["settings_get", key])
			if settings_throw_key == key:
				thrown_stage = "settings_" + key
				break
			match key:
				"unitlaseropacity":
					fields["unit_laser_opacity"] = _renderer_f32(float(int(settings.get(key, 0))) / 100.0)
				"lasersopacity":
					fields["laser_opacity"] = _renderer_f32(float(int(settings.get(key, 0))) / 100.0)
				"bridgeopacity":
					fields["bridge_opacity"] = _renderer_f32(float(int(settings.get(key, 0))) / 100.0)
				"animatedshields":
					fields["animate_shields"] = settings.get(key, false) == true
				"animatedwater":
					fields["animate_water"] = settings.get(key, false) == true
				"blockstatus":
					fields["draw_status"] = settings.get(key, false) == true
				"effects":
					fields["enable_effects"] = settings.get(key, false) == true
				"hidedisplays":
					fields["draw_displays"] = not (settings.get(key, false) == true)
				"maxzoomingamemultiplier":
					fields["max_zoom_in_game"] = _renderer_f32(float(settings.get(key, 1.0)) * max_zoom)
				"minzoomingamemultiplier":
					fields["min_zoom_in_game"] = _renderer_f32(min_zoom / float(settings.get(key, 1.0)))
				"drawlight":
					fields["draw_light"] = settings.get(key, true) == true
				"showpings":
					fields["show_pings"] = settings.get(key, true) == true
				"showotherbuildplans":
					fields["show_other_build_plans"] = settings.get(key, true) == true
				"pixelate":
					fields["pixelate"] = settings.get(key, false) == true
	if thrown_stage == null:
		if not animator_now:
			land_now = 0.0
		if land_now > 0.0:
			if not paused:
				ops.append(["update_launch"])
				if update_launch_throws:
					thrown_stage = "update_launch"
			if thrown_stage == null:
				weather_now = 0.0
				ops.append(["zoom_launch"])
				if zoom_launch_throws:
					thrown_stage = "zoom_launch"
				else:
					scale_now = zoom_launch
					if not paused:
						land_now = _renderer_f32(land_now - delta)
		else:
			weather_now = _renderer_update_lerp_delta(weather_now, 1.0, 0.08, delta)
	if thrown_stage == null and animator_now and land_now <= 0.0:
		ops.append(["end_launch"])
		if end_launch_throws:
			thrown_stage = "end_launch"
		else:
			animator_now = false
	if thrown_stage == null:
		cam_w = _renderer_f32(float(graphics_width) / scale_now)
		cam_h = _renderer_f32(float(graphics_height) / scale_now)
		ops.append(["lod_update"])
		if lod_throws:
			thrown_stage = "lod_update"
	if thrown_stage == null:
		if is_menu:
			land_now = 0.0
			ops.append(["clear_black"])
			if clear_throws:
				thrown_stage = "clear"
		else:
			ops.append(["minimap_update"])
			if minimap_throws:
				thrown_stage = "minimap_update"
			else:
				if shake_time_now > 0.0:
					ops.append(["settings_get", "screenshake"])
					if settings_throw_key == "screenshake":
						thrown_stage = "settings_screenshake"
					else:
						var intensity: float = _renderer_f32(_renderer_f32(shake_intensity_now * _renderer_f32(float(int(settings.get("screenshake", 4))) / 4.0)) * 0.75)
						off_x = _renderer_f32(random_direction_x * random_intensity)
						off_y = _renderer_f32(random_direction_y * random_intensity)
						ops.append(["shake_offset", intensity, off_x, off_y])
						pos_x = _renderer_f32(pos_x + off_x)
						pos_y = _renderer_f32(pos_y + off_y)
						shake_intensity_now = _renderer_f32(shake_intensity_now - _renderer_f32(shake_reduction * delta))
						shake_time_now = _renderer_f32(shake_time_now - delta)
						shake_intensity_now = _renderer_update_clamp(shake_intensity_now, 0.0, 100.0)
				else:
					off_x = 0.0
					off_y = 0.0
					shake_intensity_now = 0.0
				if thrown_stage == null:
					if fields.get("pixelate") == true:
						ops.append(["draw_pixelate"])
						if pixelate_draw_throws:
							thrown_stage = "draw_pixelate"
					else:
						ops.append(["draw"])
						if draw_throws:
							thrown_stage = "draw"
					if thrown_stage == null:
						pos_x = _renderer_f32(pos_x - off_x)
						pos_y = _renderer_f32(pos_y - off_y)
	if thrown_stage == null and gl_errors_now < 100 and frame_id % 10 == 0:
		ops.append(["gl_get_error"])
		if gl_get_error_throws:
			thrown_stage = "gl_get_error"
		elif gl_error != 0:
			match gl_error:
				1281:
					gl_message = "invalid value"
				1282:
					gl_message = "invalid operation"
				1286:
					gl_message = "invalid framebuffer operation"
				1280:
					gl_message = "invalid enum"
				1285:
					gl_message = "out of memory"
				_:
					gl_message = "unknown error (" + str(gl_error) + ")"
			ops.append(["log_err", "[GL] Error: @", gl_message])
			if log_err_throws:
				thrown_stage = "log_err"
			else:
				gl_errors_now += 1
	var perf_ended: bool = false
	if thrown_stage == null:
		ops.append(["perf_end"])
		perf_ended = true
	return {"ops": ops, "base_target": base_target, "dest": dest, "camerascale": scale_now, "fields": fields, "weather_alpha": weather_now, "land_time": land_now, "launch_animator_present": animator_now, "camera_width": cam_w, "camera_height": cam_h, "camera_position_x": pos_x, "camera_position_y": pos_y, "cam_shake_offset_x": off_x, "cam_shake_offset_y": off_y, "shake_time": shake_time_now, "shake_intensity": shake_intensity_now, "gl_errors": gl_errors_now, "gl_message": gl_message, "perf_ended": perf_ended, "thrown_stage": thrown_stage}

# Renderer.updateAllDarkness() (Renderer.java:251-254,
# N2765): delegate descriptor -- blocks darkness first,
# minimap second, Java order, no other work. Not C11
# per the main-thread decision recorded above.
static func source_renderer_update_all_darkness_state() -> Dictionary:
	return {"ops": [["blocks_update_darkness"], ["minimap_update_all"]]}

# Renderer.isCutscene() (Renderer.java:257-258):
#    public boolean isCutscene(){
#        return landTime > 0;
#     }
# A launch/land cutscene is playing exactly while
# landTime is positive; the comparison is strict, so 0.0
# is not a cutscene.
static func source_renderer_is_cutscene_state(land_time: float) -> Dictionary:
	return {"is_cutscene": land_time > 0.0}

# Renderer.landScale() (Renderer.java:261-262):
#    public float landScale(){
#        return landTime > 0 ? camerascale : 1f;
#     }
# While a cutscene plays the land scale is camerascale;
# outside one it is exactly 1f. The Java ternary becomes
# the lazy GD ternary.
static func source_renderer_land_scale_state(land_time: float, camera_scale: float) -> Dictionary:
	return {"land_scale": camera_scale if land_time > 0.0 else 1.0}

# Renderer.dispose() (Renderer.java:266-268, N2765):
# flag/event descriptor -- fires exactly one
# DisposeEvent, nothing else is torn down here.
# Not C11 per the main-thread decision above.
static func source_renderer_dispose_state() -> Dictionary:
	return {"ops": [["fire_event", "DisposeEvent"]], "event": "DisposeEvent"}

# Renderer.resume() (Renderer.java:271-275, N2765):
# settings/bloom-present descriptor -- the bloom
# setting leg short-circuits before the bloom null
# check (guard_evaluated pins it); both true resumes
# bloom, anything else is a no-op. Not C11 per the
# main-thread decision above.
static func source_renderer_resume_state(bloom_setting: bool, bloom_present: bool) -> Dictionary:
	if not bloom_setting:
		return {"ops": [], "resumed": false, "guard_evaluated": 1}
	if not bloom_present:
		return {"ops": [], "resumed": false, "guard_evaluated": 2}
	return {"ops": [["bloom_resume"]], "resumed": true, "guard_evaluated": 2}


# Renderer.setupBloom() (N2815, Renderer.java:
# 277-289): entity/settings descriptor -- bloom
# token and settings precomputed, dispose and
# create errors travel as descriptor values.
# Any failure is caught: the bloom setting is
# disabled, the error message shows and the
# error logs; a dispose failure keeps the old
# bloom token and never attempts creation,
# while a create failure leaves bloom null.
# Frame confirmed by main thread at numbering
# 2026-12-16: entity/atlas descriptor.
static func source_renderer_setup_bloom_state(state: Dictionary, dispose_error: Variant, bloom_error: Variant, new_bloom: Variant) -> Dictionary:
	var ops: Array = []
	var settings: Dictionary = state.get("settings", {})
	if state.get("bloom") != null:
		ops.append(["bloom_dispose", state.get("bloom")])
		if dispose_error != null:
			settings["bloom"] = false
			state["settings"] = settings
			ops.append(["settings_put", "bloom", false])
			ops.append(["show_error_message", "@error.bloom"])
			ops.append(["log_err", dispose_error])
			return {"ops": ops, "state": state}
		state["bloom"] = null
	ops.append(["bloom_create", true])
	if bloom_error != null:
		settings["bloom"] = false
		state["settings"] = settings
		ops.append(["settings_put", "bloom", false])
		ops.append(["show_error_message", "@error.bloom"])
		ops.append(["log_err", bloom_error])
		return {"ops": ops, "state": state}
	state["bloom"] = new_bloom
	return {"ops": ops, "state": state}

# Renderer.toggleBloom(boolean) (Renderer.java:
# 291-302, N2765): settings/bloom-present descriptor
# with every Java branch kept -- enabling with bloom
# present is a no-op keeping identity, enabling
# absent runs the setupBloom descriptor op and takes
# its result token (null when setup failed, as in
# Java), disabling present disposes the token and
# nulls the field, disabling absent is a no-op.
# Not C11 per the main-thread decision above.
static func source_renderer_toggle_bloom_state(enabled: bool, bloom_present: bool, bloom: Variant, setup_bloom_result: Variant) -> Dictionary:
	if enabled:
		if not bloom_present:
			return {"ops": [["setup_bloom"]], "bloom": setup_bloom_result, "bloom_present": setup_bloom_result != null}
		return {"ops": [], "bloom": bloom, "bloom_present": true}
	if bloom_present:
		return {"ops": [["bloom_dispose", bloom]], "bloom": null, "bloom_present": false}
	return {"ops": [], "bloom": null, "bloom_present": false}

# Renderer.draw() (Renderer.java:304-430, N2953):
# ops-descriptor event and layer-register frame
# (pure-draw precedent N2923/N2924/N2948). The
# registration order is the semantics: preDraw,
# previews, camera, NaN reset, clear, reset,
# effect buffer, projection, blocks, sort, draw
# trigger, previews again, pixelate, background
# through walls, block-building range, matching
# environment renderers, light, darkness, bloom,
# commanded input, plans, shield and build-beam
# ranges, markers, reset, overlay, fog, space,
# global launch, drawOver, blocks, groups,
# hitboxes, reset, flush, unsort, postDraw. No
# try-finally: a throw cuts every later stage.
# Registered lambdas are descriptor events; the
# space lambda guards on animator and landTime
# while the global launch leg outside it only
# needs the animator, so landTime at or below
# zero still draws global. Layer values are the
# Layer constants, offsets float32.
static func source_renderer_draw_state(throw_stage: String, camera_position_x: float, camera_position_y: float, player_x: float, player_y: float, clear_color: Variant, animate_water: bool, animate_shields: bool, graphics_width: int, graphics_height: int, pixelate: bool, env_renderers: Array, rules_env: int, lighting: bool, draw_light: bool, enable_darkness: bool, bloom_present: bool, settings: Dictionary, prior_bloom_blur_passes: int, shield_shader_present: bool, camerascale: float, objective_markers: Array, state_markers: Array, fog: bool, launch_animator_present: bool, land_time: float, invoke_lambda: String, lambda_throw_stage: String) -> Dictionary:
	var ops: Array = []
	var registered: Dictionary = {}
	var pos_x: float = camera_position_x
	var pos_y: float = camera_position_y
	var x_read: bool = false
	var y_read: bool = false
	var bloom_intensity: Variant = null
	var blur_passes: int = prior_bloom_blur_passes
	var scale_factor: Variant = null
	var marker_draws: Array = []
	var thrown_stage: Variant = null
	if thrown_stage == null:
		ops.append(["fire", "preDraw"])
		if throw_stage == "pre_draw":
			thrown_stage = "pre_draw"
	if thrown_stage == null:
		ops.append(["check_previews"])
		if throw_stage == "check_previews_1":
			thrown_stage = "check_previews_1"
	if thrown_stage == null:
		ops.append(["camera_update"])
		if throw_stage == "camera_update":
			thrown_stage = "camera_update"
	if thrown_stage == null:
		x_read = true
		if is_nan(pos_x):
			pos_x = player_x
			pos_y = player_y
			ops.append(["camera_position_set_player", player_x, player_y])
		else:
			y_read = true
			if is_nan(pos_y):
				pos_x = player_x
				pos_y = player_y
				ops.append(["camera_position_set_player", player_x, player_y])
	if thrown_stage == null:
		ops.append(["clear", clear_color])
		if throw_stage == "clear":
			thrown_stage = "clear"
	if thrown_stage == null:
		ops.append(["draw_reset"])
		if throw_stage == "draw_reset_1":
			thrown_stage = "draw_reset_1"
	if thrown_stage == null and (animate_water or animate_shields):
		ops.append(["effect_buffer_resize", graphics_width, graphics_height])
		if throw_stage == "effect_buffer_resize":
			thrown_stage = "effect_buffer_resize"
	if thrown_stage == null:
		ops.append(["draw_proj"])
		if throw_stage == "draw_proj":
			thrown_stage = "draw_proj"
	if thrown_stage == null:
		ops.append(["blocks_check_changes"])
		if throw_stage == "blocks_check_changes":
			thrown_stage = "blocks_check_changes"
	if thrown_stage == null:
		ops.append(["blocks_process_blocks"])
		if throw_stage == "blocks_process_blocks":
			thrown_stage = "blocks_process_blocks"
	if thrown_stage == null:
		ops.append(["draw_sort", true])
		if throw_stage == "draw_sort_true":
			thrown_stage = "draw_sort_true"
	if thrown_stage == null:
		ops.append(["fire", "draw"])
		if throw_stage == "trigger_draw":
			thrown_stage = "trigger_draw"
	if thrown_stage == null:
		ops.append(["check_previews"])
		if throw_stage == "check_previews_2":
			thrown_stage = "check_previews_2"
	if thrown_stage == null and pixelate:
		ops.append(["pixelator_register"])
		if throw_stage == "pixelator_register":
			thrown_stage = "pixelator_register"
	if thrown_stage == null:
		ops.append(["draw", -10.0, "background"])
		registered["background"] = true
		if throw_stage == "draw_background_register":
			thrown_stage = "draw_background_register"
	if thrown_stage == null:
		ops.append(["draw", 0.0, "floor"])
		registered["floor"] = true
		if throw_stage == "draw_floor_register":
			thrown_stage = "draw_floor_register"
	if thrown_stage == null:
		ops.append(["draw", 29.0, "shadows"])
		registered["shadows"] = true
		if throw_stage == "draw_shadows_register":
			thrown_stage = "draw_shadows_register"
	if thrown_stage == null:
		ops.append(["draw", _renderer_f32(30.0 - 0.09), "walls"])
		registered["walls"] = true
		if throw_stage == "draw_walls_register":
			thrown_stage = "draw_walls_register"
	if thrown_stage == null:
		ops.append(["draw_range", 40.0, "block_building"])
		registered["block_building"] = true
		if throw_stage == "draw_range_block_building":
			thrown_stage = "draw_range_block_building"
	if thrown_stage == null:
		for entry in env_renderers:
			if (int(entry[0]) & rules_env) == int(entry[0]):
				ops.append(["env_renderer_run", entry[1]])
				if throw_stage == "env_renderer":
					thrown_stage = "env_renderer"
					break
	if thrown_stage == null and lighting and draw_light:
		ops.append(["draw", 140.0, "light"])
		registered["light"] = true
		if throw_stage == "draw_light_register":
			thrown_stage = "draw_light_register"
	if thrown_stage == null and enable_darkness:
		ops.append(["draw", 80.0, "darkness"])
		registered["darkness"] = true
		if throw_stage == "draw_darkness_register":
			thrown_stage = "draw_darkness_register"
	if thrown_stage == null and bloom_present:
		ops.append(["bloom_resize", graphics_width, graphics_height])
		if throw_stage == "bloom_resize":
			thrown_stage = "bloom_resize"
	if thrown_stage == null and bloom_present:
		ops.append(["settings_get", "bloomintensity"])
		if throw_stage == "bloom_intensity_settings":
			thrown_stage = "bloom_intensity_settings"
		else:
			bloom_intensity = _renderer_f32(float(int(settings.get("bloomintensity", 6))) / 4.0 + 1.0)
			ops.append(["bloom_set_intensity", bloom_intensity])
	if thrown_stage == null and bloom_present:
		ops.append(["settings_get", "bloomblur"])
		if throw_stage == "bloom_blur_settings":
			thrown_stage = "bloom_blur_settings"
		else:
			blur_passes = int(settings.get("bloomblur", 1))
			ops.append(["bloom_blur_passes", blur_passes])
	if thrown_stage == null and bloom_present:
		ops.append(["draw", _renderer_f32(100.0 - 0.02), "bloom_capture"])
		registered["bloom_capture"] = true
		if throw_stage == "bloom_capture_register":
			thrown_stage = "bloom_capture_register"
	if thrown_stage == null and bloom_present:
		ops.append(["draw", _renderer_f32(110.0 + 0.02), "bloom_render"])
		registered["bloom_render"] = true
		if throw_stage == "bloom_render_register":
			thrown_stage = "bloom_render_register"
	if thrown_stage == null:
		ops.append(["draw_commanded"])
		if throw_stage == "draw_commanded":
			thrown_stage = "draw_commanded"
	if thrown_stage == null:
		ops.append(["draw", 85.0, "plans"])
		registered["plans"] = true
		if throw_stage == "draw_plans_register":
			thrown_stage = "draw_plans_register"
	if thrown_stage == null and animate_shields and shield_shader_present:
		ops.append(["draw_range", 125.0, 1.0, "shields"])
		registered["shields"] = true
		if throw_stage == "draw_range_shields":
			thrown_stage = "draw_range_shields"
	if thrown_stage == null and animate_shields and shield_shader_present:
		ops.append(["draw_range", 122.0, 1.0, "build_beam"])
		registered["build_beam"] = true
		if throw_stage == "draw_range_build_beam":
			thrown_stage = "draw_range_build_beam"
	if thrown_stage == null:
		var display_scale: float = source_renderer_get_display_scale_state(camerascale).get("display_scale")
		scale_factor = _renderer_f32(4.0 / display_scale)
		for entry in objective_markers:
			if entry[1] == true:
				var marker_scale: float = scale_factor if entry[2] == true else 1.0
				ops.append(["marker_draw", "objective", entry[0], marker_scale])
				marker_draws.append(["objective", entry[0], marker_scale])
				if throw_stage == "objective_marker_draw":
					thrown_stage = "objective_marker_draw"
					break
	if thrown_stage == null:
		for entry in state_markers:
			if entry[1] == true:
				var marker_scale: float = scale_factor if entry[2] == true else 1.0
				ops.append(["marker_draw", "state", entry[0], marker_scale])
				marker_draws.append(["state", entry[0], marker_scale])
				if throw_stage == "state_marker_draw":
					thrown_stage = "state_marker_draw"
					break
	if thrown_stage == null:
		ops.append(["draw_reset"])
		if throw_stage == "draw_reset_2":
			thrown_stage = "draw_reset_2"
	if thrown_stage == null:
		ops.append(["draw", 120.0, "overlay_ui"])
		registered["overlay_ui"] = true
		if throw_stage == "draw_overlay_ui_register":
			thrown_stage = "draw_overlay_ui_register"
	if thrown_stage == null and fog:
		ops.append(["draw", 155.0, "fog"])
		registered["fog"] = true
		if throw_stage == "draw_fog_register":
			thrown_stage = "draw_fog_register"
	if thrown_stage == null:
		ops.append(["draw", 160.0, "space"])
		registered["space"] = true
		if throw_stage == "draw_space_register":
			thrown_stage = "draw_space_register"
	if thrown_stage == null and launch_animator_present:
		ops.append(["draw_z", 160.0])
		ops.append(["draw_launch_global_z"])
		if throw_stage == "draw_launch_global_z":
			thrown_stage = "draw_launch_global_z"
		else:
			ops.append(["draw_reset"])
	if thrown_stage == null:
		ops.append(["fire", "drawOver"])
		if throw_stage == "trigger_draw_over":
			thrown_stage = "trigger_draw_over"
	if thrown_stage == null:
		ops.append(["blocks_draw_blocks"])
		if throw_stage == "blocks_draw_blocks":
			thrown_stage = "blocks_draw_blocks"
	if thrown_stage == null:
		ops.append(["groups_draw"])
		if throw_stage == "groups_draw":
			thrown_stage = "groups_draw"
	if thrown_stage == null:
		ops.append(["settings_get", "drawhitboxes"])
		if throw_stage == "drawhitboxes_settings":
			thrown_stage = "drawhitboxes_settings"
		elif settings.get("drawhitboxes", false) == true:
			ops.append(["debug_collision_draw"])
			if throw_stage == "debug_collision_draw":
				thrown_stage = "debug_collision_draw"
	if thrown_stage == null:
		ops.append(["draw_reset"])
		if throw_stage == "draw_reset_3":
			thrown_stage = "draw_reset_3"
	if thrown_stage == null:
		ops.append(["draw_flush"])
		if throw_stage == "draw_flush":
			thrown_stage = "draw_flush"
	if thrown_stage == null:
		ops.append(["draw_sort", false])
		if throw_stage == "draw_sort_false":
			thrown_stage = "draw_sort_false"
	if thrown_stage == null:
		ops.append(["fire", "postDraw"])
		if throw_stage == "trigger_post_draw":
			thrown_stage = "trigger_post_draw"
	var lambda_ops: Array = []
	var lambda_thrown_stage: Variant = null
	var lambda_key: String = invoke_lambda
	if lambda_key.ends_with("_begin") or lambda_key.ends_with("_end"):
		lambda_key = lambda_key.trim_suffix("_begin").trim_suffix("_end")
	if invoke_lambda != "" and registered.get(lambda_key, false) == true:
		match invoke_lambda:
			"walls":
				lambda_ops.append(["floor_begin_draw"])
				if lambda_throw_stage == "floor_begin_draw":
					lambda_thrown_stage = "floor_begin_draw"
				else:
					lambda_ops.append(["floor_draw_layer", "walls"])
					if lambda_throw_stage == "floor_draw_layer":
						lambda_thrown_stage = "floor_draw_layer"
			"block_building_begin":
				lambda_ops.append(["draw_shader", "blockbuild", true])
				if lambda_throw_stage == "draw_shader":
					lambda_thrown_stage = "draw_shader"
			"block_building_end":
				lambda_ops.append(["draw_shader_reset"])
				if lambda_throw_stage == "draw_shader_reset":
					lambda_thrown_stage = "draw_shader_reset"
			"shields_begin", "build_beam_begin":
				lambda_ops.append(["effect_buffer_begin", "clear"])
				if lambda_throw_stage == "effect_buffer_begin":
					lambda_thrown_stage = "effect_buffer_begin"
			"shields_end", "build_beam_end":
				lambda_ops.append(["effect_buffer_end"])
				if lambda_throw_stage == "effect_buffer_end":
					lambda_thrown_stage = "effect_buffer_end"
				else:
					lambda_ops.append(["effect_buffer_blit", "shield" if invoke_lambda == "shields_end" else "buildBeam"])
					if lambda_throw_stage == "effect_buffer_blit":
						lambda_thrown_stage = "effect_buffer_blit"
			"space":
				if launch_animator_present and land_time > 0.0:
					lambda_ops.append(["draw_launch"])
					if lambda_throw_stage == "draw_launch":
						lambda_thrown_stage = "draw_launch"
	return {"ops": ops, "camera_position_x": pos_x, "camera_position_y": pos_y, "position_x_read": x_read, "position_y_read": y_read, "bloom_intensity": bloom_intensity, "bloom_blur_passes": blur_passes, "scale_factor": scale_factor, "marker_draws": marker_draws, "lambda_ops": lambda_ops, "lambda_thrown_stage": lambda_thrown_stage, "thrown_stage": thrown_stage}

# Renderer.drawBackground() (Renderer.java:432-506,
# N2949): ops-descriptor texture/framebuffer frame
# (pure-draw precedent N2923/N2924). Three legs run
# in Java order texture, planet, custom, but an
# invalid texture file returns early and cuts the
# planet and custom legs. The texture leg is
# skipped when no texture is set or a skybox planet
# background covers it, the extension check is
# case-insensitive and only read for an existing
# file, and scroll wraps each axis by the Java
# remainder only for a nonzero amount. The planet
# leg creates the buffer once, resizeCheck is
# short-circuited on creation, params mutate only
# inside the render leg and a render throw skips
# end. The custom leg short-circuits on a null key.
static func source_renderer_draw_background_state(background_texture: Variant, planet_background_present: bool, draw_skybox: bool, assets_loaded: bool, is_loaded_throws: bool, resolve_throws: bool, file_exists: bool, file_exists_throws: bool, file_ext: String, file_ext_throws: bool, assets_load_throws: bool, finish_loading_throws: bool, assets_get_throws: bool, texture_present: bool, texture_width: int, texture_height: int, prior_tr1: Dictionary, camera_width: float, camera_height: float, camera_position_x: float, camera_position_y: float, background_scl: float, background_speed: float, background_offset_x: float, background_offset_y: float, rect_texture_throws: bool, graphics_width: int, graphics_height: int, background_buffer_present: bool, prior_buffer_width: int, prior_buffer_height: int, frame_buffer_throws: bool, resize_check_throws: bool, buffer_begin_throws: bool, prior_params: Dictionary, planets_render_throws: bool, buffer_end_throws: bool, buffer_texture_present: bool, rect_planet_throws: bool, custom_background_callback: Variant, custom_backgrounds: Dictionary, custom_run_throws: bool) -> Dictionary:
	var ops: Array = []
	var tr1: Dictionary = prior_tr1.duplicate()
	var params: Dictionary = prior_params.duplicate()
	var buffer_present: bool = background_buffer_present
	var buffer_width: int = prior_buffer_width
	var buffer_height: int = prior_buffer_height
	var ratio: Variant = null
	var scroll_x: Variant = null
	var scroll_y: Variant = null
	var draw_size: Variant = null
	var holder: Dictionary = {"tr1": tr1, "ratio": ratio, "scroll_x": scroll_x, "scroll_y": scroll_y, "background_buffer_present": buffer_present, "background_buffer_width": buffer_width, "background_buffer_height": buffer_height, "params": params, "draw_size": draw_size}
	var result := func(stage: Variant, early: bool, ran: bool) -> Dictionary:
		return {"ops": ops, "returned_early": early, "tr1": holder["tr1"], "ratio": holder["ratio"], "scroll_x": holder["scroll_x"], "scroll_y": holder["scroll_y"], "background_buffer_present": holder["background_buffer_present"], "background_buffer_width": holder["background_buffer_width"], "background_buffer_height": holder["background_buffer_height"], "params": holder["params"], "draw_size": holder["draw_size"], "custom_ran": ran, "thrown_stage": stage}
	if background_texture != null and (not planet_background_present or not draw_skybox):
		ops.append(["assets_is_loaded", background_texture])
		if is_loaded_throws:
			return result.call("assets_is_loaded", false, false)
		if not assets_loaded:
			ops.append(["resolve_file", background_texture])
			if resolve_throws:
				return result.call("resolve_file", false, false)
			ops.append(["file_exists"])
			if file_exists_throws:
				return result.call("file_exists", false, false)
			if not file_exists:
				return result.call(null, true, false)
			ops.append(["file_ext_equals", "png", file_ext])
			if file_ext_throws:
				return result.call("file_ext_equals", false, false)
			if file_ext.to_lower() != "png":
				return result.call(null, true, false)
			ops.append(["assets_load", background_texture, "mirrored_repeat", "linear"])
			if assets_load_throws:
				return result.call("assets_load", false, false)
			ops.append(["finish_loading_asset", background_texture])
			if finish_loading_throws:
				return result.call("finish_loading_asset", false, false)
		ops.append(["assets_get", background_texture])
		if assets_get_throws:
			return result.call("assets_get", false, false)
		ops.append(["tr1_set", background_texture])
		if not texture_present:
			return result.call("tr1_set", false, false)
		tr1 = {"texture": background_texture, "u": 0.0, "v": 0.0, "u2": 1.0, "v2": 1.0, "width": absi(texture_width), "height": absi(texture_height)}
		ratio = _renderer_f32(camera_width / camera_height)
		holder["tr1"] = tr1
		holder["ratio"] = ratio
		var size: float = _renderer_f32(background_scl)
		tr1["u2"] = size
		tr1["v2"] = _renderer_f32(size / ratio)
		var sx: float = 0.0
		var sy: float = 0.0
		if absf(background_speed) > 0.000001:
			sx = _renderer_f32(camera_position_x / background_speed)
			sy = _renderer_f32(camera_position_y / background_speed)
		scroll_x = _renderer_f32(sx + background_offset_x)
		scroll_y = _renderer_f32(-sy + background_offset_y)
		holder["scroll_x"] = scroll_x
		holder["scroll_y"] = scroll_y
		ops.append(["tr1_scroll", scroll_x, scroll_y])
		if scroll_x != 0.0:
			var region_width: float = _renderer_f32(_renderer_f32(tr1["u2"] - tr1["u"]) * float(texture_width))
			tr1["u"] = _renderer_f32(fmod(_renderer_f32(tr1["u"] + scroll_x), 1.0))
			tr1["u2"] = _renderer_f32(tr1["u"] + _renderer_f32(region_width / float(texture_width)))
		if scroll_y != 0.0:
			var region_height: float = _renderer_f32(_renderer_f32(tr1["v2"] - tr1["v"]) * float(texture_height))
			tr1["v"] = _renderer_f32(fmod(_renderer_f32(tr1["v"] + scroll_y), 1.0))
			tr1["v2"] = _renderer_f32(tr1["v"] + _renderer_f32(region_height / float(texture_height)))
		ops.append(["draw_rect_texture", camera_position_x, camera_position_y, camera_width, camera_height])
		if rect_texture_throws:
			return result.call("draw_rect_texture", false, false)
	if planet_background_present:
		var size_i: int = maxi(graphics_width, graphics_height)
		var resized: bool = false
		if not buffer_present:
			resized = true
			ops.append(["frame_buffer_create", size_i, size_i])
			if frame_buffer_throws:
				return result.call("frame_buffer_create", false, false)
			buffer_present = true
			buffer_width = size_i
			buffer_height = size_i
			holder["background_buffer_present"] = buffer_present
			holder["background_buffer_width"] = buffer_width
			holder["background_buffer_height"] = buffer_height
		var render_leg: bool = resized
		if not resized:
			ops.append(["resize_check", size_i, size_i])
			if resize_check_throws:
				return result.call("resize_check", false, false)
			if buffer_width != size_i or buffer_height != size_i:
				buffer_width = size_i
				buffer_height = size_i
				holder["background_buffer_width"] = buffer_width
				holder["background_buffer_height"] = buffer_height
				render_leg = true
		if render_leg:
			ops.append(["buffer_begin", "clear"])
			if buffer_begin_throws:
				return result.call("buffer_begin", false, false)
			params["view_w"] = size_i
			params["view_h"] = size_i
			params["always_draw_atmosphere"] = true
			params["draw_ui"] = false
			ops.append(["planets_render", size_i])
			if planets_render_throws:
				return result.call("planets_render", false, false)
			ops.append(["buffer_end"])
			if buffer_end_throws:
				return result.call("buffer_end", false, false)
		draw_size = _renderer_math_max(camera_width, camera_height)
		holder["draw_size"] = draw_size
		ops.append(["draw_wrap"])
		if not buffer_texture_present:
			return result.call("draw_wrap", false, false)
		ops.append(["draw_rect_planet", camera_position_x, camera_position_y, draw_size, -draw_size])
		if rect_planet_throws:
			return result.call("draw_rect_planet", false, false)
	if custom_background_callback != null:
		ops.append(["custom_contains_key", custom_background_callback])
		if custom_backgrounds.has(custom_background_callback):
			ops.append(["custom_run", custom_backgrounds[custom_background_callback]])
			if custom_backgrounds[custom_background_callback] == null:
				return result.call("custom_run", false, false)
			if custom_run_throws:
				return result.call("custom_run", false, true)
			return result.call(null, false, true)
	return result.call(null, false, false)

# Renderer.scaleCamera(float) (Renderer.java:508-511, N2700):
# Frame: pure float state; targetscale *= (amount / 4) + 1 in
# float32, then the already-ported clampScale() below is
# called directly with its frame inputs.
static func source_renderer_scale_camera_state(target_scale: float, amount: float, logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var scaled: float = _renderer_f32(target_scale * _renderer_f32(_renderer_f32(amount / 4.0) + 1.0))
	var clamped: Dictionary = source_renderer_clamp_scale_state(scaled, logic_cutscene, min_zoom, min_zoom_in_game, max_zoom, max_zoom_in_game, scl, debug_scale)
	return {"target_scale": _renderer_f32(clamped.get("target_scale"))}

# Renderer.clampScale() (N2679,
# Renderer.java:513-515):
#     public void clampScale(){
#         targetscale = Mathf.clamp(targetscale, minScale(), maxScale());
#     }
# Frame: the targetscale field plus the N2671
# minScale/maxScale frame inputs, passed through
# to those already-ported functions, called
# directly. arc Mathf.clamp tests below-min first,
# then above-max; GD mirrors that order. Between
# landScale (261) and getDisplayScale (517) in
# Java order.
static func source_renderer_clamp_scale_state(target_scale: float, logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var min_scale: float = source_renderer_min_scale_state(logic_cutscene, min_zoom, min_zoom_in_game, scl, debug_scale).get("min_scale")
	var max_scale: float = source_renderer_max_scale_state(logic_cutscene, max_zoom, max_zoom_in_game, scl, debug_scale).get("max_scale")
	var clamped := target_scale
	if clamped < min_scale:
		clamped = min_scale
	elif clamped > max_scale:
		clamped = max_scale
	return {"target_scale": clamped}

# Renderer.getDisplayScale() (Renderer.java:517-518):
#    public float getDisplayScale(){
#        return camerascale;
#     }
# The raw camerascale field (the displayed scale) -- not
# targetscale; getScale() below reads the other field.
static func source_renderer_get_display_scale_state(camera_scale: float) -> Dictionary:
	return {"display_scale": camera_scale}

# Renderer.minScale() (N2671, Renderer.java:521-524):
#     public float minScale(){
#         if(control.input.logicCutscene) return Scl.scl(minZoom);
#         return Scl.scl(minZoomInGame);
#     }
# Frame: the logicCutscene bool, both zoom fields and the
# arc Scl factors precomputed -- Scl.scl(amount) returns
# amount * scl * debugScale (arc Scl.java:37). GD does the
# branch and the multiply itself. Between getDisplayScale
# (517) and maxScale (526) in Java order.
static func source_renderer_min_scale_state(logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var amount: float = min_zoom if logic_cutscene else min_zoom_in_game
	return {"min_scale": amount * scl * debug_scale}

# Renderer.maxScale() (N2671, Renderer.java:526-529):
#     public float maxScale(){
#         if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));
#         return Mathf.round(Scl.scl(maxZoomInGame));
#     }
# Frame as minScale above. arc Mathf.round(float) is
# round-half-up ((int)(value + BIG_ENOUGH_ROUND) -
# BIG_ENOUGH_INT, arc Mathf.java:500-502), modeled as
# floor(value + 0.5) for these positive scales and returned
# as float like Java. Between minScale (521) and getScale
# (531) in Java order.
static func source_renderer_max_scale_state(logic_cutscene: bool, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var amount: float = max_zoom if logic_cutscene else max_zoom_in_game
	return {"max_scale": floor(amount * scl * debug_scale + 0.5)}

# Renderer.getScale() (Renderer.java:531-532):
#    public float getScale(){
#        return targetscale;
#     }
# The targetscale field itself -- the target the camera
# scale eases toward, as written by setScale before
# clamping. No clamping is copied here.
static func source_renderer_get_scale_state(target_scale: float) -> Dictionary:
	return {"scale": target_scale}

# Renderer.setScale(float) (Renderer.java:535-538, N2700):
# Frame: pure float state; targetscale assigned the argument,
# then the already-ported clampScale() above is called
# directly with its frame inputs.
static func source_renderer_set_scale_state(scale_value: float, logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var clamped: Dictionary = source_renderer_clamp_scale_state(_renderer_f32(scale_value), logic_cutscene, min_zoom, min_zoom_in_game, max_zoom, max_zoom_in_game, scl, debug_scale)
	return {"target_scale": _renderer_f32(clamped.get("target_scale"))}

# Renderer.isLaunching() (Renderer.java:540-541):
#    public boolean isLaunching(){
#        return launching;
#     }
# The launching flag, set by the launch sequence --
# independent of landTime (isCutscene above is the
# landTime test).
static func source_renderer_is_launching_state(launching: bool) -> Dictionary:
	return {"is_launching": launching}

# Renderer.getLandTime() (Renderer.java:544-545):
#    public float getLandTime(){
#        return landTime;
#     }
# The raw landTime field behind isCutscene() and
# landScale() above. getLandTimeIn() below is the
# fraction form, a different method.
static func source_renderer_get_land_time_state(land_time: float) -> Dictionary:
	return {"land_time": land_time}

# Renderer.getLandTimeIn() (Renderer.java:548-553, N2700):
# Frame: pure float state; null animator returns exactly 0;
# fin = landTime / launchDuration in float32, inverted as
# 1 - fin when not launching. Java does not clamp, so
# out-of-range fractions pass through.
static func source_renderer_get_land_time_in_state(launch_animator_present: bool, land_time: float, launch_duration: float, launching: bool) -> Dictionary:
	if not launch_animator_present:
		return {"land_time_in": 0.0}
	var fin: float = _renderer_f32(land_time / launch_duration)
	if not launching:
		fin = _renderer_f32(1.0 - fin)
	return {"land_time_in": fin}

# Renderer.showLanding(LaunchAnimator) (N2914,
# Renderer.java:555-562): descriptor frame.
# The animator is a token, its three calls are
# ops with callee-result values and throw
# flags. Assignment order is bug-faithful: the
# animator field and launching=false land
# first, so a null animator throws at the
# duration read with both already overwritten
# and landTime/camerascale keeping their old
# values. beginLaunch(false) runs before the
# camerascale read, so its throw keeps the old
# camerascale while a zoom throw still has
# beginLaunch already done. No input hides
# here, unlike the launch leg after it, and
# targetscale is never touched. After
# getLandTimeIn (548) in Java order.
static func source_renderer_show_landing_state(land_core: Variant, launch_duration: float, launch_duration_throws: bool, begin_launch_throws: bool, zoom_launch: float, zoom_launch_throws: bool, previous_launch_animator: Variant, previous_launching: bool, previous_land_time: float, previous_camerascale: float, previous_targetscale: float) -> Dictionary:
	var ops: Array = []
	var result := {"ops": ops, "launch_animator": land_core, "launching": false, "land_time": previous_land_time, "camerascale": previous_camerascale, "targetscale": previous_targetscale, "launch_duration_called": false, "begin_launch_called": false, "zoom_launch_called": false, "thrown_error": null, "thrown_stage": null}
	result["launch_duration_called"] = true
	ops.append(["launch_duration"])
	if land_core == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "launch_duration"
		return result
	if launch_duration_throws:
		result["thrown_error"] = "launch_duration_throw"
		result["thrown_stage"] = "launch_duration"
		return result
	result["land_time"] = _renderer_f32(launch_duration)
	result["begin_launch_called"] = true
	ops.append(["begin_launch", false])
	if begin_launch_throws:
		result["thrown_error"] = "begin_launch_throw"
		result["thrown_stage"] = "begin_launch"
		return result
	result["zoom_launch_called"] = true
	ops.append(["zoom_launch"])
	if zoom_launch_throws:
		result["thrown_error"] = "zoom_launch_throw"
		result["thrown_stage"] = "zoom_launch"
		return result
	result["camerascale"] = _renderer_f32(zoom_launch)
	return result

# Renderer.showLaunch(LaunchAnimator) (N2915,
# Renderer.java:564-574): descriptor frame.
# The three input hides are ops attempted in
# order before any field assignment, so a hide
# throw keeps every field at its old value and
# later hides never run. Only then the animator
# field and launching=true land, so a null
# animator throws at the duration read with the
# hides done and both fields overwritten while
# landTime keeps its old value. beginLaunch
# with true is the last call. camerascale is
# never assigned on this leg, unlike the
# landing leg before it, and targetscale is
# never touched. After showLanding (555) in
# Java order.
static func source_renderer_show_launch_state(land_core: Variant, hide_config_throws: bool, hide_plan_config_throws: bool, hide_inv_throws: bool, launch_duration: float, launch_duration_throws: bool, begin_launch_throws: bool, previous_launch_animator: Variant, previous_launching: bool, previous_land_time: float, previous_camerascale: float, previous_targetscale: float) -> Dictionary:
	var ops: Array = []
	var result := {"ops": ops, "launch_animator": previous_launch_animator, "launching": previous_launching, "land_time": previous_land_time, "camerascale": previous_camerascale, "targetscale": previous_targetscale, "hide_config_called": false, "hide_plan_config_called": false, "hide_inv_called": false, "launch_duration_called": false, "begin_launch_called": false, "thrown_error": null, "thrown_stage": null}
	result["hide_config_called"] = true
	ops.append(["hide_config"])
	if hide_config_throws:
		result["thrown_error"] = "hide_config_throw"
		result["thrown_stage"] = "hide_config"
		return result
	result["hide_plan_config_called"] = true
	ops.append(["hide_plan_config"])
	if hide_plan_config_throws:
		result["thrown_error"] = "hide_plan_config_throw"
		result["thrown_stage"] = "hide_plan_config"
		return result
	result["hide_inv_called"] = true
	ops.append(["hide_inv"])
	if hide_inv_throws:
		result["thrown_error"] = "hide_inv_throw"
		result["thrown_stage"] = "hide_inv"
		return result
	result["launch_animator"] = land_core
	result["launching"] = true
	result["launch_duration_called"] = true
	ops.append(["launch_duration"])
	if land_core == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "launch_duration"
		return result
	if launch_duration_throws:
		result["thrown_error"] = "launch_duration_throw"
		result["thrown_stage"] = "launch_duration"
		return result
	result["land_time"] = _renderer_f32(launch_duration)
	result["begin_launch_called"] = true
	ops.append(["begin_launch", true])
	if begin_launch_throws:
		result["thrown_error"] = "begin_launch_throw"
		result["thrown_stage"] = "begin_launch"
		return result
	return result


# Map screenshot descriptor: memory guard with the
# parked info callee, frame buffer capture with the
# unported draw callee as an op, restore only on
# the success leg, executor lambda and posted fade
# lambda as descriptor events. A throw inside the
# capture is caught, logged and shown, and the lod
# flag always resets in the finally leg. After
# showLaunch (564) in Java order, last Renderer
# method before the inner class.
static func source_renderer_take_map_screenshot_state(world_width: int, world_height: int, tilesize: int, check_screenshot_memory: bool, mobile: bool, show_info_throws: bool, prior_lod_disable: bool, prior_draw_weather: bool, prior_disable_ui: bool, camera_width: float, camera_height: float, camera_position_x: float, camera_position_y: float, frame_buffer_throws: bool, buffer_begin_throws: bool, draw_throws: bool, draw_flush_throws: bool, pixels_throws: bool, lines: PackedByteArray, buffer_end_throws: bool, buffer_dispose_throws: bool, submit_throws: bool, invoke_submit: bool, pixmap_throws: bool, buffers_copy_throws: bool, screenshot_directory: String, time_millis: int, write_png_throws: bool, pixmap_dispose_throws: bool, post_throws: bool, invoke_post: bool, bundle_screenshot_format: String, show_info_fade_throws: bool, log_err_throws: bool, show_exception_throws: bool) -> Dictionary:
	var ops: Array = []
	var w := wrapi(world_width * tilesize, -2147483648, 2147483648)
	var h := wrapi(world_height * tilesize, -2147483648, 2147483648)
	var memory := wrapi(wrapi(w * h, -2147483648, 2147483648) * 4, -2147483648, 2147483648) / 1024 / 1024
	var result := {"ops": ops, "w": w, "h": h, "memory": memory, "returned_early": false, "lod_disable": prior_lod_disable, "draw_weather": prior_draw_weather, "disable_ui": prior_disable_ui, "camera_width": _renderer_f32(camera_width), "camera_height": _renderer_f32(camera_height), "camera_position_x": _renderer_f32(camera_position_x), "camera_position_y": _renderer_f32(camera_position_y), "buffer_disposed": false, "submitted": false, "lambda_result": null, "post_result": null, "caught_stage": null, "thrown_error": null, "thrown_stage": null}
	if check_screenshot_memory and memory >= (65 if mobile else 120):
		ops.append(["show_info", "@screenshot.invalid"])
		if show_info_throws:
			result["thrown_error"] = "show_info_throw"
			result["thrown_stage"] = "show_info"
			return result
		result["returned_early"] = true
		return result
	var caught_stage: Variant = null
	result["lod_disable"] = true
	ops.append(["lod_disable", true])
	ops.append(["frame_buffer_create", w, h])
	if frame_buffer_throws:
		caught_stage = "frame_buffer"
	if caught_stage == null:
		result["draw_weather"] = false
		var vp_w := _renderer_f32(camera_width)
		var vp_h := _renderer_f32(camera_height)
		var px := _renderer_f32(camera_position_x)
		var py := _renderer_f32(camera_position_y)
		result["disable_ui"] = true
		result["camera_width"] = _renderer_f32(float(w))
		result["camera_height"] = _renderer_f32(float(h))
		result["camera_position_x"] = _renderer_f32(_renderer_f32(float(w) / 2.0) + _renderer_f32(float(tilesize) / 2.0))
		result["camera_position_y"] = _renderer_f32(_renderer_f32(float(h) / 2.0) + _renderer_f32(float(tilesize) / 2.0))
		ops.append(["buffer_begin", "clear"])
		if buffer_begin_throws:
			caught_stage = "buffer_begin"
		if caught_stage == null:
			ops.append(["draw"])
			if draw_throws:
				caught_stage = "draw"
		if caught_stage == null:
			ops.append(["draw_flush"])
			if draw_flush_throws:
				caught_stage = "draw_flush"
		if caught_stage == null:
			ops.append(["get_frame_buffer_pixels", 0, 0, w, h, true])
			if pixels_throws:
				caught_stage = "get_frame_buffer_pixels"
		if caught_stage == null:
			ops.append(["buffer_end"])
			if buffer_end_throws:
				caught_stage = "buffer_end"
		if caught_stage == null:
			result["disable_ui"] = false
			result["camera_width"] = vp_w
			result["camera_height"] = vp_h
			result["camera_position_x"] = px
			result["camera_position_y"] = py
			result["draw_weather"] = true
			ops.append(["buffer_dispose"])
			if buffer_dispose_throws:
				caught_stage = "buffer_dispose"
			else:
				result["buffer_disposed"] = true
		if caught_stage == null:
			ops.append(["submit"])
			if submit_throws:
				caught_stage = "submit"
			else:
				result["submitted"] = true
	if caught_stage != null:
		result["caught_stage"] = caught_stage
		ops.append(["log_err", caught_stage])
		if log_err_throws:
			result["thrown_error"] = "log_err_throw"
			result["thrown_stage"] = "log_err"
			result["lod_disable"] = false
			return result
		ops.append(["show_exception", "@screenshot.error", caught_stage])
		if show_exception_throws:
			result["thrown_error"] = "show_exception_throw"
			result["thrown_stage"] = "show_exception"
			result["lod_disable"] = false
			return result
	result["lod_disable"] = false
	if result["submitted"] == true and invoke_submit:
		var lambda_ops: Array = []
		var work := PackedByteArray(lines)
		var lambda_result := {"ops": lambda_ops, "lines": work, "file": null, "pixmap_disposed": false, "posted": false, "thrown_error": null, "thrown_stage": null}
		var lambda_stage: Variant = null
		var i := 0
		while i < work.size():
			if i + 3 >= work.size():
				lambda_stage = "alpha_loop"
				break
			work[i + 3] = 255
			i += 4
		lambda_result["lines"] = work
		if lambda_stage == null:
			lambda_ops.append(["pixmap_create", w, h])
			if pixmap_throws:
				lambda_stage = "pixmap_create"
		if lambda_stage == null:
			lambda_ops.append(["buffers_copy", 0, work.size()])
			if buffers_copy_throws:
				lambda_stage = "buffers_copy"
		if lambda_stage == null:
			var file := screenshot_directory + "screenshot-" + str(time_millis) + ".png"
			lambda_result["file"] = file
			lambda_ops.append(["write_png", file])
			if write_png_throws:
				lambda_stage = "write_png"
			if lambda_stage == null:
				lambda_ops.append(["pixmap_dispose"])
				if pixmap_dispose_throws:
					lambda_stage = "pixmap_dispose"
				else:
					lambda_result["pixmap_disposed"] = true
			if lambda_stage == null:
				lambda_ops.append(["app_post"])
				if post_throws:
					lambda_stage = "app_post"
				else:
					lambda_result["posted"] = true
		if lambda_stage != null:
			lambda_result["thrown_error"] = str(lambda_stage) + "_throw"
			lambda_result["thrown_stage"] = lambda_stage
		result["lambda_result"] = lambda_result
		if lambda_result["posted"] == true and invoke_post:
			var text := bundle_screenshot_format.replace("{0}", str(lambda_result["file"]))
			var post_result := {"ops": [["show_info_fade", text]], "text": text, "thrown_error": null, "thrown_stage": null}
			if show_info_fade_throws:
				post_result["thrown_error"] = "show_info_fade_throw"
				post_result["thrown_stage"] = "show_info_fade"
			result["post_result"] = post_result
	return result
