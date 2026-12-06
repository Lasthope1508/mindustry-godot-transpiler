extends Node

const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

class DerivedGroup:
	extends "res://src/generated/classes/mindustry/entities/EntityGroup.gd"
	pass


func _ready() -> void:
	var group_script: Variant = load("res://src/generated/classes/mindustry/entities/EntityGroup.gd")
	var next_method: Dictionary = {}
	var check_method: Dictionary = {}
	for method in group_script.get_script_method_list():
		if method["name"] == "java_method_nextId_0":
			next_method = method
		if method["name"] == "java_method_checkNextId_1":
			check_method = method
	var proof: Dictionary = {}
	proof["typed_static_entrypoints"] = not next_method.is_empty() and not check_method.is_empty() and (next_method["flags"] & METHOD_FLAG_STATIC) != 0 and (check_method["flags"] & METHOD_FLAG_STATIC) != 0 and next_method["return"]["type"] == TYPE_INT and check_method["return"]["type"] == TYPE_NIL
	for key in ["initial_zero", "first_id_and_increment", "primitive_return", "aliases_share_counter", "check_then_next", "lower_equal_preserve", "threshold_minus_one", "threshold_resets", "max_resets", "min_increment", "negative_increment", "overflow_before_max", "negative_check", "check_max_minus_one_then_reset", "derived_shares_base", "base_after_derived", "metadata_unchanged", "counter_restored"]:
		proof[key] = false
	if proof["typed_static_entrypoints"]:
		var initial: int = group_script.lastId
		proof["initial_zero"] = initial == 0
		var id: Variant = group_script.java_method_nextId_0()
		proof["first_id_and_increment"] = id == 0 and group_script.lastId == 1
		proof["primitive_return"] = typeof(id) == TYPE_INT
		var alias: Variant = load("res://src/generated/classes/mindustry/entities/EntityGroup.gd")
		id = alias.java_method_nextId_0()
		proof["aliases_share_counter"] = is_same(alias, group_script) and id == 1 and group_script.lastId == 2
		group_script.java_method_checkNextId_1([40])
		id = alias.java_method_nextId_0()
		proof["check_then_next"] = id == 41 and group_script.lastId == 42
		group_script.java_method_checkNextId_1([3])
		group_script.java_method_checkNextId_1([41])
		proof["lower_equal_preserve"] = group_script.lastId == 42
		for row in [[2147483644, 2147483644, 2147483645, "threshold_minus_one"], [2147483645, 0, 1, "threshold_resets"], [2147483647, 0, 1, "max_resets"], [-2147483648, -2147483648, -2147483647, "min_increment"], [-5, -5, -4, "negative_increment"]]:
			group_script.lastId = row[0]
			id = alias.java_method_nextId_0()
			proof[row[3]] = id == row[1] and group_script.lastId == row[2]
		group_script.lastId = 3
		alias.java_method_checkNextId_1([2147483647])
		proof["overflow_before_max"] = group_script.lastId == 3
		group_script.lastId = -10
		alias.java_method_checkNextId_1([-4])
		proof["negative_check"] = group_script.lastId == -3
		group_script.lastId = 0
		alias.java_method_checkNextId_1([2147483646])
		var at_max: bool = group_script.lastId == 2147483647
		id = group_script.java_method_nextId_0()
		proof["check_max_minus_one_then_reset"] = at_max and id == 0 and group_script.lastId == 1
		var derived_script: Variant = DerivedGroup
		group_script.lastId = 71
		id = derived_script.java_method_nextId_0()
		proof["derived_shares_base"] = id == 71 and group_script.lastId == 72 and derived_script.lastId == 72
		derived_script.java_method_checkNextId_1([90])
		id = group_script.java_method_nextId_0()
		proof["base_after_derived"] = id == 91 and group_script.lastId == 92 and derived_script.lastId == 92
		group_script.set_meta("proof_sentinel", 17)
		group_script.java_method_nextId_0()
		proof["metadata_unchanged"] = group_script.get_meta("proof_sentinel") == 17
		group_script.remove_meta("proof_sentinel")
		group_script.lastId = initial
		proof["counter_restored"] = group_script.lastId == initial
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EntityGroupGeneratedStaticIdProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))
