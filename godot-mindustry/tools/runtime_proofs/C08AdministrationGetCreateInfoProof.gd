extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getCreateInfo(String) (N2698): core/src/mindustry/net/Administration.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var st: Dictionary = {"player_info": {}, "modified": false}
	var r1: Dictionary = state.source_administration_get_create_info_state("uuid-1", st)
	proof["created_new"] = r1.get("created") == true
	proof["info_id"] = r1.get("info", {}).get("id") == "uuid-1"
	proof["modified_on_create"] = r1.get("modified") == true and st.get("modified") == true
	st["modified"] = false
	var r2: Dictionary = state.source_administration_get_create_info_state("uuid-1", st)
	proof["hit_not_created"] = r2.get("created") == false
	r2.get("info")["times_joined"] = 7
	proof["hit_same_entry"] = st.get("player_info", {}).get("uuid-1", {}).get("times_joined") == 7
	proof["hit_no_save"] = r2.get("modified") == false and st.get("modified") == false
	proof["defaults_admin_false"] = r1.get("info", {}).get("admin") == false
	proof["defaults_admin_usid_null"] = r1.get("info", {}).has("admin_usid") and r1.get("info", {}).get("admin_usid") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetCreateInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
