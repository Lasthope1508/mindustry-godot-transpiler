extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.saveRules() (N2736, core/src/mindustry/type/Planet.java)
	var rules: Dictionary = {"difficulty": "normal"}
	var r: Dictionary = state.source_planet_save_rules_state("serpulo", rules)
	proof["planet_save_rules_key"] = r.get("settings_ops")[0].get("key") == "serpulo-campaign-rules"
	proof["planet_save_rules_op"] = r.get("settings_ops")[0].get("op") == "put_json"
	proof["planet_save_rules_identity"] = is_same(r.get("settings_ops")[0].get("value"), rules)
	proof["planet_save_rules_empty_name"] = state.source_planet_save_rules_state("", rules).get("settings_ops")[0].get("key") == "-campaign-rules"
	proof["planet_save_rules_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["planet_save_rules_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-campaign-rules")
	proof["planet_save_rules_empty_rules"] = state.source_planet_save_rules_state("erekir", {}).get("settings_ops")[0].get("value") == {}
	proof["planet_save_rules_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetSaveRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
