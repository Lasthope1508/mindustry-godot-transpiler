extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_read_pos_entity_state(42, "entity_a")
	proof["returns_entity"] = r.get("result") == "entity_a"
	proof["returns_null_when_missing"] = state.source_type_io_read_pos_entity_state(42, null).get("result") == null
	var neg: Dictionary = state.source_type_io_read_pos_entity_state(-1, null)
	proof["minus_one_looked_up"] = neg.get("ops") == [["read_i", -1], ["sync_get_by_id", -1]] and neg.get("result") == null
	proof["ops_read_then_lookup"] = r.get("ops") == [["read_i", 42], ["sync_get_by_id", 42]]
	proof["id_value_in_ops"] = state.source_type_io_read_pos_entity_state(123456, "e").get("ops")[0] == ["read_i", 123456]
	proof["token_unchanged"] = state.source_type_io_read_pos_entity_state(1, "pos_token").get("result") == "pos_token"
	proof["zero_id_looked_up"] = state.source_type_io_read_pos_entity_state(0, "e0").get("ops")[1] == ["sync_get_by_id", 0]
	proof["int32_id_preserved"] = state.source_type_io_read_pos_entity_state(-2147483648, "e").get("ops")[0] == ["read_i", -2147483648]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadPosEntityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
