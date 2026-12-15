extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var empty4: Array = [{}, {}, {}, {}]
	var r: Dictionary = state.source_cell_liquid_update_state(false, true, 0.75, 1.2, 0.11, 0.25, 100.0, 2.0, 50.0, true, empty4, {}, empty4, empty4)
	proof["cell_liquid_update_fire_off_no_op"] = r.get("ops").is_empty() and r.get("reacted") == false and r.get("puddle_amount") == 50.0
	var rn: Dictionary = state.source_cell_liquid_update_state(true, false, 0.75, 1.2, 0.11, 0.25, 100.0, 2.0, 50.0, true, empty4, {}, empty4, empty4)
	proof["cell_liquid_update_no_spread_target"] = rn.get("ops").is_empty() and rn.get("reacted") == false
	var corner: Array = [{"tile_present": true, "build_present": true, "liquids_present": true, "spread_amount": 10.0}, {}, {}, {}]
	var rc: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.0, 0.25, 100.0, 2.0, 50.0, false, corner, {}, empty4, empty4)
	proof["cell_liquid_update_corner_remove_deposit"] = rc.get("scaling") == 0.25 and rc.get("ops").size() == 2 and rc.get("ops")[0].get("op") == "liquids_remove" and absf(rc.get("ops")[0].get("amount") - 0.09375) < 0.000001 and rc.get("ops")[1].get("op") == "deposit" and absf(rc.get("ops")[1].get("amount") - 0.45) < 0.000001 and rc.get("reacted") == true
	var corner_t: Array = [{"tile_present": true, "build_present": true, "liquids_present": true, "spread_amount": 0.0001}, {}, {}, {}]
	var rt: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.11, 0.25, 100.0, 2.0, 50.0, false, corner_t, {"build_present": true, "liquids_present": true, "spread_amount": 0.0001}, empty4, empty4)
	proof["cell_liquid_update_threshold_strict"] = rt.get("ops").is_empty() and rt.get("reacted") == false
	var card: Array = [{"tile_present": true}, {"tile_present": false}, {"tile_present": true}, {}]
	var rm: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.11, 0.25, 100.0, 2.0, 50.0, false, empty4, {"build_present": true, "liquids_present": true, "spread_amount": 10.0}, card, empty4)
	proof["cell_liquid_update_center_spread_damage"] = rm.get("ops").size() == 3 and rm.get("ops")[0].get("kind") == "center" and absf(rm.get("ops")[0].get("amount") - 0.75) < 0.000001 and rm.get("ops")[2].get("op") == "build_damage" and absf(rm.get("ops")[2].get("amount") - 0.055) < 0.000001
	var near: Array = [{"tile_present": true, "other_present": true, "other_is_spread_target": true, "other_amount": 90.0}, {}, {}, {}]
	var rp: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.0, 0.25, 100.0, 2.0, 50.0, false, empty4, {}, empty4, near)
	proof["cell_liquid_update_nearby_puddle_transfer"] = rp.get("ops").is_empty() and absf(rp.get("puddle_amount") - 55.625) < 0.000001 and rp.get("reacted") == true
	var near2: Array = [{"tile_present": true, "other_present": true, "other_is_spread_target": true, "other_amount": 20.0}, {}, {}, {}]
	var rr: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.0, 0.25, 100.0, 2.0, 50.0, false, empty4, {}, empty4, near2)
	proof["cell_liquid_update_nearby_puddle_remove_deposit"] = absf(rr.get("puddle_amount") - 51.25) < 0.000001 and rr.get("ops").size() == 2 and rr.get("ops")[0].get("op") == "other_remove" and rr.get("ops")[1].get("kind") == "nearby" and absf(rr.get("ops")[1].get("amount") - 100.0 / 3.0) < 0.0001
	var rneo: Dictionary = state.source_cell_liquid_update_state(true, true, 0.75, 1.2, 0.0, 0.25, 100.0, 2.0, 50.0, true, corner, {}, empty4, empty4)
	proof["cell_liquid_update_neoplasm_event"] = rneo.get("ops").size() == 3 and rneo.get("ops")[2] == {"op": "event", "trigger": "neoplasmReact"} and rc.get("ops").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CellLiquidUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
