extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.isHidden() (N2605):
	# UnlockableContent.isHidden()
	# (UnlockableContent.java:229-231):
	#     public boolean isHidden(){
	#         return false;
	#     }
	# A zero-param constant base default: this is
	# the BASE of the isHidden family -- the
	# seven N2583 overrides replace it, the base
	# itself always returns false, so content
	# shows in the database dialog. The proof
	# pins the constant as a real TYPE_BOOL
	# result.
	# TRAP (Godot 4.6.2, the N2583 lesson):
	# bool != int is a script error in GDScript
	# 4.6 -- proofs compare bools with typeof,
	# never `!=`. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	var result: Dictionary = registry_state.source_unlockable_content_is_hidden_state()

	# The base default is constantly false.
	proof["is_hidden_constant_false"] = result.get("is_hidden") == false

	# The result is the one-key envelope
	# {"is_hidden": ...}.
	proof["is_hidden_returns_one_key_envelope"] = result.size() == 1 and result.has("is_hidden")

	# The result is a real bool (TYPE_BOOL), not
	# int 0/1.
	proof["is_hidden_returns_bool_not_int"] = typeof(result.get("is_hidden")) == TYPE_BOOL

	# False is not int 0.
	proof["is_hidden_false_not_int_zero"] = typeof(result.get("is_hidden")) != TYPE_INT

	# The constant is deterministic across calls.
	var again: Dictionary = registry_state.source_unlockable_content_is_hidden_state()
	proof["is_hidden_deterministic"] = again == result

	# The constant is stateless across calls.
	var third: Dictionary = registry_state.source_unlockable_content_is_hidden_state()
	proof["is_hidden_stateless_across_calls"] = third == result

	# The result carries the is_hidden key.
	proof["is_hidden_result_has_is_hidden_key"] = result.has("is_hidden")

	# The base default is not true (it differs
	# from the Planet override, N2583).
	proof["is_hidden_not_true"] = result.get("is_hidden") != true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
