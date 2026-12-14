extends Node

const Pattern = preload("res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd")
const Handler = preload("res://tools/runtime_proofs/C08ShootPatternActualHandler.gd")
const Override = preload("res://tools/runtime_proofs/C08ShootPatternActualOverride.gd")
const FourOverride = preload("res://tools/runtime_proofs/C08ShootPatternActualFourOverride.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")
var proof_state: Dictionary = {}

class Incrementer:
	extends RefCounted
	var calls: int = 0
	func run() -> void:
		calls += 1

func _bits(value: float) -> String:
	# Float.floatToIntBits canonicalizes NaNs; Java specifies no NaN sign/payload.
	if is_nan(value):
		return "2143289344"
	return str(PackedFloat32Array([value]).to_byte_array().decode_u32(0))

func get_proof_state() -> Dictionary:
	return proof_state

func _ready() -> void:
	var matches: Dictionary = {}
	for key in "source_defaults source_fields_mutable same_handler default_chain zero_offsets null_mover normal_void unused_totalshots ignored_incrementer virtual_base3 virtual_null_handler same_throwable same_completion stop_on_throw partial_effects null_zero_iterations null_positive_throw live_bound_shrink live_bound_grow live_delay_fields legacy_projection float32_rows intermediate_float_rounding override4_normal override4_throw".split(" "):
		matches[key] = true
	var initial = Pattern.new()
	matches.source_defaults = initial.shots == 1 and _bits(initial.firstShotDelay) == "0" and _bits(initial.shotDelay) == "0"
	var incrementer = Incrementer.new()
	var patterns := ["00000000", "00000080", "01000000", "ffff7f7f", "0100803f", "0000807f", "000080ff", "0000c07f"]
	var cases := 0
	var rows: Array = []
	for overload in range(2):
		for first in patterns:
			for delay in patterns:
				var pattern = Pattern.new()
				pattern.shots = 3
				pattern.firstShotDelay = first.hex_decode().decode_float(0)
				pattern.shotDelay = delay.hex_decode().decode_float(0)
				var handler = Handler.new()
				handler.target = pattern
				var result = pattern.java_invoke_shoot__int_BulletHandler([-2147483648, handler]) if overload == 0 else pattern.java_invoke_shoot__int_BulletHandler_Runnable([2147483647, handler, incrementer])
				cases += 1
				matches.source_fields_mutable = matches.source_fields_mutable and pattern.shots == 3 and _bits(pattern.firstShotDelay) == _bits(first.hex_decode().decode_float(0))
				matches.normal_void = matches.normal_void and result.kind == Completion.Kind.NORMAL_VOID
				matches.unused_totalshots = matches.unused_totalshots and handler.calls == 3
				matches.same_handler = matches.same_handler and handler.seen_receiver_id == handler.get_instance_id()
				matches.default_chain = matches.default_chain and handler.events.size() == 3
				for event in handler.events:
					matches.zero_offsets = matches.zero_offsets and _bits(event[0]) == "0" and _bits(event[1]) == "0" and _bits(event[2]) == "0"
					matches.null_mover = matches.null_mover and event[4] == null
					rows.append(_bits(event[0]) + "," + _bits(event[1]) + "," + _bits(event[2]) + "," + _bits(event[3]))
	matches.ignored_incrementer = incrementer.calls == 0
	# Independent unchanged upstream Java oracle, canonical NaN bits only.
	matches.float32_rows = rows.size() == 384 and "\n".join(rows).sha256_text() == "dcc2f015ae4efdda45b5e872bbc7ebacee2b01db112a7602ade41746cd720535"
	var rounding_rows: Array = []
	for overload in range(2):
		var rounding_pattern = Pattern.new()
		rounding_pattern.shots = 4
		rounding_pattern.firstShotDelay = -3.0
		rounding_pattern.shotDelay = "0100803f".hex_decode().decode_float(0)
		var rounding_handler = Handler.new()
		var rounding_result = rounding_pattern.java_invoke_shoot__int_BulletHandler([0, rounding_handler]) if overload == 0 else rounding_pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, rounding_handler, null])
		var delay_bits: Array = []
		for event in rounding_handler.events:
			delay_bits.append(_bits(event[3]))
		rounding_rows.append(delay_bits)
		matches.intermediate_float_rounding = matches.intermediate_float_rounding and rounding_result.kind == Completion.Kind.NORMAL_VOID and delay_bits.size() == 4 and delay_bits[3] == "889192448"
		var four_pattern = Pattern.new()
		four_pattern.shots = 2
		var four_handler = FourOverride.new()
		var normal_four = four_pattern.java_invoke_shoot__int_BulletHandler([0, four_handler]) if overload == 0 else four_pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, four_handler, null])
		matches.override4_normal = matches.override4_normal and normal_four.kind == Completion.Kind.NORMAL_VOID and four_handler.calls4 == 2 and four_handler.calls5 == 0
		four_handler = FourOverride.new()
		four_handler.throws = true
		var abrupt_four = four_pattern.java_invoke_shoot__int_BulletHandler([0, four_handler]) if overload == 0 else four_pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, four_handler, null])
		matches.override4_throw = matches.override4_throw and abrupt_four.kind == Completion.Kind.THROW and is_same(abrupt_four, four_handler.last_completion) and is_same(abrupt_four.payload, four_handler.throwable) and four_handler.calls4 == 1 and four_handler.calls5 == 0
	var derived = Override.new()
	var virtual_handler = Handler.new()
	var virtual_result = derived.java_invoke_shoot__int_BulletHandler_Runnable([123, virtual_handler, incrementer])
	matches.virtual_base3 = derived.calls == 1 and derived.seen_args == [123, virtual_handler] and virtual_result.kind == Completion.Kind.NORMAL_VOID and virtual_handler.calls == 0
	var ignored_null = derived.java_invoke_shoot__int_BulletHandler_Runnable([456, null, null])
	matches.virtual_null_handler = derived.calls == 2 and derived.seen_args == [456, null] and ignored_null.kind == Completion.Kind.NORMAL_VOID
	var sentinel = NPE.new()
	derived.result = Completion.throwing(sentinel)
	var derived_throw = derived.java_invoke_shoot__int_BulletHandler_Runnable([0, null, null])
	matches.same_completion = is_same(derived_throw, derived.result)
	matches.same_throwable = is_same(derived_throw.payload, sentinel)
	for overload in range(2):
		var pattern = Pattern.new()
		pattern.shots = 4
		var handler = Handler.new()
		handler.target = pattern
		handler.mode = "throw"
		var result = pattern.java_invoke_shoot__int_BulletHandler([0, handler]) if overload == 0 else pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, handler, null])
		matches.same_completion = matches.same_completion and is_same(result, handler.last_completion)
		matches.same_throwable = matches.same_throwable and result.kind == Completion.Kind.THROW and is_same(result.payload, handler.throwable)
		matches.stop_on_throw = matches.stop_on_throw and handler.calls == 1
		matches.partial_effects = matches.partial_effects and handler.events.size() == 1 and pattern.shots == 4
		for shots_value in [0, -1, -2147483648]:
			pattern.shots = shots_value
			var empty = pattern.java_invoke_shoot__int_BulletHandler([0, null]) if overload == 0 else pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, null, null])
			matches.null_zero_iterations = matches.null_zero_iterations and empty.kind == Completion.Kind.NORMAL_VOID
		pattern.shots = 1
		var missing = pattern.java_invoke_shoot__int_BulletHandler([0, null]) if overload == 0 else pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, null, null])
		matches.null_positive_throw = matches.null_positive_throw and missing.kind == Completion.Kind.THROW and missing.payload is NPE
		for mode in ["shrink", "grow", "delays"]:
			pattern = Pattern.new()
			pattern.shots = 1 if mode == "grow" else 3
			handler = Handler.new()
			handler.target = pattern
			handler.mode = mode
			var changed = pattern.java_invoke_shoot__int_BulletHandler([0, handler]) if overload == 0 else pattern.java_invoke_shoot__int_BulletHandler_Runnable([0, handler, null])
			if mode == "shrink":
				matches.live_bound_shrink = matches.live_bound_shrink and handler.calls == 1 and changed.kind == Completion.Kind.NORMAL_VOID
			elif mode == "grow":
				matches.live_bound_grow = matches.live_bound_grow and handler.calls == 3 and changed.kind == Completion.Kind.NORMAL_VOID
			else:
				matches.live_delay_fields = matches.live_delay_fields and handler.events.size() == 3 and handler.events[0][3] == 0.0 and handler.events[1][3] == 12.0 and handler.events[2][3] == 14.0
	var legacy = initial.java_method_shoot_0([7, 2, 3.0, 4.0, true])
	matches.legacy_projection = legacy is Dictionary and legacy.events.size() == 2 and legacy.events[0].delay == 3.0 and legacy.events[1].delay == 7.0 and legacy.barrelIncrementerCalls == 0 and initial.shots == 1
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"matches": matches, "cases": cases, "rows": rows, "rounding_rows": rounding_rows, "version": build, "scope": "Actual base ShootPattern overloads and BulletHandler; derived override/handler witnesses; Weapon/Turret loops open"}
	print("C08_SHOOT_PATTERN_ACTUAL " + JSON.stringify(proof_state))
	if "--proof-cli" in OS.get_cmdline_user_args():
		get_tree().quit(0 if not matches.values().has(false) else 1)
