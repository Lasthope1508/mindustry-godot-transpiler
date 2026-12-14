extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.createMap(Fi, boolean) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:37-47. Frame: header/version/tags descriptor -- stream reads precomputed (version int, save-writer presence, meta tags Dictionary, Version.build); GD builds the unknown-version throw message verbatim and parses width/height from tags with StringMap.getInt semantics (missing/invalid -> 0). Map descriptor keeps tags by identity.

	var tags: Dictionary = {"width": "40", "height": "30", "name": "demo"}
	var result: Dictionary = state.source_map_io_create_map_state("maps/demo.msav", true, 13, true, tags, 146)
	var m: Dictionary = result.get("map", {})
	proof["create_map_descriptor_fields"] = result.get("throws") == false and result.get("message") == "" and m.get("file") == "maps/demo.msav" and m.get("version") == 13 and m.get("build") == 146
	proof["create_map_tags_identity"] = is_same(m.get("tags"), tags)
	proof["create_map_width_height_parsed"] = m.get("width") == 40 and m.get("height") == 30
	var missing: Dictionary = state.source_map_io_create_map_state("f", false, 13, true, {}, 1).get("map", {})
	proof["create_map_missing_tags_default_zero"] = missing.get("width") == 0 and missing.get("height") == 0
	var invalid: Dictionary = state.source_map_io_create_map_state("f", false, 13, true, {"width": "abc", "height": "12x"}, 1).get("map", {})
	proof["create_map_invalid_tag_default_zero"] = invalid.get("width") == 0 and invalid.get("height") == 0
	var unknown: Dictionary = state.source_map_io_create_map_state("f", false, 99, false, tags, 146)
	proof["create_map_unknown_version_throws"] = unknown.get("throws") == true and unknown.get("map", {"x": 1}).is_empty()
	proof["create_map_unknown_version_message"] = unknown.get("message") == "Unknown save version: 99. Are you trying to load a save from a newer version?"
	proof["create_map_custom_flag_passthrough"] = m.get("custom") == true and missing.get("custom") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOCreateMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
