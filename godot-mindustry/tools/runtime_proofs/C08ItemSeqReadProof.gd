extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var names: Array = ["copper", "lead", "coal", "sand"]
	var r: Dictionary = state.source_item_seq_read_state(names, {"copper": 3, "coal": -2, "unknown_item": 99})
	var empty: Dictionary = state.source_item_seq_read_state(names, {})
	proof["isr_values_in_order"] = r.get("values") == [3, 0, -2, 0]
	proof["isr_missing_reads_zero"] = r.get("values")[1] == 0 and r.get("values")[3] == 0
	proof["isr_total_sum"] = r.get("total") == 1
	proof["isr_negative_lowers_total"] = r.get("total") == 3 + -2
	proof["isr_unknown_key_ignored"] = r.get("values").size() == 4 and r.get("total") == 1
	proof["isr_empty_json_all_zero"] = empty.get("values") == [0, 0, 0, 0] and empty.get("total") == 0
	proof["isr_no_error_key"] = not r.has("error")
	proof["isr_result_is_dictionary"] = r is Dictionary
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
