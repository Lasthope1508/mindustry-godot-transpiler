extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s: Dictionary = state.source_map_objectives_texture_holder_write_state({"kind": "string", "text": "white"})
	proof["thw_string_branch"] = s.get("calls") == [["json_write_value", "string", "white"]] and s.get("value") == "white"
	var c: Dictionary = state.source_map_objectives_texture_holder_write_state({"kind": "content", "name": "copper"})
	proof["thw_content_branch"] = c.get("calls") == [["json_write_value", "content", "copper"]] and c.get("value") == "copper"
	var b: Dictionary = state.source_map_objectives_texture_holder_write_state({"kind": "building", "pos": 12345})
	proof["thw_building_branch"] = b.get("calls") == [["json_write_value", "building", 12345]] and b.get("value") == 12345
	var o: Dictionary = state.source_map_objectives_texture_holder_write_state({"kind": "other"})
	proof["thw_other_no_write"] = o.get("calls") == [] and o.get("written") == false and o.get("key") == "" and o.get("value") == null
	var n: Dictionary = state.source_map_objectives_texture_holder_write_state({"kind": "null"})
	proof["thw_null_kind_no_write"] = n.get("calls") == [] and n.get("written") == false
	proof["thw_key_names"] = s.get("key") == "string" and c.get("key") == "content" and b.get("key") == "building"
	proof["thw_written_flags"] = s.get("written") and c.get("written") and b.get("written") and not o.get("written")
	var input: Dictionary = {"kind": "string", "text": "error"}
	state.source_map_objectives_texture_holder_write_state(input)
	proof["thw_input_not_mutated"] = input == {"kind": "string", "text": "error"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesTextureHolderWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
