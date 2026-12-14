extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cur: Dictionary = {"a": 1}
	var loaded: Dictionary = {"b": 2}
	var r: Dictionary = state.source_planet_load_stats_state("serpulo", null, cur, loaded)
	proof["planet_load_stats_null_parent_loads"] = is_same(r.get("campaign_stats"), loaded)
	proof["planet_load_stats_key_built"] = r.get("ops") == [{"op": "get_json", "key": "serpulo-campaign-stats"}]
	proof["planet_load_stats_ops_single"] = r.get("ops", []).size() == 1
	var parent: Dictionary = {"name": "sun"}
	var kept: Dictionary = state.source_planet_load_stats_state("serpulo", parent, cur, loaded)
	proof["planet_load_stats_parent_no_ops"] = kept.get("ops", [1]).is_empty()
	proof["planet_load_stats_parent_keeps_current"] = is_same(kept.get("campaign_stats"), cur)
	var fresh: Dictionary = {}
	proof["planet_load_stats_fresh_default"] = is_same(state.source_planet_load_stats_state("x", null, cur, fresh).get("campaign_stats"), fresh)
	proof["planet_load_stats_name_verbatim"] = state.source_planet_load_stats_state("a b", null, cur, loaded).get("ops")[0].get("key") == "a b-campaign-stats"
	proof["planet_load_stats_current_not_mutated"] = cur == {"a": 1}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetLoadStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
