extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.isGenerating() (N2628):
	#         public boolean isGenerating(){
	#             return World.this.isGenerating();
	#         }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# True passes through.
	proof["is_generating_true_passthrough"] = world_state.source_world_context_is_generating_state(true).get("is_generating") == true

	# False passes through.
	proof["is_generating_false_passthrough"] = world_state.source_world_context_is_generating_state(false).get("is_generating") == false

	# The result is a real bool.
	var result: Dictionary = world_state.source_world_context_is_generating_state(true)
	proof["is_generating_result_is_bool"] = typeof(result.get("is_generating")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["is_generating_is_bool_not_int"] = typeof(result.get("is_generating")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["is_generating_returns_one_key_envelope"] = result.size() == 1 and result.has("is_generating")

	# The result carries the is_generating key.
	proof["is_generating_result_has_is_generating_key"] = result.has("is_generating")

	# The function is deterministic.
	proof["is_generating_deterministic"] = world_state.source_world_context_is_generating_state(true) == result

	# The value is never null.
	proof["is_generating_not_null"] = result.get("is_generating") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextIsGeneratingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
