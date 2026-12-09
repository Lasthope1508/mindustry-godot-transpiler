extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getInfoOptional(String) (N2616):
	# Administration.java:442-444:
	# public PlayerInfo getInfoOptional(String id){
	# return playerInfo.get(id);
	# Frame (C8-26 SLOT-A6): PlayerInfo is represented by its id String; ObjectMap.get absent returns null. Unlike getInfo, this creates nothing.
	var present: Dictionary = state.source_administration_get_info_optional_state(true, "uuid-1")
	proof["info_optional_present_returns_id"] = present.get("info", "") == "uuid-1"
	var absent: Dictionary = state.source_administration_get_info_optional_state(false, "uuid-1")
	proof["info_optional_absent_returns_null"] = absent.get("info", "x") == null
	proof["info_optional_returns_one_key_envelope"] = present.size() == 1 and present.has("info")
	proof["info_optional_result_has_info_key"] = present.has("info")
	var again: Dictionary = state.source_administration_get_info_optional_state(true, "uuid-1")
	proof["info_optional_deterministic"] = again == present
	var third: Dictionary = state.source_administration_get_info_optional_state(true, "uuid-1")
	proof["info_optional_stateless_across_calls"] = third == present
	proof["info_optional_output_is_string_when_present"] = typeof(present.get("info")) == TYPE_STRING
	proof["info_optional_envelope_keys_exact"] = present.keys() == ["info"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetInfoOptionalProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
