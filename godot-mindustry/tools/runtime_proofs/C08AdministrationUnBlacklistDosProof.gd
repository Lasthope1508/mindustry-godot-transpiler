extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.unBlacklistDos(String) (N2684): core/src/mindustry/net/Administration.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Array = ["10.0.0.1", "10.0.0.2"]
	var result: Dictionary = state.source_administration_un_blacklist_dos_state(base, "10.0.0.1")
	proof["un_blacklist_dos_address_removed"] = result.get("dos_blacklist", []) == ["10.0.0.2"]
	proof["un_blacklist_dos_absent_noop"] = state.source_administration_un_blacklist_dos_state(base, "10.0.0.9").get("dos_blacklist", []).size() == 2
	proof["un_blacklist_dos_others_kept"] = result.get("dos_blacklist", []).has("10.0.0.2")
	proof["un_blacklist_dos_input_unmutated"] = base.size() == 2
	proof["un_blacklist_dos_empty_set"] = state.source_administration_un_blacklist_dos_state([], "10.0.0.1").get("dos_blacklist", []).is_empty()
	proof["un_blacklist_dos_case_sensitive"] = state.source_administration_un_blacklist_dos_state(["HostA"], "hosta").get("dos_blacklist", []).size() == 1
	proof["un_blacklist_dos_size_shrinks"] = result.get("dos_blacklist", []).size() == 1
	proof["un_blacklist_dos_one_key_envelope"] = result.size() == 1 and result.has("dos_blacklist")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUnBlacklistDosProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
