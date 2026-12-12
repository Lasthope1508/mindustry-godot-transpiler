extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.removeAll(Boolf<UnlockableContent>) (N2724, core/src/mindustry/type/PayloadSeq.java)
	var entries: Array = [{"content": "duo", "amount": 2}, {"content": "scatter", "amount": 3}, {"content": "hail", "amount": 5}]
	var r: Dictionary = state.source_payload_seq_remove_all_state(entries, 10, [true, false, true])
	proof["payload_seq_remove_all_survivors"] = r.get("entries") == [{"content": "scatter", "amount": 3}]
	proof["payload_seq_remove_all_total"] = r.get("total") == 3
	proof["payload_seq_remove_all_removed_order"] = r.get("removed") == ["duo", "hail"]
	proof["payload_seq_remove_all_none"] = state.source_payload_seq_remove_all_state(entries, 10, [false, false, false]).get("total") == 10
	proof["payload_seq_remove_all_every"] = state.source_payload_seq_remove_all_state(entries, 10, [true, true, true]).get("entries", [1]).is_empty()
	proof["payload_seq_remove_all_empty"] = state.source_payload_seq_remove_all_state([], 0, []).get("total") == 0
	proof["payload_seq_remove_all_negative_total"] = state.source_payload_seq_remove_all_state(entries, 1, [true, true, true]).get("total") == -9
	proof["payload_seq_remove_all_input_untouched"] = entries.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqRemoveAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
