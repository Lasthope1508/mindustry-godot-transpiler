extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Liquid.init() (N2688, core/src/mindustry/type/Liquid.java)
	var gas: Dictionary = state.source_liquid_init_state(true, 2.0, Color(1, 0, 0, 1), Color(0.75, 0.75, 0.75, 1), null)
	proof["liquid_init_gas_boil_minus_one"] = gas.get("boil_point") == -1.0
	proof["liquid_init_gas_alpha"] = gas.get("color") == Color(1, 0, 0, 0.6)
	proof["liquid_init_gas_color_alias"] = gas.get("gas_color_is_color") == true and gas.get("gas_color") == Color(1, 0, 0, 0.6)
	proof["liquid_init_bar_created"] = gas.get("bar_color") == Color(1, 0, 0, 1)
	var kept: Dictionary = state.source_liquid_init_state(true, 2.0, Color(1, 0, 0, 1), Color(0, 1, 0, 1), Color(0, 0, 1, 0.5))
	proof["liquid_init_bar_kept"] = kept.get("bar_color") == Color(0, 0, 1, 0.5)
	var plain: Dictionary = state.source_liquid_init_state(false, 2.0, Color(1, 0, 0, 1), Color(0, 1, 0, 1), Color(0, 0, 1, 1))
	proof["liquid_init_non_gas_unchanged"] = plain.get("boil_point") == 2.0 and plain.get("color") == Color(1, 0, 0, 1) and plain.get("gas_color") == Color(0, 1, 0, 1) and plain.get("gas_color_is_color") == false
	proof["liquid_init_non_gas_bar_null"] = state.source_liquid_init_state(false, 2.0, Color(1, 0, 0, 1), Color(0, 1, 0, 1), null).get("bar_color") == null
	proof["liquid_init_result_keys"] = gas.size() == 5 and gas.has("gas_color_is_color")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
