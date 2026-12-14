extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cur: Dictionary = {"a": 1}
	var loaded: Dictionary = {"b": 2}
	var r: Dictionary = state.source_planet_load_rules_state("serpulo", cur, loaded)
	proof["planet_load_rules_key_built"] = r.get("ops") == [{"op": "get_json", "key": "serpulo-campaign-rules"}]
	proof["planet_load_rules_loaded_identity"] = is_same(r.get("campaign_rules"), loaded)
	proof["planet_load_rules_ops_single"] = r.get("ops", []).size() == 1
	var dflt: Dictionary = state.source_planet_load_rules_state("erekir", cur, cur)
	proof["planet_load_rules_supplier_default"] = is_same(dflt.get("campaign_rules"), cur)
	proof["planet_load_rules_name_verbatim"] = state.source_planet_load_rules_state("a b", cur, loaded).get("ops")[0].get("key") == "a b-campaign-rules"
	var empty: Dictionary = {}
	proof["planet_load_rules_empty_loaded"] = is_same(state.source_planet_load_rules_state("x", cur, empty).get("campaign_rules"), empty)
	proof["planet_load_rules_current_not_mutated"] = cur == {"a": 1}
	proof["planet_load_rules_result_keys"] = r.has("campaign_rules") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetLoadRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
