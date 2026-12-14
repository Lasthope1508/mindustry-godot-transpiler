extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var err := {"token": "e"}
	var ok: Dictionary = state.source_net_server_open_server_state(6567, "", err)
	proof["host_first"] = ok.get("ops")[0] == ["host", 6567]
	proof["success_info"] = ok.get("opened") == true and ok.get("ops")[1] == ["info", "Opened a server on port @.", 6567]
	proof["success_no_state"] = ok.get("state_set") == null and ok.get("ops").size() == 2
	var bind: Dictionary = state.source_net_server_open_server_state(6567, "bind", err)
	proof["bind_message"] = bind.get("opened") == false and bind.get("ops")[1] == ["err", "Unable to host: Port 6567 already in use! Make sure no other servers are running on the same port in your network."]
	proof["bind_sets_menu"] = bind.get("ops")[2] == ["set_state", "menu"] and bind.get("state_set") == "menu"
	var io: Dictionary = state.source_net_server_open_server_state(6567, "io", err)
	proof["io_err_identity"] = io.get("opened") == false and io.get("ops")[1][0] == "err" and is_same(io.get("ops")[1][1], err)
	proof["io_sets_menu"] = io.get("ops")[2] == ["set_state", "menu"] and io.get("state_set") == "menu"
	proof["branch_exclusive"] = bind.get("ops").size() == 3 and io.get("ops").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerOpenServerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
