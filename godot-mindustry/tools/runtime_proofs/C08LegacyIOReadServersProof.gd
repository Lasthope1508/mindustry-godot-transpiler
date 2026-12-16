extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_legacy_io_read_servers_state(2, [["alpha.example", 6567], ["beta.example", 6568]], "", "")
	proof["servers_read_in_order"] = r.get("result") == [["alpha.example", 6567], ["beta.example", 6568]] and r.get("printed") == false
	proof["type_name_utf_discarded"] = r.get("ops")[2] == ["read_utf_type"]
	var zero: Dictionary = state.source_legacy_io_read_servers_state(0, [], "", "")
	proof["zero_length_skips_utf"] = zero.get("result") == [] and zero.get("ops") == [["get_bytes", "server-list"], ["read_int", 0]]
	var neg: Dictionary = state.source_legacy_io_read_servers_state(-3, [], "", "")
	proof["negative_length_skips_utf"] = neg.get("result") == [] and neg.get("ops").size() == 2
	var partial: Dictionary = state.source_legacy_io_read_servers_state(2, [["alpha.example", 6567], ["beta.example", 6568]], "read_utf_ip_1", "EOFException")
	proof["throw_keeps_partial_servers"] = partial.get("result") == [["alpha.example", 6567]]
	proof["throw_prints_stack_trace"] = partial.get("printed") == true and partial.get("ops")[-1] == ["print_stack_trace", "EOFException"]
	var gb: Dictionary = state.source_legacy_io_read_servers_state(2, [["a", 1]], "get_bytes", "NullPointerException")
	proof["get_bytes_throw_returns_empty"] = gb.get("result") == [] and gb.get("printed") == true
	proof["ops_order"] = r.get("ops") == [["get_bytes", "server-list"], ["read_int", 2], ["read_utf_type"], ["read_utf_ip", "alpha.example"], ["read_int_port", 6567], ["add_server", "alpha.example", 6567], ["read_utf_ip", "beta.example"], ["read_int_port", 6568], ["add_server", "beta.example", 6568]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LegacyIOReadServersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
