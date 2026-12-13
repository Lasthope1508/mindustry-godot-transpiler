extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s1: Dictionary = {"quiet": false, "connecting": true}
	var r1: Dictionary = state.source_net_client_connect_state(s1, false, "steam:123", 6567)
	proof["steam_prefix_guarded"] = r1.get("guarded") == true and r1.get("ops").is_empty() and s1.get("quiet") == false
	var r2: Dictionary = state.source_net_client_connect_state({"quiet": false, "connecting": true}, false, "steamserver:9", 6567)
	proof["steamserver_prefix_guarded"] = r2.get("guarded") == true and r2.get("ops").is_empty()
	var s3: Dictionary = {"quiet": false, "connecting": true}
	var r3: Dictionary = state.source_net_client_connect_state(s3, true, "steam:123", 6567)
	proof["steam_allows_prefix"] = r3.get("guarded") == false and r3.get("ops").size() == 3
	var s4: Dictionary = {"quiet": false, "connecting": true}
	var r4: Dictionary = state.source_net_client_connect_state(s4, false, "example.org", 1234)
	proof["plain_ip_proceeds"] = r4.get("guarded") == false and r4.get("throws") == false and r4.get("ip") == "example.org" and r4.get("port") == 1234
	proof["ops_order"] = r4.get("ops")[0][0] == "disconnect_quietly" and r4.get("ops")[1][0] == "logic_reset" and r4.get("ops")[2][0] == "join_connect" and r4.get("ops")[2][1] == "example.org" and r4.get("ops")[2][2] == 1234
	var r5: Dictionary = state.source_net_client_connect_state({"quiet": false, "connecting": true}, false, null, 6567)
	proof["null_ip_throws"] = r5.get("throws") == true and r5.get("ops").is_empty()
	var r6: Dictionary = state.source_net_client_connect_state({"quiet": false, "connecting": true}, true, null, 6567)
	proof["null_ip_steam_proceeds"] = r6.get("throws") == false and r6.get("ops").size() == 3 and r6.get("ops")[2][1] == null
	proof["state_mutated"] = is_same(r4.get("state"), s4) and s4.get("quiet") == true and s4.get("connecting") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientConnectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
