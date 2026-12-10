extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.compareTo(Map) (N2656):
	# Map.java:235-243:
	# public int compareTo(Map map){
	# int work = -Boolean.compare(workshop, map.workshop);
	# if(work != 0) return work;
	# int type = -Boolean.compare(custom, map.custom);
	# if(type != 0) return type;
	# int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));
	# if(modes != 0) return modes;
	# return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));
	# }
	# Frame: the three Boolean.compare stages on
	# precomputed bools, then the precomputed
	# stripColors-compare int (Java compareTo is
	# magnitude; GD compare_to is sign-only).

	var result: Dictionary = state.source_map_compare_to_state(true, false, false, false, false, false, 0)
	proof["compare_workshop_first"] = result.get("compare") == -1
	proof["compare_custom_second"] = state.source_map_compare_to_state(false, false, true, false, false, false, 0).get("compare") == -1
	proof["compare_pvp_third"] = state.source_map_compare_to_state(false, false, false, false, true, false, 0).get("compare") == 1
	proof["compare_name_magnitude"] = state.source_map_compare_to_state(false, false, false, false, false, false, -42).get("compare") == -42
	proof["compare_equal_is_zero"] = state.source_map_compare_to_state(false, false, false, false, false, false, 0).get("compare") == 0
	proof["compare_is_int"] = typeof(result.get("compare")) == TYPE_INT
	proof["compare_returns_one_key_envelope"] = result.size() == 1 and result.has("compare")
	var again: Dictionary = state.source_map_compare_to_state(true, false, false, false, false, false, 0)
	proof["compare_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
