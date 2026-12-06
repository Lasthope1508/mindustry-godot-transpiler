extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.showUnlock() (N2599):
	# UnlockableContent.showUnlock()
	# (UnlockableContent.java:234-236):
	#     public boolean showUnlock(){
	#         return true;
	#     }
	# A zero-param constant base default: an
	# unlock notification toast is shown for
	# unlockable content unless an override says
	# otherwise (StatusEffect.showUnlock, N2599
	# D3, returns false). The proof pins the
	# constant as a real TYPE_BOOL result.
	# TRAP (Godot 4.6.2, the N2583 lesson):
	# bool != int is a script error in GDScript
	# 4.6 -- proofs compare bools with typeof,
	# never `!=`. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	var result: Dictionary = registry_state.source_unlockable_content_show_unlock_state()

	# The base default is constantly true.
	proof["show_unlock_constant_true"] = result.get("show_unlock") == true

	# The result is the one-key envelope
	# {"show_unlock": ...}.
	proof["show_unlock_returns_one_key_envelope"] = result.size() == 1 and result.has("show_unlock")

	# The result is a real bool (TYPE_BOOL), not
	# int 0/1.
	proof["show_unlock_returns_bool_not_int"] = typeof(result.get("show_unlock")) == TYPE_BOOL

	# True is not int 1.
	proof["show_unlock_true_not_int_one"] = typeof(result.get("show_unlock")) != TYPE_INT

	# The constant is deterministic across calls.
	var again: Dictionary = registry_state.source_unlockable_content_show_unlock_state()
	proof["show_unlock_deterministic"] = again == result

	# The constant is stateless across calls.
	var third: Dictionary = registry_state.source_unlockable_content_show_unlock_state()
	proof["show_unlock_stateless_across_calls"] = third == result

	# The result carries the show_unlock key.
	proof["show_unlock_result_has_show_unlock_key"] = result.has("show_unlock")

	# The base default is not false (it differs
	# from the StatusEffect override).
	proof["show_unlock_not_false"] = result.get("show_unlock") != false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentShowUnlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
