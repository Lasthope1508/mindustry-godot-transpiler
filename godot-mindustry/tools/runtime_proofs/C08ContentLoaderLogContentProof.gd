extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_content_loader_log_content_state([[ {"id": 0, "name": "copper"}, {"id": 1, "name": "lead"} ], [ {"id": 0, "name": "sand"} ]], ["item", "block"])
	proof["ordered_lines"] = ok.get("lines") == ["--- CONTENT INFO ---", "[item]: loaded 2", "[block]: loaded 1", "Total content loaded: 3", "-------------------"] and ok.get("throws") == false
	proof["total_count"] = ok.get("total") == 3 and ok.get("error") == null
	var bad: Dictionary = state.source_content_loader_log_content_state([[ {"id": 1, "name": "copper"} ]], ["item"])
	proof["out_of_order_throws"] = bad.get("throws") == true and bad.get("error") == "Out-of-order IDs for content 'copper' (expected 0 but got 1)"
	var empty: Dictionary = state.source_content_loader_log_content_state([[], []], ["item", "block"])
	proof["empty_map"] = empty.get("total") == 0 and empty.get("lines") == ["--- CONTENT INFO ---", "[item]: loaded 0", "[block]: loaded 0", "Total content loaded: 0", "-------------------"]
	var second: Dictionary = state.source_content_loader_log_content_state([[ {"id": 0, "name": "copper"} ], [ {"id": 0, "name": "sand"}, {"id": 5, "name": "stone"} ]], ["item", "block"])
	proof["second_type_mismatch"] = second.get("throws") == true and second.get("error") == "Out-of-order IDs for content 'stone' (expected 1 but got 5)"
	proof["type_name_lines"] = ok.get("lines")[1] == "[item]: loaded 2"
	proof["no_lines_on_throw"] = bad.get("lines") == [] and bad.get("total") == 0
	var extra: Dictionary = state.source_content_loader_log_content_state([[], [], []], ["item", "block"])
	proof["extra_type_throws"] = extra.get("throws") == true and extra.get("lines") == ["--- CONTENT INFO ---", "[item]: loaded 0", "[block]: loaded 0"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderLogContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
