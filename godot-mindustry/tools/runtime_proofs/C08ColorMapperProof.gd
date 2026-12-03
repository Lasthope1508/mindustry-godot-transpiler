extends Node

const mapper := preload("res://src/game/SourceColorMapperState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var air := RefCounted.new()
	var first := RefCounted.new()
	var second := RefCounted.new()
	var black_block := RefCounted.new()
	var lookup: Dictionary = {12: first, 17: null, 0: null, -2147483648: second}
	proof["get_present_block_identity"] = is_same(mapper.source_color_mapper_get_state(lookup, 12, air)["block"], first)
	proof["get_absent_uses_air_identity"] = is_same(mapper.source_color_mapper_get_state(lookup, 99, air)["block"], air)
	proof["get_present_null_preserved"] = mapper.source_color_mapper_get_state(lookup, 17, air)["block"] == null
	proof["get_zero_key_present_null_preserved"] = mapper.source_color_mapper_get_state(lookup, 0, air)["block"] == null
	proof["get_signed_color_key"] = is_same(mapper.source_color_mapper_get_state(lookup, -2147483648, air)["block"], second)
	proof["get_does_not_mutate_map"] = lookup.size() == 4 and lookup.has(0) and lookup[0] == null and lookup.has(17) and lookup[17] == null and is_same(lookup[12], first) and is_same(lookup[-2147483648], second) and not lookup.has(99)
	var rows: Array = [
		{"block": first, "rgba": 42},
		{"block": first, "rgba": 0},
		{"block": second, "rgba": -1},
		{"block": black_block, "rgba": 255},
		{"block": second, "rgba": 42},
	]
	var color2block: Dictionary = {91: first, -2147483648: first}
	var loaded: Dictionary = mapper.source_color_mapper_load_state(color2block, rows, air)["color2block"]
	proof["load_clears_previous_entries"] = not loaded.has(91) and not loaded.has(-2147483648)
	proof["load_retains_map_identity"] = is_same(loaded, color2block)
	proof["load_retains_block_identity"] = is_same(loaded[0], first) and is_same(loaded[-1], second)
	proof["load_duplicate_last_block_wins"] = is_same(loaded[42], second) and loaded.size() == 4
	proof["load_forces_opaque_black_air_after_rows"] = is_same(loaded[255], air) and not is_same(loaded[255], black_block)
	proof["load_zero_and_signed_color_keys"] = loaded.has(0) and loaded.has(-1) and is_same(loaded[0], first) and is_same(loaded[-1], second)
	proof["load_does_not_mutate_input_rows"] = rows.size() == 5 and rows[0]["rgba"] == 42 and is_same(rows[0]["block"], first) and rows[3]["rgba"] == 255 and is_same(rows[3]["block"], black_block) and rows[4]["rgba"] == 42 and is_same(rows[4]["block"], second)
	proof["loaded_missing_lookup_uses_air"] = is_same(mapper.source_color_mapper_get_state(loaded, 91, air)["block"], air)
	var reloaded: Dictionary = mapper.source_color_mapper_load_state(color2block, [{"block": first, "rgba": -2147483648}], air)["color2block"]
	proof["load_replaces_contents_on_reload"] = is_same(reloaded, color2block) and reloaded.size() == 2 and is_same(reloaded[-2147483648], first) and is_same(reloaded[255], air) and not reloaded.has(42) and not reloaded.has(0) and not reloaded.has(-1)
	var empty: Dictionary = mapper.source_color_mapper_load_state(color2block, [], air)["color2block"]
	proof["load_empty_blocks_only_black_air"] = is_same(empty, color2block) and empty.size() == 1 and is_same(empty[255], air)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ColorMapperProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
