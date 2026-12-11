extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.applyRules(Rules) (N2701, core/src/mindustry/type/Planet.java)
	var r: Dictionary = state.source_planet_apply_rules_state("rules-token", "setter-token")
	proof["planet_apply_rules_custom_game_false"] = r.get("custom_game") == false
	proof["planet_apply_rules_rules_passthrough"] = r.get("rules") == "rules-token"
	proof["planet_apply_rules_rule_setter_passthrough"] = r.get("rule_setter") == "setter-token"
	proof["planet_apply_rules_result_keys"] = r.size() == 3 and r.has("custom_game")
	proof["planet_apply_rules_null_rules"] = state.source_planet_apply_rules_state(null, "s").get("rules") == null
	proof["planet_apply_rules_null_setter"] = state.source_planet_apply_rules_state("r", null).get("rule_setter") == null
	proof["planet_apply_rules_bool_type"] = typeof(r.get("custom_game")) == TYPE_BOOL
	proof["planet_apply_rules_deterministic"] = state.source_planet_apply_rules_state("rules-token", "setter-token").get("custom_game") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetApplyRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
