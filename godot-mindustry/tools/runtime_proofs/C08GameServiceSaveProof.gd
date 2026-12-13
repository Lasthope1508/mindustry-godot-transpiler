extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var units: Array = ["dagger", "mace"]
	var blocks: Array = ["conveyor"]
	var r: Dictionary = state.source_game_service_save_state(units, blocks)
	proof["save_units_first"] = r.get("calls")[0] == ["put_json", "units-built", "String", ["dagger", "mace"]]
	proof["save_blocks_second"] = r.get("calls")[1] == ["put_json", "blocks-built", "String", ["conveyor"]] and r.get("calls").size() == 2
	proof["save_keys_exact"] = r.get("calls")[0][1] == "units-built" and r.get("calls")[1][1] == "blocks-built"
	proof["save_string_class_tag"] = r.get("calls")[0][2] == "String" and r.get("calls")[1][2] == "String"
	proof["save_units_identity"] = is_same(r.get("units_built"), units) and is_same(r.get("calls")[0][3], units)
	proof["save_blocks_identity"] = is_same(r.get("blocks_built"), blocks) and is_same(r.get("calls")[1][3], blocks)
	var empty: Dictionary = state.source_game_service_save_state([], [])
	proof["save_empty_sets"] = empty.get("calls") == [["put_json", "units-built", "String", []], ["put_json", "blocks-built", "String", []]]
	proof["save_input_unmutated"] = units.size() == 2 and blocks.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
