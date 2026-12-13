extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var empty: Dictionary = state.source_content_parser_check_init_state(true)
	proof["empty_initializes"] = empty.get("initialized") == true
	proof["empty_ops"] = empty.get("ops") == [["init"]]
	var full: Dictionary = state.source_content_parser_check_init_state(false)
	proof["nonempty_no_init"] = full.get("initialized") == false
	proof["nonempty_ops_empty"] = full.get("ops") == []
	proof["empty_true_bool"] = typeof(empty.get("initialized")) == TYPE_BOOL
	proof["nonempty_false_bool"] = typeof(full.get("initialized")) == TYPE_BOOL
	proof["ops_shape"] = empty.get("ops")[0] == ["init"]
	proof["repeatable"] = state.source_content_parser_check_init_state(true).get("ops") == [["init"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserCheckInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
