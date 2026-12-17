extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var off := state.source_game_service_check_update_state({"campaign": false, "max_unit_active_count": 50, "poly_count": 20})
	proof["non_campaign_noop"] = off.get("completed").is_empty() and off.get("ops").is_empty()
	var base := {"campaign": true, "max_unit_active_count": 50, "poly_count": 9, "cores": [], "power_graphs": []}
	var result := state.source_game_service_check_update_state(base)
	proof["max_unit_and_poly"] = result.get("ops").has(["max_unit_active_max", 50]) and not result.get("completed").has("active10Polys")
	var poly_ctx := base.duplicate(true)
	poly_ctx["poly_count"] = 10
	proof["poly_threshold_10"] = state.source_game_service_check_update_state(poly_ctx).get("completed").has("active10Polys")
	var core_ctx := base.duplicate(true)
	core_ctx["cores"] = [{"items": {"copper": 100}, "item_capacity": 100, "planet_items": ["copper"]}, {"items": {"copper": 0}, "item_capacity": 100, "planet_items": ["copper"]}]
	var core_result := state.source_game_service_check_update_state(core_ctx)
	proof["fill_core_break"] = core_result.get("completed").has("fillCoreAllCampaign") and core_result.get("cores_checked") == 1
	var empty_ctx := base.duplicate(true)
	empty_ctx["cores"] = [{"items": {}, "item_capacity": 100, "planet_items": []}]
	proof["fill_core_empty_items"] = state.source_game_service_check_update_state(empty_ctx).get("completed").has("fillCoreAllCampaign")
	var graph_ctx := base.duplicate(true)
	graph_ctx["power_graphs"] = [{"size": 2, "first_team_is_player": true, "has_samples": true, "power_balance": -200.0, "battery_stored": 1000001}, {"size": 2, "first_team_is_player": true, "has_samples": true, "power_balance": 2000.0, "battery_stored": 1000000}]
	var graph_result := state.source_game_service_check_update_state(graph_ctx)
	proof["power_thresholds_strict"] = graph_result.get("completed").has("negative10kPower") and graph_result.get("completed").has("store1milPower") and graph_result.get("completed").has("positive100kPower")
	var skip_ctx := base.duplicate(true)
	skip_ctx["power_graphs"] = [{"size": 1, "first_team_is_player": true, "has_samples": true, "power_balance": -99999.0, "battery_stored": 9999999}, {"size": 5, "first_team_is_player": false, "has_samples": true, "power_balance": -99999.0, "battery_stored": 9999999}]
	var skip_result := state.source_game_service_check_update_state(skip_ctx)
	proof["graph_short_circuit"] = skip_result.get("completed").is_empty() and skip_result.get("samples_checked") == 0
	proof["balance_times_60"] = graph_result.get("balances") == [-12000.0, 120000.0]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceCheckUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
