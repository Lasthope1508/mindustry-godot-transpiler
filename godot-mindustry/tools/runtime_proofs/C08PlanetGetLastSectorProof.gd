extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getLastSector() (N2627):
	# Planet.getLastSector() (Planet.java:312-317):
	#     public @Nullable Sector getLastSector(){
	#         if(sectors.isEmpty()){
	#             return null;
	#         }
	#         return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));
	#     }
	# TRAP (null, not -1): the empty branch returns null, never a
	# sentinel index. TRAP (clamp): the stored value is clamped to
	# sectors.size - 1.

	# No sectors means null, never a sentinel index.
	proof["last_sector_empty_is_null"] = registry_state.source_planet_get_last_sector_state(0, false, 0, 0).get("last_sector") == null

	# A stored setting inside the range is used as the index.
	proof["last_sector_stored_value_used"] = registry_state.source_planet_get_last_sector_state(5, true, 2, 0).get("last_sector") == 2

	# A stored value past the end is clamped to the last sector.
	proof["last_sector_clamped_to_last"] = registry_state.source_planet_get_last_sector_state(5, true, 9, 0).get("last_sector") == 4

	# With no stored setting the start sector is the default.
	proof["last_sector_start_sector_default"] = registry_state.source_planet_get_last_sector_state(5, false, 0, 3).get("last_sector") == 3

	# The start sector is clamped the same way when it is past the end.
	proof["last_sector_start_clamped"] = registry_state.source_planet_get_last_sector_state(5, false, 0, 9).get("last_sector") == 4

	# A single-sector planet always returns index 0.
	proof["last_sector_single_sector_is_zero"] = registry_state.source_planet_get_last_sector_state(1, false, 0, 0).get("last_sector") == 0

	# The value is a real int, not a float.
	var result: Dictionary = registry_state.source_planet_get_last_sector_state(5, true, 2, 0)
	proof["last_sector_returns_int"] = typeof(result.get("last_sector")) == TYPE_INT

	# The result carries exactly the one envelope key.
	proof["last_sector_result_has_key"] = result.size() == 1 and result.has("last_sector")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetLastSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
