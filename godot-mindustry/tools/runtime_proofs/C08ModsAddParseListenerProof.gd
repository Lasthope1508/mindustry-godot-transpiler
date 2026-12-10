extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.addParseListener(ParseListener) (N2684): core/src/mindustry/mod/Mods.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Array = ["hook_a"]
	var result: Dictionary = state.source_mods_add_parse_listener_state(base, "hook_b")
	proof["add_parse_listener_appended"] = result.get("listeners", []) == ["hook_a", "hook_b"]
	proof["add_parse_listener_order_kept"] = result.get("listeners", [])[0] == "hook_a"
	proof["add_parse_listener_input_unmutated"] = base.size() == 1
	proof["add_parse_listener_duplicate_kept"] = state.source_mods_add_parse_listener_state(base, "hook_a").get("listeners", []).size() == 2
	var with_null: Dictionary = state.source_mods_add_parse_listener_state(base, null)
	proof["add_parse_listener_null_appended"] = with_null.get("listeners", []).size() == 2 and with_null.get("listeners", [])[1] == null
	proof["add_parse_listener_empty_list"] = state.source_mods_add_parse_listener_state([], "hook_c").get("listeners", []) == ["hook_c"]
	proof["add_parse_listener_size_grows"] = result.get("listeners", []).size() == 2
	proof["add_parse_listener_one_key_envelope"] = result.size() == 1 and result.has("listeners")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsAddParseListenerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
