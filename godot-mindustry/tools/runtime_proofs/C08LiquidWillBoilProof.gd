extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Liquid.willBoil() (N2629):
	# Liquid.willBoil() (Liquid.java:111-112):
	#     public boolean willBoil(){
	#         return Attribute.heat.env() >= boilPoint;
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). TRAP (>=, not >): at exactly the
	# boil point the result is true.

	# Below the boil point: no boiling.
	proof["will_boil_below"] = registry_state.source_liquid_will_boil_state(1.0, 2.0).get("will_boil") == false

	# Exactly at the boil point: boiling (>=, not >).
	proof["will_boil_at_boil_point"] = registry_state.source_liquid_will_boil_state(2.0, 2.0).get("will_boil") == true

	# Above the boil point: boiling.
	proof["will_boil_above"] = registry_state.source_liquid_will_boil_state(3.0, 2.0).get("will_boil") == true

	# No heat at all: no boiling.
	proof["will_boil_zero_heat"] = registry_state.source_liquid_will_boil_state(0.0, 2.0).get("will_boil") == false

	# A negative boil point (Liquid.java:88 sets -1 for
	# some liquids) boils even with no heat.
	proof["will_boil_negative_boil_point"] = registry_state.source_liquid_will_boil_state(0.0, -1.0).get("will_boil") == true

	# A very high boil point stays unboiled.
	proof["will_boil_high_boil_point"] = registry_state.source_liquid_will_boil_state(1.5, 100.0).get("will_boil") == false

	# The value is a real bool, not an int.
	var result: Dictionary = registry_state.source_liquid_will_boil_state(3.0, 2.0)
	proof["will_boil_returns_bool"] = typeof(result.get("will_boil")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["will_boil_result_has_key"] = result.size() == 1 and result.has("will_boil")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidWillBoilProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
