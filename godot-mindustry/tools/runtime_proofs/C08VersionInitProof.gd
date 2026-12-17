extends Node

const state := preload("res://src/game/SourceVersionState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var current := {"type": "custom", "number": 7, "modifier": "alpha", "commit_hash": "abc", "build_date": "2026", "is_steam": false, "build": 100, "revision": 2}
	var disabled := state.source_version_init_state({"enabled": false, "current": current, "properties": {"type": "official"}})
	proof["disabled_noop"] = disabled.get("type") == "custom" and disabled.get("build") == 100 and disabled.get("ops").is_empty()
	var props := {"type": "official", "number": "8", "modifier": "release-steam", "build": "120.3"}
	var desktop := state.source_version_init_state({"enabled": true, "current": current, "properties": props})
	proof["desktop_properties"] = desktop.get("file_source") == "fi_internal" and desktop.get("type") == "official" and desktop.get("number") == 8
	var android := state.source_version_init_state({"enabled": true, "is_android": true, "current": current, "properties": props})
	var ios := state.source_version_init_state({"enabled": true, "is_ios": true, "current": current, "properties": props})
	proof["android_ios_file"] = android.get("file_source") == "core_internal" and ios.get("file_source") == "core_internal" and android.get("ios_checked") == false and ios.get("ios_checked") == true
	proof["defaults_and_steam"] = desktop.get("commit_hash") == "unknown" and desktop.get("build_date") == "unknown" and desktop.get("is_steam") == true
	proof["dotted_build_revision"] = desktop.get("build") == 120 and desktop.get("revision") == 3
	var dotted_bad := state.source_version_init_state({"enabled": true, "current": current, "properties": {"modifier": "release", "build": "121."}})
	proof["dotted_build_throws_minus_one"] = dotted_bad.get("build") == -1 and dotted_bad.get("revision") == 2 and dotted_bad.get("ops").has("print_stack_trace")
	var plain := state.source_version_init_state({"enabled": true, "current": current, "properties": {"modifier": "release", "build": "-2147483648"}})
	var plain_ok := state.source_version_init_state({"enabled": true, "current": current, "properties": {"modifier": "release", "build": "121"}})
	proof["plain_build_can_parse"] = plain.get("build") == -1 and plain_ok.get("build") == 121 and plain_ok.get("revision") == 2
	var no_modifier := state.source_version_init_state({"enabled": true, "current": current, "properties": {"type": "official", "build": "121"}})
	var no_build := state.source_version_init_state({"enabled": true, "current": current, "properties": {"modifier": "release"}})
	proof["missing_modifier_or_build_throws"] = no_modifier.get("throws") == true and no_modifier.get("type") == "official" and no_build.get("throws") == true and no_build.get("build") == 100
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08VersionInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
