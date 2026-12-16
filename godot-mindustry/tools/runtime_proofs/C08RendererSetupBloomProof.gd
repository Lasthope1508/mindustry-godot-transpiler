extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s0: Dictionary = {"bloom": null, "settings": {"bloom": true}}
	var r0: Dictionary = state.source_renderer_setup_bloom_state(s0, null, null, "new0")
	proof["sb_no_bloom_creates"] = r0.get("ops") == [["bloom_create", true]] and s0.get("bloom") == "new0"
	var s1: Dictionary = {"bloom": "old1", "settings": {"bloom": true}}
	var r1: Dictionary = state.source_renderer_setup_bloom_state(s1, null, null, "new1")
	proof["sb_existing_disposed_then_created"] = r1.get("ops") == [["bloom_dispose", "old1"], ["bloom_create", true]] and s1.get("bloom") == "new1"
	var s2: Dictionary = {"bloom": null, "settings": {"bloom": true}}
	var r2: Dictionary = state.source_renderer_setup_bloom_state(s2, null, "glfail", "new2")
	proof["sb_create_error_caught"] = r2.get("ops") == [["bloom_create", true], ["settings_put", "bloom", false], ["show_error_message", "@error.bloom"], ["log_err", "glfail"]]
	proof["sb_create_error_bloom_stays_null"] = s2.get("bloom") == null
	var s3: Dictionary = {"bloom": "old3", "settings": {"bloom": true}}
	var r3: Dictionary = state.source_renderer_setup_bloom_state(s3, "dispfail", null, "new3")
	proof["sb_dispose_error_skips_create"] = r3.get("ops") == [["bloom_dispose", "old3"], ["settings_put", "bloom", false], ["show_error_message", "@error.bloom"], ["log_err", "dispfail"]]
	proof["sb_dispose_error_keeps_old_bloom"] = s3.get("bloom") == "old3"
	proof["sb_error_disables_setting"] = s2.get("settings").get("bloom") == false and s3.get("settings").get("bloom") == false
	proof["sb_success_keeps_setting"] = s0.get("settings").get("bloom") == true and s1.get("settings").get("bloom") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererSetupBloomProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
