# UNEXECUTED source-derived RED proof draft; no allocation or result claim.
extends Node
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _bits(value: float) -> PackedByteArray:
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	return bytes

func _finish(proof: Dictionary, identity: String) -> void:
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof(identity, proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))

func _ready() -> void:
	var proof: Dictionary = {"resource_present": false, "source_nested_identity": false, "source_fields": false, "fresh_defaults": false, "fresh_independent": false, "set_abi": false, "set_returns_receiver": false, "target_reference_identity": false, "nullable_target": false, "repeated_replace": false, "other_receiver_unchanged": false, "asymmetric_round_vs_signedzero": false, "asymmetric_overflow_vs_subnormal": false, "asymmetric_nan_vs_finite": false, "asymmetric_finite_vs_infinity": false, "no_outer_resource_dependency": false, "x_positive_zero": false, "y_positive_zero": false, "same_receiver_positive_zero": false, "target_preserved_positive_zero": false, "x_negative_zero": false, "y_negative_zero": false, "same_receiver_negative_zero": false, "target_preserved_negative_zero": false, "x_one": false, "y_one": false, "same_receiver_one": false, "target_preserved_one": false, "x_negative": false, "y_negative": false, "same_receiver_negative": false, "target_preserved_negative": false, "x_minimum_subnormal": false, "y_minimum_subnormal": false, "same_receiver_minimum_subnormal": false, "target_preserved_minimum_subnormal": false, "x_minimum_normal": false, "y_minimum_normal": false, "same_receiver_minimum_normal": false, "target_preserved_minimum_normal": false, "x_tie_even": false, "y_tie_even": false, "same_receiver_tie_even": false, "target_preserved_tie_even": false, "x_above_tie": false, "y_above_tie": false, "same_receiver_above_tie": false, "target_preserved_above_tie": false, "x_decimal": false, "y_decimal": false, "same_receiver_decimal": false, "target_preserved_decimal": false, "x_integer_round": false, "y_integer_round": false, "same_receiver_integer_round": false, "target_preserved_integer_round": false, "x_positive_infinity": false, "y_positive_infinity": false, "same_receiver_positive_infinity": false, "target_preserved_positive_infinity": false, "x_negative_infinity": false, "y_negative_infinity": false, "same_receiver_negative_infinity": false, "target_preserved_negative_infinity": false, "x_finite_overflow": false, "y_finite_overflow": false, "same_receiver_finite_overflow": false, "target_preserved_finite_overflow": false, "x_nan": false, "y_nan": false, "same_receiver_nan": false, "target_preserved_nan": false}
	var path: String = "res://src/generated/classes/mindustry/entities/Damage/Collided.gd"
	proof["resource_present"] = ResourceLoader.exists(path)
	if not proof["resource_present"]:
		_finish(proof, "C08DamageCollidedSetProof")
		return
	var script: Variant = load(path)
	var constants: Dictionary = script.get_script_constant_map()
	proof["source_nested_identity"] = constants.get("JAVA_QUALIFIED_NAME") == "mindustry.entities.Damage.Collided" and constants.get("JAVA_ENCLOSING_TYPE") == "mindustry.entities.Damage"
	var receiver: Variant = script.new()
	var second: Variant = script.new()
	var fields: Array = []
	for property in script.get_script_property_list():
		if property["name"] in ["x", "y", "target"]:
			fields.append(property["name"])
	fields.sort()
	proof["source_fields"] = fields == ["target", "x", "y"]
	proof["fresh_defaults"] = _bits(receiver.x) == _bits(0.0) and _bits(receiver.y) == _bits(0.0) and receiver.target == null
	proof["fresh_independent"] = not is_same(receiver, second)
	proof["set_abi"] = false
	for method in script.get_script_method_list():
		if method["name"] == "java_method_set_0":
			# Godot 4.6.2 reflects an empty Array default as null. Pin the
			# actual emitted default as well as its reflected arity and type.
			proof["set_abi"] = method["args"].size() == 1 and method["args"][0]["name"] == "_args" and method["args"][0]["type"] == TYPE_ARRAY and method["default_args"].size() == 1 and "func java_method_set_0(_args: Array = []) -> Variant:" in script.source_code and method["return"]["type"] == TYPE_NIL and (method["return"].get("usage", 0) & PROPERTY_USAGE_NIL_IS_VARIANT) != 0
	if not proof["set_abi"]:
		_finish(proof, "C08DamageCollidedSetProof")
		return
	# Opaque reference transport witness only; no Teamc implementation claim.
	var target: Variant = RefCounted.new()
	var returned: Variant = receiver.java_method_set_0([4.5, -9.25, target])
	proof["set_returns_receiver"] = is_same(returned, receiver) and receiver.x == 4.5 and receiver.y == -9.25
	proof["target_reference_identity"] = is_same(receiver.target, target)
	returned = receiver.java_method_set_0([-1.0, 2.0, null])
	proof["nullable_target"] = receiver.target == null and is_same(returned, receiver)
	var replacement: Variant = RefCounted.new()
	returned = receiver.java_method_set_0([17.0, 19.0, replacement])
	proof["repeated_replace"] = receiver.x == 17.0 and receiver.y == 19.0 and is_same(receiver.target, replacement) and is_same(returned, receiver)
	proof["other_receiver_unchanged"] = _bits(second.x) == _bits(0.0) and _bits(second.y) == _bits(0.0) and second.target == null
	# Direct resource dependency check is necessary, not proof of all Java clinit.
	proof["no_outer_resource_dependency"] = true
	for dependency in ResourceLoader.get_dependencies(path):
		if "res://src/generated/classes/mindustry/entities/Damage.gd" in str(dependency):
			proof["no_outer_resource_dependency"] = false
	var vectors: Array = [
		["positive_zero", 0.0, 0.0],
		["negative_zero", -0.0, -0.0],
		["one", 1.0, 1.0],
		["negative", -13.5, -13.5],
		["minimum_subnormal", pow(2.0, -149), pow(2.0, -149)],
		["minimum_normal", pow(2.0, -126), pow(2.0, -126)],
		["tie_even", 1.0 + pow(2.0, -24), 1.0],
		["above_tie", 1.0 + pow(2.0, -24) + pow(2.0, -52), 1.0 + pow(2.0, -23)],
		["decimal", 0.1, 0.100000001490116119384765625],
		["integer_round", 16777217.0, 16777216.0],
		["positive_infinity", INF, INF],
		["negative_infinity", -INF, -INF],
		["finite_overflow", 1.0e300, INF],
		["nan", NAN, NAN],
	]
	for vector in vectors:
		returned = receiver.java_method_set_0([vector[1], vector[1], target])
		var expected: float = vector[2]
		proof["x_" + vector[0]] = is_nan(receiver.x) if is_nan(expected) else _bits(receiver.x) == _bits(expected)
		proof["y_" + vector[0]] = is_nan(receiver.y) if is_nan(expected) else _bits(receiver.y) == _bits(expected)
		proof["same_receiver_" + vector[0]] = is_same(returned, receiver)
		proof["target_preserved_" + vector[0]] = is_same(receiver.target, target)
	var pairs: Array = [
		["round_vs_signedzero", 1.0 + pow(2.0, -24) + pow(2.0, -52), -0.0, 1.0 + pow(2.0, -23), -0.0],
		["overflow_vs_subnormal", -1.0e300, pow(2.0, -149), -INF, pow(2.0, -149)],
		["nan_vs_finite", NAN, 17.25, NAN, 17.25],
		["finite_vs_infinity", pow(2.0, -126), INF, pow(2.0, -126), INF],
	]
	for pair in pairs:
		returned = receiver.java_method_set_0([pair[1], pair[2], replacement])
		var x_ok: bool = is_nan(receiver.x) if is_nan(pair[3]) else _bits(receiver.x) == _bits(pair[3])
		var y_ok: bool = is_nan(receiver.y) if is_nan(pair[4]) else _bits(receiver.y) == _bits(pair[4])
		proof["asymmetric_" + pair[0]] = x_ok and y_ok and is_same(returned, receiver) and is_same(receiver.target, replacement)
	_finish(proof, "C08DamageCollidedSetProof")
