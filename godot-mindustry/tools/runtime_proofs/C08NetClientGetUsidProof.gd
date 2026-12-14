extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_net_client_get_usid_state("host/1.2.3.4", null, "abc123==")
	proof["net_client_get_usid_ops"] = r.get("ops") == [["settings_get_string", "usid-1.2.3.4"], ["rand_next_bytes", 8], ["base64_encode"], ["settings_put", "usid-1.2.3.4", "abc123=="]]
	proof["net_client_get_usid_slash_strip"] = r.get("key") == "usid-1.2.3.4"
	var rc: Dictionary = state.source_net_client_get_usid_state("1.2.3.4", "cached-id", "new")
	proof["net_client_get_usid_cached"] = rc.get("usid") == "cached-id" and rc.get("stored") == false
	proof["net_client_get_usid_generated_stored"] = r.get("usid") == "abc123==" and r.get("stored") == true
	proof["net_client_get_usid_key"] = rc.get("key") == "usid-1.2.3.4"
	proof["net_client_get_usid_keys"] = r.keys() == ["ops", "key", "usid", "stored"]
	proof["net_client_get_usid_repeatable"] = state.source_net_client_get_usid_state("host/1.2.3.4", null, "abc123==").get("ops") == r.get("ops")
	proof["net_client_get_usid_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientGetUsidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
