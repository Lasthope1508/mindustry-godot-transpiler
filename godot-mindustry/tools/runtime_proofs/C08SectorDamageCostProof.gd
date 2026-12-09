extends Node

const maps_state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SectorDamage.cost(Tile) (N2645):
# SectorDamage.cost(Tile) (SectorDamage.java:160-164):
#     static float cost(Tile tile){
#         return 1f +
#             (tile.block().isStatic() && tile.solid() ? 200f : 0f) +
#             (tile.build != null ? tile.build.health / (tile.build.block.size * tile.build.block.size) / 20f : 0f) +
#             (tile.floor().isLiquid ? 10f : 0f);
#     }
# Frame: every tile attribute arrives precomputed (static-and-solid, build
# presence/health/block size, floor-is-liquid); GD only evaluates the
# one-line float sum.

	proof['cost_value'] = maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false).get("cost") == 201.0
	proof['cost_is_float'] = typeof(maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false).get("cost")) == TYPE_FLOAT
	proof['cost_idempotent'] = maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false) == maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false)
	proof['cost_returns_float'] = typeof(maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false).get("cost")) == TYPE_FLOAT
	proof['cost_result_has_key'] = maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false).has("cost")
	proof['cost_result_size_one'] = maps_state.source_sector_damage_cost_state(true, false, 0.0, 1, false).size() == 1
	proof['cost_build'] = maps_state.source_sector_damage_cost_state(false, true, 100.0, 2, false).get("cost") == 2.25
	proof['cost_liquid'] = maps_state.source_sector_damage_cost_state(false, false, 0.0, 1, true).get("cost") == 11.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorDamageCostProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
