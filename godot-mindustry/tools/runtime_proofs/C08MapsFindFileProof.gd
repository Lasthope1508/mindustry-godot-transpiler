extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var dir: String = "maps/custom"
	proof["plain_name"] = state.source_maps_find_file_state("desert", dir, []).get("file") == "maps/custom/desert.msav"
	proof["index_suffix"] = state.source_maps_find_file_state("desert", dir, ["maps/custom/desert.msav"]).get("file") == "maps/custom/desert_1.msav"
	proof["blank_fallback"] = state.source_maps_find_file_state("", dir, []).get("file") == "maps/custom/blank.msav"
	proof["dot_name"] = state.source_maps_find_file_state(".", dir, []).get("name") == "_"
	proof["dotdot_name"] = state.source_maps_find_file_state("..", dir, []).get("name") == "__"
	proof["reserved_name"] = state.source_maps_find_file_state("con", dir, []).get("name") == "_con"
	proof["unsafe_chars"] = state.source_maps_find_file_state("a/b:c*d", dir, []).get("name") == "a_b_c_d"
	var r: Dictionary = state.source_maps_find_file_state("desert", dir, ["maps/custom/desert.msav", "maps/custom/desert_1.msav"])
	proof["double_suffix"] = r.get("file") == "maps/custom/desert_2.msav" and r.get("index") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsFindFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
