extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.applyDefaultRules(CampaignRules) (N2746, core/src/mindustry/type/Planet.java)
	var defaults: Dictionary = {"difficulty": "normal"}
	var rules: Dictionary = {"difficulty": "hard"}
	var r: Dictionary = state.source_planet_apply_default_rules_state(defaults, rules)
	proof["planet_apply_default_rules_single_op"] = r.get("ops").size() == 1
	proof["planet_apply_default_rules_op_kind"] = r.get("ops")[0].get("op") == "jsonio_copy"
	proof["planet_apply_default_rules_source_identity"] = is_same(r.get("ops")[0].get("source"), defaults)
	proof["planet_apply_default_rules_target_identity"] = is_same(r.get("ops")[0].get("target"), rules)
	proof["planet_apply_default_rules_op_shape"] = r.get("ops")[0].keys() == ["op", "source", "target"]
	proof["planet_apply_default_rules_empty_defaults"] = state.source_planet_apply_default_rules_state({}, rules).get("ops")[0].get("source") == {}
	proof["planet_apply_default_rules_empty_rules"] = state.source_planet_apply_default_rules_state(defaults, {}).get("ops")[0].get("target") == {}
	proof["planet_apply_default_rules_not_mutated"] = defaults == {"difficulty": "normal"} and rules == {"difficulty": "hard"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetApplyDefaultRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
