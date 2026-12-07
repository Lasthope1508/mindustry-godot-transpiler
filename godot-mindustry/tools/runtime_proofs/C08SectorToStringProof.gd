extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.toString() (N2608):
	# Sector.toString() (Sector.java:249-251):
	#     public String toString(){
	#         return planet.name + "#" + id + " (" + name() + ")";
	#     }
	# A pure string join on three precomputed values:
	# the planet name, the sector id and the sector
	# name as returned by name() -- name() itself is
	# ported separately in B6, this slice only takes
	# its precomputed result.
	# TRAP (decimal id): the id renders with
	# str(id), never hex.

	# The three parts join in the exact Java shape.
	proof["to_string_joins_planet_hash_id_name"] = registry_state.source_sector_to_string_state("Serpulo", 3, "Frozen Forest").get("to_string") == "Serpulo#3 (Frozen Forest)"

	# An empty sector name still renders the parens.
	proof["to_string_empty_sector_name"] = registry_state.source_sector_to_string_state("Serpulo", 3, "").get("to_string") == "Serpulo#3 ()"

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_sector_to_string_state("Serpulo", 3, "Frozen Forest")
	proof["to_string_returns_one_key_envelope"] = result.size() == 1 and result.has("to_string")

	# The value is a real String.
	proof["to_string_returns_string"] = typeof(result.get("to_string")) == TYPE_STRING

	# The id renders decimal: 42 is "#42".
	proof["to_string_id_is_decimal"] = registry_state.source_sector_to_string_state("Erekir", 42, "X").get("to_string") == "Erekir#42 (X)"

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_sector_to_string_state("Serpulo", 3, "Frozen Forest")
	proof["to_string_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_sector_to_string_state("Serpulo", 3, "Frozen Forest")
	proof["to_string_stateless_across_calls"] = third == result

	# The result carries the to_string key.
	proof["to_string_result_has_to_string_key"] = result.has("to_string")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
