extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isAdmin(String, String) (N2616):
	# Administration.java:393-396:
	# public boolean isAdmin(String id, String usid){
	# PlayerInfo info = getCreateInfo(id);
	# return info.admin && usid.equals(info.adminUsid);
	# Frame (C8-26 SLOT-A6): VALUE-FRAME -- the two fields of getCreateInfo(id) are precomputed (info.admin as admin, usid.equals(info.adminUsid) as usid_matches); the getCreateInfo allocation is not modeled.
	var admin: Dictionary = state.source_administration_is_admin_state(true, true)
	proof["admin_when_admin_and_usid_matches"] = admin.get("is_admin", false) == true
	var not_admin: Dictionary = state.source_administration_is_admin_state(false, true)
	proof["admin_false_when_not_admin"] = not_admin.get("is_admin", true) == false
	var mismatch: Dictionary = state.source_administration_is_admin_state(true, false)
	proof["admin_false_when_usid_mismatch"] = mismatch.get("is_admin", true) == false
	proof["admin_returns_one_key_envelope"] = admin.size() == 1 and admin.has("is_admin")
	proof["admin_result_has_is_admin_key"] = admin.has("is_admin")
	var again: Dictionary = state.source_administration_is_admin_state(true, true)
	proof["admin_deterministic"] = again == admin
	var third: Dictionary = state.source_administration_is_admin_state(true, true)
	proof["admin_stateless_across_calls"] = third == admin
	proof["admin_output_is_bool"] = typeof(admin.get("is_admin")) == TYPE_BOOL
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsAdminProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
