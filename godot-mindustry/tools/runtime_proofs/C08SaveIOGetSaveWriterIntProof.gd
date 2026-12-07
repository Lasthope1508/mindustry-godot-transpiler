extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.getSaveWriter(int) (N2606):
	# SaveIO.getSaveWriter(int) (SaveIO.java:35-37):
	#     public static @Nullable SaveVersion getSaveWriter(int version){
	#         return versions.get(version);
	#     }
	# versions (SaveIO.java:22) is a static
	# IntMap<SaveVersion>; ObjectMap.get returns
	# null for an absent key. The proof drives
	# the pure function with a present version
	# (7) and an absent one (false): present
	# returns the version int, absent returns
	# null -- never 0. TRAP (null, not zero):
	# the absent branch is null, so the type
	# pins use typeof checks only, never compare
	# a null against an int.

	# A present version returns its version number.
	var present: Dictionary = save_io_state.source_save_io_get_save_writer_int_state(true, 7)
	proof["save_writer_int_present_returns_version"] = present.get("save_writer") == 7

	# An absent version returns null.
	var absent: Dictionary = save_io_state.source_save_io_get_save_writer_int_state(false, 7)
	proof["save_writer_int_absent_returns_null"] = absent.get("save_writer") == null

	# The present value is a real int.
	proof["save_writer_int_present_is_int"] = typeof(present.get("save_writer")) == TYPE_INT

	# The absent value is null -- never 0, never an int.
	proof["save_writer_int_absent_is_null_not_zero"] = absent.get("save_writer") == null and typeof(absent.get("save_writer")) != TYPE_INT

	# Both results carry exactly the one envelope key.
	proof["save_writer_int_returns_one_key_envelope"] = present.size() == 1 and present.has("save_writer") and absent.size() == 1 and absent.has("save_writer")

	# Both results carry the save_writer key.
	proof["save_writer_int_result_has_save_writer_key"] = present.has("save_writer") and absent.has("save_writer")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = save_io_state.source_save_io_get_save_writer_int_state(true, 7)
	proof["save_writer_int_deterministic"] = again == present

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_io_get_save_writer_int_state(false, 7)
	proof["save_writer_int_stateless_across_calls"] = third == absent

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetSaveWriterIntProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
