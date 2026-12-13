extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var music: Dictionary = {"id": 3}
	var r1: Dictionary = state.source_net_client_play_music_state(null, true, false, music)
	proof["guarded_null_name"] = r1.get("guarded") == true and r1.get("ops").is_empty()
	var r2: Dictionary = state.source_net_client_play_music_state("boss", false, true, music)
	proof["guarded_headless"] = r2.get("guarded") == true and r2.get("ops").is_empty()
	proof["find_not_called_guarded"] = r1.get("find_called") == false and r2.get("find_called") == false and r1.get("music") == null
	var r3: Dictionary = state.source_net_client_play_music_state("boss", true, false, music)
	proof["play_op_identity"] = r3.get("guarded") == false and r3.get("find_called") == true and is_same(r3.get("music"), music) and is_same(r3.get("ops")[0][1], music)
	proof["interrupt_kept"] = r3.get("interrupt") == true and r3.get("ops")[0][2] == true
	var r4: Dictionary = state.source_net_client_play_music_state("missing", false, false, null)
	proof["null_music_still_plays"] = r4.get("ops").size() == 1 and r4.get("ops")[0][0] == "play_music" and r4.get("ops")[0][1] == null
	var r5: Dictionary = state.source_net_client_play_music_state("", false, false, music)
	proof["empty_name_plays"] = r5.get("guarded") == false and r5.get("ops").size() == 1
	proof["ops_order"] = r3.get("ops").size() == 1 and r3.get("ops")[0][0] == "play_music"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientPlayMusicProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
