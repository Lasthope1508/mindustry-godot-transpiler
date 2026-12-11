extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.preset(int, SectorPreset) (N2701, core/src/mindustry/type/Planet.java)
	var sectors: Array = [{"preset": null}, {"preset": null}, {"preset": "frozenForest"}]
	var r: Dictionary = state.source_planet_preset_state(sectors, 1, "groundZero")
	proof["planet_preset_assigned"] = r.get("sectors")[1].get("preset") == "groundZero"
	proof["planet_preset_other_untouched"] = r.get("sectors")[0].get("preset") == null and r.get("sectors")[2].get("preset") == "frozenForest"
	proof["planet_preset_index_echo"] = r.get("index") == 1
	proof["planet_preset_preset_echo"] = r.get("preset") == "groundZero"
	proof["planet_preset_input_not_mutated"] = sectors[1].get("preset") == null
	proof["planet_preset_null_clears"] = state.source_planet_preset_state([{"preset": "x"}], 0, null).get("sectors")[0].get("preset") == null
	proof["planet_preset_result_keys"] = r.size() == 3 and r.has("sectors")
	proof["planet_preset_deterministic"] = state.source_planet_preset_state([{"preset": null}], 0, "p").get("sectors")[0].get("preset") == "p"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetPresetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
