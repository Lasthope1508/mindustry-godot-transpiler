extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.addCustomBackground(String, Runnable) (N2700): core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var token: Dictionary = {"run": "stars"}
	var existing: Dictionary = {"sky": "old"}
	var r: Dictionary = state.source_renderer_add_custom_background_state(existing, "void", token)
	proof["registered"] = r.get("custom_backgrounds").has("void")
	proof["token_identity"] = is_same(r.get("custom_backgrounds").get("void"), token)
	proof["input_kept"] = not existing.has("void") and existing.size() == 1
	var over: Dictionary = state.source_renderer_add_custom_background_state(existing, "sky", token)
	proof["overwrite_same_name"] = is_same(over.get("custom_backgrounds").get("sky"), token) and over.get("custom_backgrounds").size() == 1
	proof["other_entry_kept"] = r.get("custom_backgrounds").get("sky") == "old"
	proof["null_render_stored"] = state.source_renderer_add_custom_background_state({}, "none", null).get("custom_backgrounds").has("none")
	proof["two_keys"] = r.size() == 2
	proof["name_returned"] = r.get("name") == "void"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererAddCustomBackgroundProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
