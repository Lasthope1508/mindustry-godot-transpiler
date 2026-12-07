extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getStartSector() (N2608):
	# Planet.getStartSector() (Planet.java:287-289):
	#     public @Nullable Sector getStartSector(){
	#         return sectors.size == 0 ? null : sectors.get(startSector);
	#     }
	# A pure branch on precomputed values: the start
	# sector id when the planet has sectors, else
	# null. The frame carries the sector count and
	# the precomputed start-sector id (a Sector is
	# represented by its id int, the C8-25 F19
	# design) -- never the live sectors Seq.
	# TRAP (null, not -1): the empty branch returns
	# null (TYPE_NIL), never a sentinel id.

	# A nonempty planet returns the precomputed id.
	proof["start_sector_nonempty_returns_id"] = registry_state.source_planet_get_start_sector_state(3, 7).get("start_sector") == 7

	# An empty planet returns null.
	proof["start_sector_empty_returns_null"] = registry_state.source_planet_get_start_sector_state(0, 7).get("start_sector") == null

	# The empty-branch value is really null (nil),
	# not a sentinel int.
	proof["start_sector_empty_result_is_nil"] = typeof(registry_state.source_planet_get_start_sector_state(0, 7).get("start_sector")) == TYPE_NIL

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_planet_get_start_sector_state(3, 7)
	proof["start_sector_returns_one_key_envelope"] = result.size() == 1 and result.has("start_sector")

	# The nonempty-branch value is a real int.
	proof["start_sector_nonempty_result_is_int"] = typeof(result.get("start_sector")) == TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_get_start_sector_state(3, 7)
	proof["start_sector_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_planet_get_start_sector_state(3, 7)
	proof["start_sector_stateless_across_calls"] = third == result

	# The result carries the start_sector key.
	proof["start_sector_result_has_start_sector_key"] = result.has("start_sector")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetStartSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
