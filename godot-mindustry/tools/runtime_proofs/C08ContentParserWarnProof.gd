extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentParser.warn(String, Object...) (N2698): core/src/mindustry/mod/ContentParser.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_content_parser_warn_state("copper", "items.json", "bad @", ["x", 3])
	proof["dispatch_warn"] = r.get("dispatch") == "warn"
	proof["string_kept"] = r.get("string") == "bad @"
	proof["format_kept"] = r.get("format") == ["x", 3]
	var via: Dictionary = state.source_content_parser_warn_context_state("copper", "items.json", "bad @", ["x", 3])
	proof["matches_warn_context"] = via.get("dispatch") == r.get("dispatch") and via.get("string") == r.get("string") and via.get("format") == r.get("format")
	proof["null_context_ok"] = state.source_content_parser_warn_state(null, null, "s", []).get("string") == "s"
	proof["three_keys"] = r.size() == 3
	proof["empty_format_kept"] = state.source_content_parser_warn_state(null, null, "s", []).get("format") == []
	proof["dispatch_is_string"] = typeof(r.get("dispatch")) == TYPE_STRING

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserWarnProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
