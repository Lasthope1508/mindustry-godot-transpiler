extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.Context.getSector() (N2628):
	#         public Sector getSector(){
	#             return sector;
	#         }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# A sector id passes through.
	proof["get_sector_returns_id"] = world_state.source_world_context_get_sector_state(7).get("sector") == 7

	# No sector returns null.
	proof["get_sector_returns_null"] = world_state.source_world_context_get_sector_state(null).get("sector") == null

	# The result carries exactly the one envelope key.
	var result: Dictionary = world_state.source_world_context_get_sector_state(7)
	proof["get_sector_returns_one_key_envelope"] = result.size() == 1 and result.has("sector")

	# The result carries the sector key.
	proof["get_sector_result_has_sector_key"] = result.has("sector")

	# A sector id is a real int.
	proof["get_sector_id_is_int"] = typeof(result.get("sector")) == TYPE_INT

	# The absent branch is really null (TYPE_NIL).
	var absent: Dictionary = world_state.source_world_context_get_sector_state(null)
	proof["get_sector_null_is_nil"] = typeof(absent.get("sector")) == TYPE_NIL

	# The function is deterministic.
	proof["get_sector_deterministic"] = world_state.source_world_context_get_sector_state(7) == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = world_state.source_world_context_get_sector_state(7)
	proof["get_sector_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldContextGetSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
