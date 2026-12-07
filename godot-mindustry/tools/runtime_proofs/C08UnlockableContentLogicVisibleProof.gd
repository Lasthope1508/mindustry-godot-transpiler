extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.logicVisible() (N2605):
	# UnlockableContent.logicVisible()
	# (UnlockableContent.java:238-240):
	#     public boolean logicVisible(){
	#         return !isHidden();
	#     }
	# A zero-param delegate: the GD function
	# calls the GD isHidden function of this
	# same slice (the base default, constantly
	# false) and negates it, so logicVisible is
	# constantly true. The proof pins the
	# constant AND its agreement with the GD
	# callee's negation (the delegate is real,
	# not a duplicated constant).
	# TRAP (Godot 4.6.2, the N2583 lesson):
	# bool != int is a script error in GDScript
	# 4.6 -- proofs compare bools with typeof,
	# never `!=`. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	var result: Dictionary = registry_state.source_unlockable_content_logic_visible_state()

	# With the base default the delegate result
	# is constantly true.
	proof["logic_visible_constant_true"] = result.get("logic_visible") == true

	# The result agrees with the negation of
	# the GD isHidden callee of this slice --
	# the delegation is real.
	proof["logic_visible_matches_is_hidden_negation"] = result.get("logic_visible") == (not registry_state.source_unlockable_content_is_hidden_state().get("is_hidden"))

	# The result is the one-key envelope
	# {"logic_visible": ...}.
	proof["logic_visible_returns_one_key_envelope"] = result.size() == 1 and result.has("logic_visible")

	# The result is a real bool (TYPE_BOOL), not
	# int 0/1.
	proof["logic_visible_returns_bool_not_int"] = typeof(result.get("logic_visible")) == TYPE_BOOL

	# True is not int 1.
	proof["logic_visible_true_not_int_one"] = typeof(result.get("logic_visible")) != TYPE_INT

	# The delegate is deterministic across calls.
	var again: Dictionary = registry_state.source_unlockable_content_logic_visible_state()
	proof["logic_visible_deterministic"] = again == result

	# The result carries the logic_visible key.
	proof["logic_visible_result_has_logic_visible_key"] = result.has("logic_visible")

	# The delegate result is not false.
	proof["logic_visible_not_false"] = result.get("logic_visible") != false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentLogicVisibleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
