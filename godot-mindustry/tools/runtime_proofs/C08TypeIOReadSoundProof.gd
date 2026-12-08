extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readSound(Reads) (N2611):
	# TypeIO.java:1114-1115:
	# public static Sound readSound(Reads read){
	# return Sounds.getSound(read.s());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_sound_state("pew")
	proof["sound_is_read_name"] = result.get("sound") == "pew"
	proof["sound_is_string"] = typeof(result.get("sound")) == TYPE_STRING
	var empty: Dictionary = state.source_type_io_read_sound_state("")
	proof["sound_empty_name_passes"] = empty.get("sound") == ""
	proof["sound_returns_one_key_envelope"] = result.size() == 1 and result.has("sound")
	proof["sound_result_has_sound_key"] = result.has("sound")
	var again: Dictionary = state.source_type_io_read_sound_state("pew")
	proof["sound_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_sound_state("pew")
	proof["sound_stateless_across_calls"] = third == result
	proof["sound_not_null"] = result.get("sound") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadSoundProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
