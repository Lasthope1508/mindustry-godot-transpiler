extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.addActionFilter(ActionFilter) (N2684): core/src/mindustry/net/Administration.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Array = ["actionfilter_a"]
	var result: Dictionary = state.source_administration_add_action_filter_state(base, "actionfilter_b")
	proof["add_action_filter_appended"] = result.get("action_filters", []) == ["actionfilter_a", "actionfilter_b"]
	proof["add_action_filter_order_kept"] = result.get("action_filters", [])[0] == "actionfilter_a"
	proof["add_action_filter_input_unmutated"] = base.size() == 1
	proof["add_action_filter_duplicate_kept"] = state.source_administration_add_action_filter_state(base, "actionfilter_a").get("action_filters", []).size() == 2
	var with_null: Dictionary = state.source_administration_add_action_filter_state(base, null)
	proof["add_action_filter_null_appended"] = with_null.get("action_filters", []).size() == 2 and with_null.get("action_filters", [])[1] == null
	proof["add_action_filter_empty_list"] = state.source_administration_add_action_filter_state([], "actionfilter_c").get("action_filters", []) == ["actionfilter_c"]
	proof["add_action_filter_size_grows"] = result.get("action_filters", []).size() == 2
	proof["add_action_filter_one_key_envelope"] = result.size() == 1 and result.has("action_filters")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAddActionFilterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
