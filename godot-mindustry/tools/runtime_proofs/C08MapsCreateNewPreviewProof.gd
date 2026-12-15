extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_maps_create_new_preview_state("a", "prev/a", false, "", false, false)
	proof["generate_then_texture"] = ok.get("ops")[0] == ["generate_preview", "a"] and ok.get("ops")[1] == ["texture_new", "a"] and ok.get("texture_set") == true
	proof["submit_async_ops"] = ok.get("ops")[2] == ["submit_preview_write", "a"] and ok.get("async_ops") == [["write_png", "prev/a"], ["write_cache", "a"], ["pix_dispose"]]
	proof["write_png_before_cache"] = ok.get("async_ops").find(["write_png", "prev/a"]) < ok.get("async_ops").find(["write_cache", "a"])
	proof["dispose_finally"] = ok.get("disposed") == true and ok.get("async_ops")[ok.get("async_ops").size() - 1] == ["pix_dispose"]
	var pngfail: Dictionary = state.source_maps_create_new_preview_state("a", "prev/a", false, "", true, false)
	proof["png_throw_skips_cache"] = pngfail.get("async_ops") == [["write_png", "prev/a"], ["print_stack_trace"], ["pix_dispose"]]
	var cachefail: Dictionary = state.source_maps_create_new_preview_state("a", "prev/a", false, "", false, true)
	proof["cache_throw_disposes"] = cachefail.get("async_ops") == [["write_png", "prev/a"], ["write_cache", "a"], ["print_stack_trace"], ["pix_dispose"]] and cachefail.get("disposed") == true
	var genfail: Dictionary = state.source_maps_create_new_preview_state("a", "prev/a", true, "generr", false, false)
	proof["generate_fail_callback"] = genfail.get("failed_called") == true and genfail.get("texture_set") == false and ["failed_get", "generr"] in genfail.get("ops")
	proof["fail_log_verbatim"] = genfail.get("ops")[genfail.get("ops").size() - 1] == ["log_err", "Failed to generate preview!", "generr"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsCreateNewPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
