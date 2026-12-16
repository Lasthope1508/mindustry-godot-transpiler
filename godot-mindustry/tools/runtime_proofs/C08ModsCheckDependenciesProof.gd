extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"display_name": "Alpha", "missing_dependencies": ["lib", "core"], "missing_soft_dependencies": ["extra"]}
	var b: Dictionary = {"display_name": "Beta", "missing_dependencies": ["lib"], "missing_soft_dependencies": ["core", "extra"]}

	var r_soft: Dictionary = state.source_mods_check_dependencies_state([a, b], true, false, "Name:", "(soft)")
	proof["check_deps_span_soft"] = r_soft.get("span") == 3 and r_soft.get("ops").has(["add_colspan", "@mod.dependencies.error", 3])
	var r_hard: Dictionary = state.source_mods_check_dependencies_state([a, b], false, true, "Name:", "(soft)")
	proof["check_deps_span_hard"] = r_hard.get("span") == 2 and r_hard.get("download_all") == null and r_hard.get("soft_text_evaluated") == 0
	proof["check_deps_name_and_dep_lines"] = r_soft.get("ops").has(["add", "Name: [accent]Alpha"]) and r_soft.get("ops").has(["add", "[lightgray] > []lib"]) and r_soft.get("ops").has(["add", "Name: [accent]Beta"])
	proof["check_deps_soft_lines_suffix"] = r_soft.get("ops").has(["add", "[lightgray] > []extra [lightgray](soft)"]) and r_soft.get("soft_text_evaluated") == 3 and not r_hard.get("ops").has(["add", "[lightgray] > []extra [lightgray](soft)"])
	proof["check_deps_download_unique_order"] = r_soft.get("download") == ["lib", "core"] and r_hard.get("download") == ["lib", "core"]
	proof["check_deps_download_all_soft_union"] = r_soft.get("download_all") == ["lib", "core", "extra"]
	var r_port: Dictionary = state.source_mods_check_dependencies_state([a], true, true, "Name:", "(soft)")
	proof["check_deps_portrait_row_soft_only"] = r_port.get("portrait_checked") == true and r_port.get("ops").has(["portrait_row"]) and r_hard.get("portrait_checked") == false and not r_soft.get("ops").has(["portrait_row"])
	proof["check_deps_button_labels"] = r_soft.get("ops").has(["button", "@mod.dependencies.downloadreq", 160, 50]) and r_soft.get("ops").has(["button", "@mod.dependencies.downloadall", 160, 50]) and r_hard.get("ops").has(["button", "@mod.dependencies.download", 160, 50]) and r_hard.get("ops").has(["button", "@cancel", 160, 50]) and not r_hard.get("ops").has(["button", "@mod.dependencies.downloadall", 160, 50])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsCheckDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
