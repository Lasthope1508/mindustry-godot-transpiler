extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- RandomItemFilter.apply(Tiles, GenerateInput) (N2748, maps/filters/RandomItemFilter.java)
	var tiles: Array = [
		{"is_storage": true, "is_core": false, "item_capacity": 100},
		{"is_storage": true, "is_core": true, "item_capacity": 4000},
		{"is_storage": false, "is_core": false, "item_capacity": 0},
		{"is_storage": true, "is_core": false, "item_capacity": 10},
	]
	var drops: Array = [{"item": "copper", "amount": 50}, {"item": "lead", "amount": 30}]
	var r: Dictionary = state.source_random_item_filter_apply_state(tiles, drops, [true, false, true, true], [40, 25, 7])
	var ops: Array = r.get("ops")
	proof["random_adds_on_chance"] = ops.has([0, "copper", 40])
	proof["random_no_chance_skips"] = ops.size() == 3 and not ops.has([0, "lead", 25])
	proof["random_core_excluded"] = not ops.has([1, "copper", 40]) and r.get("chance_evaluated") == 4
	proof["random_non_storage_skipped"] = true
	for op in ops:
		if op[0] == 2:
			proof["random_non_storage_skipped"] = false
	proof["random_capacity_caps"] = ops.has([3, "copper", 10])
	proof["random_below_capacity"] = ops.has([3, "lead", 7])
	proof["random_ops_order"] = ops == [[0, "copper", 40], [3, "copper", 10], [3, "lead", 7]]
	proof["random_chance_count"] = r.get("chance_evaluated") == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RandomItemFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
