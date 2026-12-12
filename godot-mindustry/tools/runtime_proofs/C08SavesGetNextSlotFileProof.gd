extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", [])
	proof["empty_dir_zero"] = r0.get("file") == "saves/0.msav" and r0.get("index") == 0
	var r1: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", ["saves/0.msav"])
	proof["first_taken"] = r1.get("file") == "saves/1.msav"
	var r2: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", ["saves/0.msav", "saves/2.msav"])
	proof["gap_used"] = r2.get("file") == "saves/1.msav" and r2.get("index") == 1
	var r3: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", ["saves/0.msav", "saves/1.msav", "saves/2.msav"])
	proof["all_taken_next"] = r3.get("file") == "saves/3.msav"
	var r4: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", ["other/0.msav"])
	proof["other_dir_ignored"] = r4.get("index") == 0
	var r5: Dictionary = state.source_saves_get_next_slot_file_state("saves", "msav", ["saves/0.txt"])
	proof["other_extension_ignored"] = r5.get("index") == 0
	proof["index_matches"] = r3.get("index") == 3
	var r6: Dictionary = state.source_saves_get_next_slot_file_state("saves", "dat", ["saves/0.dat"])
	proof["extension_used"] = r6.get("file") == "saves/1.dat"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetNextSlotFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
