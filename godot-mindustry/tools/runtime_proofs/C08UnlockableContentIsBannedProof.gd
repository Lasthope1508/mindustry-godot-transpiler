extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.isBanned() (N2605):
	# UnlockableContent.isBanned()
	# (UnlockableContent.java:128-130):
	#     public boolean isBanned(){
	#         return false;
	#     }
	# A zero-param constant base default:
	# unlockable content is not banned unless a
	# subclass override says otherwise (the
	# UnitType override is live and is NOT
	# ported here). The proof pins the constant
	# as a real TYPE_BOOL result.
	# TRAP (Godot 4.6.2, the N2583 lesson):
	# bool != int is a script error in GDScript
	# 4.6 -- proofs compare bools with typeof,
	# never `!=`. TRAP (Godot 4.6.2, the N2492
	# lesson): float zero constants in one script
	# all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	var result: Dictionary = registry_state.source_unlockable_content_is_banned_state()

	# The base default is constantly false.
	proof["is_banned_constant_false"] = result.get("is_banned") == false

	# The result is the one-key envelope
	# {"is_banned": ...}.
	proof["is_banned_returns_one_key_envelope"] = result.size() == 1 and result.has("is_banned")

	# The result is a real bool (TYPE_BOOL), not
	# int 0/1.
	proof["is_banned_returns_bool_not_int"] = typeof(result.get("is_banned")) == TYPE_BOOL

	# False is not int 0.
	proof["is_banned_false_not_int_zero"] = typeof(result.get("is_banned")) != TYPE_INT

	# The constant is deterministic across calls.
	var again: Dictionary = registry_state.source_unlockable_content_is_banned_state()
	proof["is_banned_deterministic"] = again == result

	# The constant is stateless across calls.
	var third: Dictionary = registry_state.source_unlockable_content_is_banned_state()
	proof["is_banned_stateless_across_calls"] = third == result

	# The result carries the is_banned key.
	proof["is_banned_result_has_is_banned_key"] = result.has("is_banned")

	# The base default is not true.
	proof["is_banned_not_true"] = result.get("is_banned") != true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentIsBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
