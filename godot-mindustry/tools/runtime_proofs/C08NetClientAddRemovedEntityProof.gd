extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.addRemovedEntity(int) (N2700): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"removed_ids": [3, 5], "connecting": true}
	var r: Dictionary = state.source_net_client_add_removed_entity_state(st, 4)
	proof["id_added"] = r.get("removed_ids") == [3, 5, 4] and st.get("removed_ids") == [3, 5, 4]
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["duplicate_kept_once"] = state.source_net_client_add_removed_entity_state(st, 4).get("removed_ids") == [3, 5, 4]
	proof["order_kept"] = st.get("removed_ids")[0] == 3 and st.get("removed_ids")[1] == 5
	proof["negative_id_added"] = state.source_net_client_add_removed_entity_state(st, -1).get("removed_ids") == [3, 5, 4, -1]
	proof["two_keys"] = r.size() == 2
	proof["removed_is_array"] = typeof(r.get("removed_ids")) == TYPE_ARRAY
	proof["other_field_kept"] = st.get("connecting") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientAddRemovedEntityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
