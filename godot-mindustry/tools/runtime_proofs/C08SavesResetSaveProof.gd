extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Saves.resetSave() (N2699): core/src/mindustry/game/Saves.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"current": "slot-1", "saving": true}
	var r: Dictionary = state.source_saves_reset_save_state(st)
	proof["current_nulled"] = r.get("current") == null and st.get("current") == null
	proof["state_identity"] = is_same(r.get("state"), st)
	proof["other_field_kept"] = st.get("saving") == true
	proof["already_null_ok"] = state.source_saves_reset_save_state(st).get("current") == null
	proof["two_keys"] = r.size() == 2
	proof["current_is_null"] = typeof(r.get("current")) == TYPE_NIL
	proof["state_size_kept"] = st.size() == 2
	proof["repeat_ok"] = state.source_saves_reset_save_state(st).get("state") == st

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesResetSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
