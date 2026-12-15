extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var e1: Dictionary = {"content_type_ordinal": 1, "id": 10, "value": 3}
	var e2: Dictionary = {"content_type_ordinal": 6, "id": 2, "value": -1}
	var r: Dictionary = state.source_payload_seq_write_state([e1, e2])
	proof["payload_seq_write_negated_size"] = r.get("ops")[0] == ["s", -2]
	proof["payload_seq_write_entry_order"] = r.get("ops").slice(1) == [["b", 1], ["s", 10], ["i", 3], ["b", 6], ["s", 2], ["i", -1]]
	var r0: Dictionary = state.source_payload_seq_write_state([])
	proof["payload_seq_write_empty"] = r0.get("ops") == [["s", 0]] and r0.get("size") == 0
	var rb: Dictionary = state.source_payload_seq_write_state([{"content_type_ordinal": 200, "id": 1, "value": 1}])
	proof["payload_seq_write_byte_wrap"] = rb.get("ops")[1] == ["b", -56]
	var rs: Dictionary = state.source_payload_seq_write_state([{"content_type_ordinal": 1, "id": 40000, "value": 1}])
	proof["payload_seq_write_short_wrap"] = rs.get("ops")[2] == ["s", -25536]
	var ri: Dictionary = state.source_payload_seq_write_state([{"content_type_ordinal": 1, "id": 1, "value": 2147483648}])
	proof["payload_seq_write_int_wrap"] = ri.get("ops")[3] == ["i", -2147483648]
	proof["payload_seq_write_size_field"] = r.get("size") == 2
	proof["payload_seq_write_input_unchanged"] = e1 == {"content_type_ordinal": 1, "id": 10, "value": 3} and e2 == {"content_type_ordinal": 6, "id": 2, "value": -1}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
