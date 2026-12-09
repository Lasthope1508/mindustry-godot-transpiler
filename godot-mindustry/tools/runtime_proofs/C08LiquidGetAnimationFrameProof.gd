extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# Liquid.getAnimationFrame() (N2645):
# Liquid.getAnimationFrame() (Liquid.java:106-107):
#     public int getAnimationFrame(){
#         return (int)(Time.time / (gas ? animationScaleGas : animationScaleLiquid) * animationFrames + id*5) % animationFrames;
#     }
# Frame: Time.time arrives precomputed (pure arithmetic on the given time --
# GD never reads a live clock); (int) truncates toward zero BEFORE the %
# (Java and GD int() agree, and int % int keeps the dividend sign on both
# sides); no clamping, so a negative time can yield a negative frame.

	proof['animation_frame_value'] = registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0).get("frame") == 25 and registry_state.source_liquid_get_animation_frame_state(230.0, false, 190.0, 230.0, 50, 0).get("frame") == 0
	proof['animation_frame_is_int'] = typeof(registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0).get("frame")) == TYPE_INT
	proof['animation_frame_idempotent'] = registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0) == registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0)
	proof['animation_frame_returns_int'] = typeof(registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0).get("frame")) == TYPE_INT
	proof['animation_frame_result_has_key'] = registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0).has("frame")
	proof['animation_frame_result_size_one'] = registry_state.source_liquid_get_animation_frame_state(115.0, false, 190.0, 230.0, 50, 0).size() == 1
	proof['animation_frame_gas'] = registry_state.source_liquid_get_animation_frame_state(95.0, true, 190.0, 230.0, 50, 0).get("frame") == 25
	proof['animation_frame_id_offset'] = registry_state.source_liquid_get_animation_frame_state(0.0, false, 190.0, 230.0, 50, 1).get("frame") == 5 and registry_state.source_liquid_get_animation_frame_state(-90.0, false, 190.0, 230.0, 50, 0).get("frame") == -19

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidGetAnimationFrameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
