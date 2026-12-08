extends Node

const universe_state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Universe.turn() (N2633):
# Universe.turn() (core/src/mindustry/game/Universe.java):
# public int turn(){
# return turn;
# Frame: turn is a plain field read; no live tick is involved.

	proof["universe_turn_basic"] = universe_state.source_universe_turn_state(42).get("turn") == 42
	proof["universe_turn_zero"] = universe_state.source_universe_turn_state(0).get("turn") == 0
	proof["universe_turn_is_int"] = typeof(universe_state.source_universe_turn_state(42).get("turn")) == TYPE_INT
	proof["universe_turn_idempotent"] = universe_state.source_universe_turn_state(42) == universe_state.source_universe_turn_state(42)
	proof["universe_turn_returns_int"] = typeof(universe_state.source_universe_turn_state(7).get("turn")) == TYPE_INT
	proof["universe_turn_result_has_key"] = universe_state.source_universe_turn_state(7).has("turn")
	proof["universe_turn_result_size_one"] = universe_state.source_universe_turn_state(7).size() == 1
	proof["universe_turn_negative"] = universe_state.source_universe_turn_state(-1).get("turn") == -1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseTurnProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
