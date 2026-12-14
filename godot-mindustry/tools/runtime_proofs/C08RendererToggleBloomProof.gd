extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var bloom: Dictionary = {"bloom": "current"}
	var fresh: Dictionary = {"bloom": "fresh"}
	var enabled_present: Dictionary = state.source_renderer_toggle_bloom_state(true, true, bloom, fresh)
	proof["renderer_toggle_bloom_enabled_present_noop"] = enabled_present.get("ops", [1]).is_empty() and is_same(enabled_present.get("bloom"), bloom)
	var enabled_absent: Dictionary = state.source_renderer_toggle_bloom_state(true, false, null, fresh)
	proof["renderer_toggle_bloom_enabled_absent_setup"] = enabled_absent.get("ops") == [["setup_bloom"]] and is_same(enabled_absent.get("bloom"), fresh)
	var setup_failed: Dictionary = state.source_renderer_toggle_bloom_state(true, false, null, null)
	proof["renderer_toggle_bloom_setup_failure_null"] = setup_failed.get("ops") == [["setup_bloom"]] and setup_failed.get("bloom") == null and setup_failed.get("bloom_present") == false
	var disabled_present: Dictionary = state.source_renderer_toggle_bloom_state(false, true, bloom, fresh)
	proof["renderer_toggle_bloom_disabled_present_disposes"] = disabled_present.get("bloom") == null and disabled_present.get("bloom_present") == false
	var disabled_absent: Dictionary = state.source_renderer_toggle_bloom_state(false, false, null, fresh)
	proof["renderer_toggle_bloom_disabled_absent_noop"] = disabled_absent.get("ops", [1]).is_empty() and disabled_absent.get("bloom") == null
	proof["renderer_toggle_bloom_dispose_op_token"] = disabled_present.get("ops", []).size() == 1 and disabled_present.get("ops", []).front()[0] == "bloom_dispose" and is_same(disabled_present.get("ops", []).front()[1], bloom)
	proof["renderer_toggle_bloom_present_after_flags"] = enabled_present.get("bloom_present") == true and enabled_absent.get("bloom_present") == true and disabled_present.get("bloom_present") == false and disabled_absent.get("bloom_present") == false
	proof["renderer_toggle_bloom_identity_kept"] = is_same(enabled_present.get("bloom"), bloom) and not is_same(enabled_present.get("bloom"), fresh)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererToggleBloomProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
