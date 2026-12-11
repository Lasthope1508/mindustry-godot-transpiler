extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.addEnvRenderer(int, Runnable) (N2700): core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var token: Dictionary = {"run": "water"}
	var existing: Array = [{"env": 1, "renderer": "old"}]
	var r: Dictionary = state.source_renderer_add_env_renderer_state(existing, 4, token)
	proof["appended"] = r.get("env_renderers").size() == 2
	proof["descriptor_env"] = r.get("env_renderer").get("env") == 4
	proof["descriptor_renderer_identity"] = is_same(r.get("env_renderer").get("renderer"), token)
	proof["input_kept"] = existing.size() == 1
	proof["order_kept"] = r.get("env_renderers")[0].get("env") == 1 and r.get("env_renderers")[1].get("env") == 4
	proof["null_render_stored"] = state.source_renderer_add_env_renderer_state([], 0, null).get("env_renderer").get("renderer") == null
	proof["two_keys"] = r.size() == 2
	proof["descriptor_two_keys"] = r.get("env_renderer").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererAddEnvRendererProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
