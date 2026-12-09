extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.powerConsumption() (N2646):
# Schematic.powerConsumption() (core/src/mindustry/game/Schematic.java):
#     public float powerConsumption(){
#         return tiles.sumf(s -> s.block.consPower != null ? s.block.consPower.usage : 0f);
# Frame: The frame hands the precomputed per-tile consPower usage (0.0 where consPower is null); GD sums the array.

	proof['schematic_power_consumption_value'] = schematic_state.source_schematic_power_consumption_state([1.5, 0.0, 2.25]).get("power_consumption") == 3.75
	proof['schematic_power_consumption_empty'] = schematic_state.source_schematic_power_consumption_state([]).get("power_consumption") == 0.0
	proof['schematic_power_consumption_all_zero'] = schematic_state.source_schematic_power_consumption_state([0.0, 0.0]).get("power_consumption") == 0.0
	proof['schematic_power_consumption_single'] = schematic_state.source_schematic_power_consumption_state([4.5]).get("power_consumption") == 4.5
	proof['schematic_power_consumption_returns_float'] = typeof(schematic_state.source_schematic_power_consumption_state([1.5]).get("power_consumption")) == TYPE_FLOAT
	proof['schematic_power_consumption_result_has_key'] = schematic_state.source_schematic_power_consumption_state([1.5]).has("power_consumption")
	proof['schematic_power_consumption_result_size_one'] = schematic_state.source_schematic_power_consumption_state([1.5]).size() == 1
	proof['schematic_power_consumption_idempotent'] = schematic_state.source_schematic_power_consumption_state([1.5, 2.25]) == schematic_state.source_schematic_power_consumption_state([1.5, 2.25])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicPowerConsumptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
