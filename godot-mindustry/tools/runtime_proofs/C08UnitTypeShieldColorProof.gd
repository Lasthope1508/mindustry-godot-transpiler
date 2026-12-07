extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.shieldColor(Unit) (N2608):
	# UnitType.shieldColor(Unit)
	# (UnitType.java:1597-1599):
	#     public Color shieldColor(Unit unit){
	#         return shieldColor == null ? unit.team.color : shieldColor;
	#     }
	# A pure branch on precomputed Colors: the
	# shieldColor field when set, else the unit team
	# color. The GD ternary is lazy, so the absent
	# branch never reads the shield color --
	# mirroring how Java only reads the chosen side.
	# TRAP (Color, not String): the result is a
	# real Color (TYPE_COLOR).

	# A present shield color wins.
	proof["shield_color_present_returns_shield_color"] = registry_state.source_unit_type_shield_color_state(true, Color(1, 0, 0), Color(0, 0, 1)).get("shield_color") == Color(1, 0, 0)

	# An absent shield color falls back to the team color.
	proof["shield_color_absent_returns_team_color"] = registry_state.source_unit_type_shield_color_state(false, Color(1, 0, 0), Color(0, 0, 1)).get("shield_color") == Color(0, 0, 1)

	# The absent branch ignores the dummy shield
	# color entirely: even a green dummy yields the
	# blue team color.
	proof["shield_color_absent_ignores_dummy"] = registry_state.source_unit_type_shield_color_state(false, Color(0, 1, 0), Color(0, 0, 1)).get("shield_color") == Color(0, 0, 1)

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_unit_type_shield_color_state(true, Color(1, 0, 0), Color(0, 0, 1))
	proof["shield_color_returns_one_key_envelope"] = result.size() == 1 and result.has("shield_color")

	# The value is a real Color.
	proof["shield_color_returns_color"] = typeof(result.get("shield_color")) == TYPE_COLOR

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_unit_type_shield_color_state(true, Color(1, 0, 0), Color(0, 0, 1))
	proof["shield_color_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_unit_type_shield_color_state(true, Color(1, 0, 0), Color(0, 0, 1))
	proof["shield_color_stateless_across_calls"] = third == result

	# The result carries the shield_color key.
	proof["shield_color_result_has_shield_color_key"] = result.has("shield_color")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeShieldColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
