extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.playerDisconnect(int) (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"removed_ids": [7]}
	var players: Array = [3, 4, 5]
	var r: Dictionary = state.source_net_client_player_disconnect_state(st, players, 4)
	proof["removed_id_added"] = st.get("removed_ids") == [7, 4]
	proof["player_removed"] = r.get("player_removed") == true and players == [3, 5]
	proof["player_ids_kept_rest"] = r.get("player_ids") == [3, 5]
	var players2: Array = [9]
	var r2: Dictionary = state.source_net_client_player_disconnect_state(null, players2, 9)
	proof["null_state_still_removes_player"] = r2.get("player_removed") == true and players2.is_empty()
	proof["null_state_no_removed"] = r2.get("removed_ids") == [] and r2.get("state") == null
	proof["absent_player_noop"] = state.source_net_client_player_disconnect_state(st, players, 99).get("player_removed") == false and players == [3, 5]
	state.source_net_client_player_disconnect_state(st, players, 4)
	proof["duplicate_disconnect_set"] = st.get("removed_ids") == [7, 4, 99]
	proof["state_identity"] = is_same(r.get("state"), st)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientPlayerDisconnectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
