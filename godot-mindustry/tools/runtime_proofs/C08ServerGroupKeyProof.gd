extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ServerGroup.key() (N2630):
# ServerGroup.key() (core/src/mindustry/net/ServerGroup.java):
#     String key(){
#         return "server-" + (name.isEmpty() ? addresses.length == 0 ? "" : addresses[0] : name);
# Package-private; the nested ternary is applied lazily, layer by layer.

	proof["server_group_key_with_name"] = net_state.source_server_group_key_state("My Server", "127.0.0.1", 1).get("key") == "server-My Server"
	proof["server_group_key_empty_name_with_address"] = net_state.source_server_group_key_state("", "127.0.0.1", 1).get("key") == "server-127.0.0.1"
	proof["server_group_key_empty_name_no_address"] = net_state.source_server_group_key_state("", "", 0).get("key") == "server-"
	proof["server_group_key_name_wins_over_address"] = net_state.source_server_group_key_state("Named", "10.0.0.1", 2).get("key") == "server-Named"
	proof["server_group_key_empty_name_uses_first_address"] = net_state.source_server_group_key_state("", "10.0.0.1", 2).get("key") == "server-10.0.0.1"
	var result: Dictionary = net_state.source_server_group_key_state("X", "", 0)
	proof["server_group_key_returns_string"] = typeof(result.get("key")) == TYPE_STRING
	proof["server_group_key_result_has_key"] = result.has("key")
	proof["server_group_key_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ServerGroupKeyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
