extends Node

const state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Scripts.log(LogLevel, String, String) (N2698): core/src/mindustry/mod/Scripts.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_scripts_log_level_state("err", "mod-b", "boom")
	proof["level_kept"] = r.get("level") == "err"
	proof["format_exact"] = r.get("format") == "[@]: @"
	proof["source_kept"] = r.get("source") == "mod-b"
	proof["message_kept"] = r.get("message") == "boom"
	proof["warn_level_kept"] = state.source_scripts_log_level_state("warn", "s", "m").get("level") == "warn"
	proof["four_keys"] = r.size() == 4
	proof["format_is_string"] = typeof(r.get("format")) == TYPE_STRING
	proof["empty_source_kept"] = state.source_scripts_log_level_state("info", "", "m").get("source") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsLogLevelProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
