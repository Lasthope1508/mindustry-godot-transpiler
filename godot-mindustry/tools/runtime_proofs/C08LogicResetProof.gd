extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_logic_reset_state("playing")
	var ops: Array = r.get("ops")
	proof["ops_order"] = ops == [["groups_clear"], ["time_clear"], ["fire_reset_event"], ["tiles", 0, 0], ["data_unload"], ["state_change", "playing", "menu"], ["settings_manual_save"]]
	proof["prev_captured"] = r.get("prev_state") == "playing"
	proof["new_state_menu"] = r.get("new_state") == "menu"
	proof["tiles_zero"] = r.get("tiles_width") == 0 and r.get("tiles_height") == 0
	proof["data_unload_before_state_change"] = ops.find(["data_unload"]) < ops.find(["state_change", "playing", "menu"])
	proof["manual_save_last"] = r.get("manual_save") == true and ops[ops.size() - 1] == ["settings_manual_save"]
	proof["reset_event_before_tiles"] = ops.find(["fire_reset_event"]) < ops.find(["tiles", 0, 0])
	var m: Dictionary = state.source_logic_reset_state("menu")
	proof["prev_menu_passthrough"] = m.get("prev_state") == "menu" and m.get("ops")[5] == ["state_change", "menu", "menu"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
