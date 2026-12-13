extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s1: Dictionary = {"quiet": false, "connecting": true}
	var r1: Dictionary = state.source_net_client_kick_reason_state(s1, "banned")
	proof["ops_order"] = r1.get("ops")[0][0] == "disconnect_quietly" and r1.get("ops")[1][0] == "logic_reset" and r1.get("ops")[2][0] == "show_text" and r1.get("ops")[3][0] == "loadfrag_hide"
	proof["disconnect_key"] = r1.get("ops")[2][1] == "@disconnect" and r1.get("ops")[2][2] == "banned"
	proof["align_left_eight"] = r1.get("ops")[2][3] == 8
	proof["reason_kept"] = r1.get("reason") == "banned"
	var r2: Dictionary = state.source_net_client_kick_reason_state({"quiet": false, "connecting": true}, null)
	proof["null_reason_kept"] = r2.get("ops")[2][2] == null and r2.get("reason") == null
	proof["state_mutated"] = is_same(r1.get("state"), s1) and s1.get("quiet") == true and s1.get("connecting") == false
	proof["hide_last"] = r1.get("ops")[3][0] == "loadfrag_hide"
	proof["four_ops_only"] = r1.get("ops").size() == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientKickReasonProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
