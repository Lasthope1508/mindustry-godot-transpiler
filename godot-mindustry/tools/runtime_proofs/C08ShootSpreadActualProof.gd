extends Node

const Pattern = preload("res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd")
const Spread = preload("res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd")
const Derived = preload("res://tools/runtime_proofs/C08ShootSpreadActualDerived.gd")
const Handler = preload("res://tools/runtime_proofs/C08ShootSpreadActualHandler.gd")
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
	return "2143289344" if is_nan(value) else str(PackedFloat32Array([value]).to_byte_array().decode_u32(0))

func _as_base(pattern: Pattern, handler: Object, incrementer: Object) -> Variant:
	return pattern.java_invoke_shoot__int_BulletHandler_Runnable([-2147483648, handler, incrementer])

func get_proof_state() -> Dictionary:
	return proof_state

func _ready() -> void:
	var matches: Dictionary = {}
	for key in "source_metadata actual_inheritance default_constructor source_constructor inherited_defaults circle_fresh circle_lexical circle_zero_inf circle_float32 matrix_normal base_typed_virtual zero_xy null_mover unused_totalshots ignored_incrementer inherited_twoarg legacy_projection same_throwable same_completion stop_on_throw null_empty null_positive live_shrink live_grow live_delays live_spread fourarg_normal fourarg_throw float32_rows".split(" "):
		matches[key] = true
	var metadata: Dictionary = Spread.JAVA_METADATA_mindustry_entities_pattern_ShootSpread
	matches.source_metadata = metadata.JAVA_QUALIFIED_NAME == "mindustry.entities.pattern.ShootSpread" and metadata.JAVA_EXTENDS == "ShootPattern" and metadata.JAVA_METHODS.size() == 2 and metadata.JAVA_METHODS[1].name == "shoot" and metadata.JAVA_FIELDS.size() == 1
	var initial = Spread.new()
	matches.actual_inheritance = initial is Pattern and initial.get_script().get_base_script() == Pattern
	matches.default_constructor = initial.shots == 1 and initial.spread == 5.0
	matches.inherited_defaults = _bits(initial.firstShotDelay) == "0" and _bits(initial.shotDelay) == "0"
	var explicit = Spread.new([3, 2.5])
	matches.source_constructor = explicit.shots == 3 and explicit.spread == 2.5 and explicit.firstShotDelay == 0.0 and explicit.shotDelay == 0.0
	var circle_rows: Array = []
	for points in [-2147483648, -16777217, -3, -1, 0, 1, 3, 7, 16777217, 2147483647]:
		var circle = Spread.java_method_circle_0([points])
		var inherited_circle = Derived.java_method_circle_0([points])
		matches.circle_fresh = matches.circle_fresh and not is_same(circle, inherited_circle)
		matches.circle_lexical = matches.circle_lexical and circle.get_script() == Spread and inherited_circle.get_script() == Spread and circle.shots == points and inherited_circle.shots == points
		matches.circle_zero_inf = matches.circle_zero_inf and (points != 0 or _bits(circle.spread) == "2139095040")
		matches.circle_float32 = matches.circle_float32 and _bits(circle.spread) == _bits(inherited_circle.spread) and circle.firstShotDelay == 0.0 and circle.shotDelay == 0.0
		circle_rows.append(str(points) + "," + _bits(circle.spread))
	matches.circle_float32 = matches.circle_float32 and "\n".join(circle_rows).sha256_text() == "18b657cf46402944ba1eebeec81f0e7a39ccb822976624331237efb18dd95c76"
	var patterns := ["00000000", "00000080", "01000000", "ffff7f7f", "0100803f", "0000807f", "000080ff", "0000c07f", "000040c0"]
	var rows: Array = []
	var cases := 0
	var incrementer = Incrementer.new()
	for shots_value in [0, 1, 2, 3, 4, 7]:
		for bits in patterns:
			for delays in range(2):
				var pattern = Spread.new([shots_value, bits.hex_decode().decode_float(0)])
				pattern.firstShotDelay = -3.0 if delays == 1 else 0.0
				pattern.shotDelay = "0100803f".hex_decode().decode_float(0) if delays == 1 else 0.0
				var handler = Handler.new()
				handler.target = pattern
				var result = _as_base(pattern, handler, incrementer)
				cases += 1
				matches.matrix_normal = matches.matrix_normal and result.kind == Completion.Kind.NORMAL_VOID
				matches.unused_totalshots = matches.unused_totalshots and handler.calls == shots_value
				for event in handler.events:
					matches.zero_xy = matches.zero_xy and _bits(event[0]) == "0" and _bits(event[1]) == "0"
					matches.null_mover = matches.null_mover and event[4] == null
					rows.append(_bits(event[0]) + "," + _bits(event[1]) + "," + _bits(event[2]) + "," + _bits(event[3]))
	matches.ignored_incrementer = incrementer.calls == 0
	# Independent unchanged upstream Java oracle, Float.floatToIntBits NaN policy.
	matches.float32_rows = rows.size() == 306 and "\n".join(rows).sha256_text() == "db827c243b44d6fc19154e54a8f9143c8138c53a21795ebf1faeee9c075179e8"
	var virtual_pattern = Spread.new([3, 5.0])
	var virtual_handler = Handler.new()
	_as_base(virtual_pattern, virtual_handler, null)
	matches.base_typed_virtual = virtual_handler.events.size() == 3 and virtual_handler.events[0][2] == -5.0 and virtual_handler.events[1][2] == 0.0 and virtual_handler.events[2][2] == 5.0
	var base_handler = Handler.new()
	var base_result = virtual_pattern.java_invoke_shoot__int_BulletHandler([0, base_handler])
	matches.inherited_twoarg = base_result.kind == Completion.Kind.NORMAL_VOID and base_handler.events.size() == 3
	for event in base_handler.events:
		matches.inherited_twoarg = matches.inherited_twoarg and event[2] == 0.0
	var legacy = virtual_pattern.java_method_shoot_0([9, 2, 3.0, 4.0, true])
	matches.legacy_projection = legacy is Dictionary and legacy.events.size() == 2 and legacy.events[0].delay == 3.0 and legacy.events[1].delay == 7.0 and virtual_pattern.shots == 3
	var failing = Handler.new()
	failing.mode = "throw"
	var abrupt = _as_base(virtual_pattern, failing, null)
	matches.same_throwable = abrupt.kind == Completion.Kind.THROW and is_same(abrupt.payload, failing.throwable)
	matches.same_completion = is_same(abrupt, failing.last_completion)
	matches.stop_on_throw = failing.calls == 1 and failing.events.size() == 1
	for shots_value in [0, -1, -2147483648]:
		var empty = Spread.new([shots_value, 5.0])
		matches.null_empty = matches.null_empty and _as_base(empty, null, null).kind == Completion.Kind.NORMAL_VOID
	var missing = _as_base(virtual_pattern, null, null)
	matches.null_positive = missing.kind == Completion.Kind.THROW and missing.payload is NPE
	for mode in ["shrink", "grow", "delays", "spread"]:
		var pattern = Spread.new([1 if mode == "grow" else 3, 5.0])
		var handler = Handler.new()
		handler.target = pattern
		handler.mode = mode
		var result = _as_base(pattern, handler, null)
		if mode == "shrink":
			matches.live_shrink = result.kind == Completion.Kind.NORMAL_VOID and handler.calls == 1
		elif mode == "grow":
			matches.live_grow = result.kind == Completion.Kind.NORMAL_VOID and handler.calls == 3 and handler.events[0][2] == 0.0 and handler.events[1][2] == 0.0 and handler.events[2][2] == 5.0
		elif mode == "delays":
			matches.live_delays = handler.calls == 3 and handler.events[0][3] == 0.0 and handler.events[1][3] == 12.0 and handler.events[2][3] == 14.0
		else:
			matches.live_spread = handler.calls == 3 and handler.events[0][2] == -5.0 and handler.events[1][2] == 0.0 and handler.events[2][2] == 10.0
	var four = FourOverride.new()
	var normal_four = _as_base(virtual_pattern, four, null)
	matches.fourarg_normal = normal_four.kind == Completion.Kind.NORMAL_VOID and four.calls4 == 3 and four.calls5 == 0
	four = FourOverride.new()
	four.throws = true
	var abrupt_four = _as_base(virtual_pattern, four, null)
	matches.fourarg_throw = abrupt_four.kind == Completion.Kind.THROW and is_same(abrupt_four, four.last_completion) and is_same(abrupt_four.payload, four.throwable) and four.calls4 == 1 and four.calls5 == 0
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"matches": matches, "cases": cases, "rows": rows, "circle_rows": circle_rows, "version": build, "scope": "Actual ShootSpread/source inheritance/static circle; handler witnesses; Weapon/Turret loops open"}
	print("C08_SHOOT_SPREAD_ACTUAL " + JSON.stringify(proof_state))
	if "--proof-cli" in OS.get_cmdline_user_args():
		get_tree().quit(0 if not matches.values().has(false) else 1)
