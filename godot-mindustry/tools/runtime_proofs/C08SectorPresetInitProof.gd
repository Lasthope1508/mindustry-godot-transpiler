extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorPreset.init() (N2688, core/src/mindustry/type/SectorPreset.java)
	var shields: Array = ["a", "b"]
	var r: Dictionary = state.source_sector_preset_init_state(shields, "serpulo-15")
	proof["sector_preset_init_assigns_each"] = r.get("shield_targets") == [["a", "serpulo-15"], ["b", "serpulo-15"]]
	proof["sector_preset_init_empty_list"] = state.source_sector_preset_init_state([], "s").get("shield_targets") == []
	proof["sector_preset_init_order_kept"] = state.source_sector_preset_init_state(["b", "a"], "s").get("shield_targets") == [["b", "s"], ["a", "s"]]
	proof["sector_preset_init_duplicates_kept"] = state.source_sector_preset_init_state(["a", "a"], "s").get("shield_targets") == [["a", "s"], ["a", "s"]]
	proof["sector_preset_init_null_sector"] = state.source_sector_preset_init_state(["a"], null).get("shield_targets") == [["a", null]]
	proof["sector_preset_init_input_not_mutated"] = shields == ["a", "b"]
	proof["sector_preset_init_result_keys"] = r.size() == 1 and r.has("shield_targets")
	proof["sector_preset_init_deterministic"] = state.source_sector_preset_init_state(["a"], "s").get("shield_targets") == [["a", "s"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
