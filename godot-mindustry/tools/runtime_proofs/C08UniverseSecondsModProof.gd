extends Node

const universe_state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Universe.secondsMod(float, float) (N2633):
# Universe.secondsMod(float, float) (core/src/mindustry/game/Universe.java):
# public float secondsMod(float mod, float scale){
# return (seconds() / scale) % mod;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.

	proof["universe_seconds_mod_basic"] = universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0).get("seconds_mod") == 5.0
	proof["universe_seconds_mod_zero_seconds"] = universe_state.source_universe_seconds_mod_state(0, 60.0, 1.0).get("seconds_mod") == 0.0
	proof["universe_seconds_mod_is_float"] = typeof(universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0).get("seconds_mod")) == TYPE_FLOAT
	proof["universe_seconds_mod_idempotent"] = universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0) == universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0)
	proof["universe_seconds_mod_returns_float"] = typeof(universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0).get("seconds_mod")) == TYPE_FLOAT
	proof["universe_seconds_mod_result_has_key"] = universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0).has("seconds_mod")
	proof["universe_seconds_mod_result_size_one"] = universe_state.source_universe_seconds_mod_state(125, 60.0, 1.0).size() == 1
	proof["universe_seconds_mod_scale_two"] = universe_state.source_universe_seconds_mod_state(125, 60.0, 2.0).get("seconds_mod") == 2.5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseSecondsModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
