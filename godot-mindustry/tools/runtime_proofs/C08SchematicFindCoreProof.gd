extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.findCore() (N2658):
	# Schematic.java:57-61:
	# public CoreBlock findCore(){
	# Stile tile = tiles.find(s -> s.block instanceof CoreBlock);
	# if(tile == null) throw new IllegalArgumentException("Schematic is missing a core!");
	# return (CoreBlock)tile.block;
	# }
	# Frame: the frame hands the precomputed
	# per-tile is-CoreBlock flags plus the block
	# names. The Java throw is an error envelope
	# here (the N2654 precedent).

	var result: Dictionary = state.source_schematic_find_core_state([false, true, false], ["copper-wall", "core-shard", "router"])
	proof["find_core_first"] = result.get("core") == "core-shard" and result.get("error") == null
	proof["find_core_first_tile"] = state.source_schematic_find_core_state([true, false], ["core-nucleus", "router"]).get("core") == "core-nucleus"
	proof["find_core_missing_error"] = state.source_schematic_find_core_state([false, false], ["router", "copper-wall"]).get("core") == null
	proof["find_core_empty"] = state.source_schematic_find_core_state([], []).get("error") != null
	proof["find_core_error_message_exact"] = state.source_schematic_find_core_state([false], ["router"]).get("error") == "Schematic is missing a core!"
	proof["find_core_envelope_two_keys"] = result.size() == 2 and result.has("core") and result.has("error")
	var again: Dictionary = state.source_schematic_find_core_state([false, true, false], ["copper-wall", "core-shard", "router"])
	proof["find_core_deterministic"] = again == result
	var third: Dictionary = state.source_schematic_find_core_state([false, true, false], ["copper-wall", "core-shard", "router"])
	proof["find_core_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicFindCoreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
