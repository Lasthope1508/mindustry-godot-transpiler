extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var block_a: Dictionary = {"name": "a"}
	var block_b: Dictionary = {"name": "b"}
	var ro: Dictionary = state.source_payload_seq_read_state(2, [{"id": 5, "content": block_a, "value": 3}, {"id": 7, "content": block_b, "value": 4}])
	proof["payload_seq_read_old_format"] = ro.get("format") == "old" and ro.get("ops") == [["s", 2], ["s", 5], ["i", 3], ["s", 7], ["i", 4]] and ro.get("entries") == [{"content": block_a, "amount": 3}, {"content": block_b, "amount": 4}] and ro.get("total") == 7 and ro.get("throws") == false
	var rn: Dictionary = state.source_payload_seq_read_state(-1, [{"type_ordinal": 6, "id": 9, "content": block_b, "value": 2}])
	proof["payload_seq_read_new_format"] = rn.get("format") == "new" and rn.get("ops") == [["s", -1], ["ub", 6], ["s", 9], ["i", 2]] and rn.get("total") == 2
	var rz: Dictionary = state.source_payload_seq_read_state(0, [])
	proof["payload_seq_read_zero_old"] = rz.get("format") == "old" and rz.get("entries") == [] and rz.get("total") == 0 and rz.get("ops") == [["s", 0]]
	var rnull: Dictionary = state.source_payload_seq_read_state(2, [{"id": 5, "content": null, "value": 3}, {"id": 7, "content": block_b, "value": 4}])
	proof["payload_seq_read_null_skipped"] = rnull.get("entries") == [{"content": block_b, "amount": 4}] and rnull.get("total") == 4
	var rdup: Dictionary = state.source_payload_seq_read_state(-2, [{"type_ordinal": 1, "id": 5, "content": block_a, "value": 3}, {"type_ordinal": 1, "id": 5, "content": block_a, "value": -1}])
	proof["payload_seq_read_duplicate_merges"] = rdup.get("entries") == [{"content": block_a, "amount": 2}] and rdup.get("total") == 2
	var rwrap: Dictionary = state.source_payload_seq_read_state(1, [{"id": 5, "content": block_a, "value": 2147483647}])
	var rwrap2: Dictionary = state.source_payload_seq_read_state(2, [{"id": 5, "content": block_a, "value": 2147483647}, {"id": 7, "content": block_b, "value": 1}])
	proof["payload_seq_read_total_wrap"] = rwrap.get("total") == 2147483647 and rwrap2.get("total") == -2147483648
	var reof: Dictionary = state.source_payload_seq_read_state(3, [{"id": 5, "content": block_a, "value": 3}])
	proof["payload_seq_read_short_eof"] = reof.get("throws") == true and reof.get("expected") == 3 and reof.get("entries") == [{"content": block_a, "amount": 3}] and reof.get("total") == 3
	var rmin: Dictionary = state.source_payload_seq_read_state(-32768, [])
	proof["payload_seq_read_min_short_count"] = rmin.get("format") == "new" and rmin.get("expected") == 32768 and rmin.get("throws") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
