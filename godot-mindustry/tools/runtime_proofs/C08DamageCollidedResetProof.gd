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
	var proof: Dictionary = {"resource_present": false, "source_nested_identity": false, "fresh_defaults": false, "reset_abi_void": false, "reset_null_default": false, "external_reference_retained": false, "second_receiver_unchanged": false, "clears_target_positive_zero": false, "preserves_x_positive_zero": false, "preserves_y_positive_zero": false, "idempotent_positive_zero": false, "clears_target_negative_zero": false, "preserves_x_negative_zero": false, "preserves_y_negative_zero": false, "idempotent_negative_zero": false, "clears_target_finite": false, "preserves_x_finite": false, "preserves_y_finite": false, "idempotent_finite": false, "clears_target_negative": false, "preserves_x_negative": false, "preserves_y_negative": false, "idempotent_negative": false, "clears_target_subnormal": false, "preserves_x_subnormal": false, "preserves_y_subnormal": false, "idempotent_subnormal": false, "clears_target_maximum": false, "preserves_x_maximum": false, "preserves_y_maximum": false, "idempotent_maximum": false, "clears_target_nan": false, "preserves_x_nan": false, "preserves_y_nan": false, "idempotent_nan": false, "clears_target_infinity": false, "preserves_x_infinity": false, "preserves_y_infinity": false, "idempotent_infinity": false, "clears_target_negative_infinity": false, "preserves_x_negative_infinity": false, "preserves_y_negative_infinity": false, "idempotent_negative_infinity": false}
	var path: String = "res://src/generated/classes/mindustry/entities/Damage/Collided.gd"
	proof["resource_present"] = ResourceLoader.exists(path)
	if not proof["resource_present"]:
		_finish(proof, "C08DamageCollidedResetProof")
		return
	var script: Variant = load(path)
	proof["source_nested_identity"] = script.get_script_constant_map().get("JAVA_QUALIFIED_NAME") == "mindustry.entities.Damage.Collided"
	var receiver: Variant = script.new()
	var second: Variant = script.new()
	proof["fresh_defaults"] = _bits(receiver.x) == _bits(0.0) and _bits(receiver.y) == _bits(0.0) and receiver.target == null
	proof["reset_abi_void"] = false
	for method in script.get_script_method_list():
		if method["name"] == "java_method_reset_1":
			# Default Array values reflect as null in Godot 4.6.2; the exact
			# source default plus the noarg reset calls below prove [] transport.
			proof["reset_abi_void"] = method["return"]["type"] == TYPE_NIL and "usage" in method["return"] and (method["return"].get("usage", 0) & PROPERTY_USAGE_NIL_IS_VARIANT) == 0 and method["args"].size() == 1 and method["args"][0]["name"] == "_args" and method["args"][0]["type"] == TYPE_ARRAY and method["default_args"].size() == 1 and "func java_method_reset_1(_args: Array = []) -> void:" in script.source_code
	if not receiver.has_method("java_method_reset_1"):
		_finish(proof, "C08DamageCollidedResetProof")
		return
	receiver.java_method_reset_1()
	proof["reset_null_default"] = receiver.target == null and _bits(receiver.x) == _bits(0.0) and _bits(receiver.y) == _bits(0.0)
	var external: Variant = RefCounted.new()
	var vectors: Array = [
		["positive_zero", 0.0],
		["negative_zero", -0.0],
		["finite", 17.25],
		["negative", -3.5],
		["subnormal", pow(2.0, -149)],
		["maximum", pow(2.0, 128) - pow(2.0, 104)],
		["nan", NAN],
		["infinity", INF],
		["negative_infinity", -INF],
	]
	for vector in vectors:
		receiver.x = vector[1]
		receiver.y = -float(vector[1])
		receiver.target = external
		var x_before := _bits(receiver.x)
		var y_before := _bits(receiver.y)
		receiver.java_method_reset_1()
		proof["clears_target_" + vector[0]] = receiver.target == null
		proof["preserves_x_" + vector[0]] = is_nan(receiver.x) if is_nan(vector[1]) else _bits(receiver.x) == x_before
		proof["preserves_y_" + vector[0]] = is_nan(receiver.y) if is_nan(vector[1]) else _bits(receiver.y) == y_before
		receiver.java_method_reset_1()
		proof["idempotent_" + vector[0]] = receiver.target == null and (is_nan(receiver.x) and is_nan(receiver.y) if is_nan(vector[1]) else _bits(receiver.x) == x_before and _bits(receiver.y) == y_before)
	proof["external_reference_retained"] = is_instance_valid(external)
	proof["second_receiver_unchanged"] = _bits(second.x) == _bits(0.0) and _bits(second.y) == _bits(0.0) and second.target == null
	_finish(proof, "C08DamageCollidedResetProof")
