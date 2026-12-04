extends Node

const group_state := preload("res://src/game/SourceEntityGroupState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var integer_types: bool = true
	# Explicit independent Java expectations; no adapter/formula oracle copied.
	var next_cases: Array = [
		{"before": 0, "id": 0, "after": 1, "key": "next_zero_returns_before_increment"},
		{"before": 2147483643, "id": 2147483643, "after": 2147483644, "key": "next_threshold_minus_two"},
		{"before": 2147483644, "id": 2147483644, "after": 2147483645, "key": "next_threshold_minus_one"},
		{"before": 2147483645, "id": 0, "after": 1, "key": "next_threshold_resets"},
		{"before": 2147483646, "id": 0, "after": 1, "key": "next_threshold_plus_one_resets"},
		{"before": 2147483647, "id": 0, "after": 1, "key": "next_max_resets"},
	]
	for row in next_cases:
		var state: Dictionary = {"lastId": row["before"]}
		var result: Dictionary = group_state.source_entity_group_next_id_state(state)
		proof[row["key"]] = result.keys() == ["id"] and result["id"] == row["id"] and state["lastId"] == row["after"]
		integer_types = integer_types and typeof(result["id"]) == TYPE_INT and typeof(state["lastId"]) == TYPE_INT
	var minimum: Dictionary = {"lastId": -2147483648}
	var min_result: Dictionary = group_state.source_entity_group_next_id_state(minimum)
	var negative: Dictionary = {"lastId": -1}
	var negative_result: Dictionary = group_state.source_entity_group_next_id_state(negative)
	proof["next_min_and_negative_values"] = min_result["id"] == -2147483648 and minimum["lastId"] == -2147483647 and negative_result["id"] == -1 and negative["lastId"] == 0
	integer_types = integer_types and typeof(min_result["id"]) == TYPE_INT and typeof(minimum["lastId"]) == TYPE_INT and typeof(negative_result["id"]) == TYPE_INT and typeof(negative["lastId"]) == TYPE_INT
	var check_cases: Array = [
		{"before": 10, "id": 2, "after": 10, "key": "check_preserves_larger_counter"},
		{"before": 10, "id": 10, "after": 11, "key": "check_equal_advances"},
		{"before": -7, "id": -4, "after": -3, "key": "check_negative_cases"},
		{"before": 0, "id": -1, "after": 0, "key": "check_negative_id_does_not_lower_zero"},
		{"before": 0, "id": 2147483646, "after": 2147483647, "key": "check_max_minus_one_sets_max"},
		{"before": 123, "id": 2147483647, "after": 123, "key": "check_max_wraps_before_integer_max"},
		{"before": -2147483648, "id": 2147483647, "after": -2147483648, "key": "check_min_counter_and_max_argument"},
		{"before": 0, "id": -2147483648, "after": 0, "key": "check_min_argument"},
	]
	for row in check_cases:
		var state: Dictionary = {"lastId": row["before"]}
		# Direct Java-void call: inspect mutated state, never invent a result.
		group_state.source_entity_group_check_next_id_state(state, row["id"])
		proof[row["key"]] = state["lastId"] == row["after"]
		integer_types = integer_types and typeof(state["lastId"]) == TYPE_INT
	var extension: Dictionary = {"sentinel": [7, 8]}
	var frame: Dictionary = {"lastId": 0, "extension": extension}
	var alias_a: Dictionary = frame
	var alias_b: Dictionary = frame
	group_state.source_entity_group_check_next_id_state(alias_a, 40)
	var observed_after_check: int = alias_b["lastId"]
	var shared_result: Dictionary = group_state.source_entity_group_next_id_state(alias_b)
	proof["shared_alias_interleaving"] = observed_after_check == 41 and shared_result["id"] == 41 and alias_a["lastId"] == 42 and is_same(alias_a, alias_b)
	group_state.source_entity_group_check_next_id_state(alias_b, 2147483646)
	var observed_high: int = alias_a["lastId"]
	var reset_result: Dictionary = group_state.source_entity_group_next_id_state(alias_a)
	proof["high_check_then_next_resets"] = observed_high == 2147483647 and reset_result["id"] == 0 and alias_b["lastId"] == 1
	proof["preserves_frame_and_extension_identity"] = is_same(frame, alias_a) and is_same(frame, alias_b) and frame.size() == 2 and is_same(frame["extension"], extension) and extension == {"sentinel": [7, 8]}
	proof["check_void_mutation_observed"] = observed_after_check == 41 and observed_high == 2147483647 and frame["lastId"] == 1
	proof["integer_result_and_counter_types"] = integer_types and typeof(shared_result["id"]) == TYPE_INT and typeof(reset_result["id"]) == TYPE_INT and typeof(frame["lastId"]) == TYPE_INT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EntityGroupIdCounterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
