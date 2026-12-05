extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- EnemySpawnFilter.isPost() (N2592):
	# EnemySpawnFilter.isPost() (EnemySpawnFilter.java:44-46):
	#     public boolean isPost(){
	#         return true;
	#     }
	# A trivial-default constant: this filter
	# can *only* be used while generating the map
	# (e.g. is not undoable). The function takes no params
	# (the N2486 zero-param precedent). The proof
	# calls the pure function with no inputs (no
	# live tick, no game state) and pins the
	# constant true as a real bool. TRAP (do not
	# invent an input): the constant needs no frame
	# value. This slice ports ONLY isPost: it
	# does not touch isBuffered() (the C8-23 SLOT-A
	# family, N2591) or icon() (C11 presentation).

	# The value is exactly the constant true.
	var result: Dictionary = filter_state.source_enemy_spawn_filter_is_post_state()
	proof["enemy_spawn_filter_is_post_returns_true"] = result.get("is_post") == true

	# The result carries exactly the one envelope key.
	proof["enemy_spawn_filter_is_post_returns_one_key_envelope"] = result.size() == 1 and result.has("is_post")

	# The value is a real bool, not an int.
	proof["enemy_spawn_filter_is_post_returns_bool"] = typeof(result.get("is_post")) == TYPE_BOOL

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = filter_state.source_enemy_spawn_filter_is_post_state()
	proof["enemy_spawn_filter_is_post_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = filter_state.source_enemy_spawn_filter_is_post_state()
	proof["enemy_spawn_filter_is_post_stateless_across_calls"] = third == result

	# The result carries the is_post key.
	proof["enemy_spawn_filter_is_post_result_has_is_post_key"] = result.has("is_post")

	# The value is a bool, never an int (bool != int
	# is a script error in GDScript 4.6, so this
	# uses typeof, per the N2583 lesson).
	proof["enemy_spawn_filter_is_post_is_bool_not_int"] = typeof(result.get("is_post")) != TYPE_INT

	# The value is never null.
	proof["enemy_spawn_filter_is_post_not_null"] = result.get("is_post") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EnemySpawnFilterIsPostProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
