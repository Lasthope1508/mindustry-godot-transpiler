extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Scripts.log(String, String) (N2698): core/src/mindustry/mod/Scripts.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_scripts_log_state("mod-a", "hello")
	proof["level_info"] = r.get("level") == "info"
	proof["format_exact"] = r.get("format") == "[@]: @"
	proof["source_kept"] = r.get("source") == "mod-a"
	proof["message_kept"] = r.get("message") == "hello"
	var via: Dictionary = state.source_scripts_log_level_state("info", "mod-a", "hello")
	proof["matches_level_overload"] = via.get("level") == r.get("level") and via.get("format") == r.get("format") and via.get("source") == r.get("source") and via.get("message") == r.get("message")
	proof["four_keys"] = r.size() == 4
	proof["level_is_string"] = typeof(r.get("level")) == TYPE_STRING
	proof["empty_message_kept"] = state.source_scripts_log_state("s", "").get("message") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsLogProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
