extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readStatus(Reads) (N2653):
	# TypeIO.java:944-964:
	# public static StatusEntry readStatus(Reads read){
	# short id = read.s();
	# float time = read.f();
	# StatusEntry result = new StatusEntry().set(content.getByID(ContentType.status, id), time);
	# if(result.effect.dynamic){
	# int flags = read.ub();
	# if((flags & (1 << 0)) != 0) result.damageMultiplier = read.f();
	# if((flags & (1 << 1)) != 0) result.healthMultiplier = read.f();
	# if((flags & (1 << 2)) != 0) result.speedMultiplier = read.f();
	# if((flags & (1 << 3)) != 0) result.reloadMultiplier = read.f();
	# if((flags & (1 << 4)) != 0) result.buildSpeedMultiplier = read.f();
	# if((flags & (1 << 5)) != 0) result.dragMultiplier = read.f();
	# if((flags & (1 << 6)) != 0) result.armorOverride = read.f();
	# }
	# return result;
	# }
	# Frame: the GD function receives the
	# resolved status name (the A1 readContent
	# callee), the time, the dynamic flag, the
	# flags byte, and the seven multiplier
	# values in flag order, all precomputed.
	# GD applies a multiplier only when the
	# effect is dynamic AND its flag bit is
	# set; otherwise the StatusEntry default
	# (1.0, armor -1.0).

	# Non-dynamic: flags all set but ignored.
	var result: Dictionary = state.source_type_io_read_status_state("burning", 5.0, false, 127, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 3.0)
	proof["status_effect_is_name"] = result.get("effect") == "burning"
	proof["status_time_is_time"] = result.get("time") == 5.0
	proof["status_non_dynamic_defaults"] = result.get("damage_multiplier") == 1.0 and result.get("health_multiplier") == 1.0 and result.get("speed_multiplier") == 1.0 and result.get("reload_multiplier") == 1.0 and result.get("build_speed_multiplier") == 1.0 and result.get("drag_multiplier") == 1.0 and result.get("armor_override") == -1.0
	# Dynamic, only flag bit 0 set: only damage applies.
	var dyn: Dictionary = state.source_type_io_read_status_state("freezing", 2.0, true, 1, 2.5, 9.0, 9.0, 9.0, 9.0, 9.0, 9.0)
	proof["status_dynamic_flag_applies"] = dyn.get("damage_multiplier") == 2.5 and dyn.get("health_multiplier") == 1.0 and dyn.get("armor_override") == -1.0
	# Dynamic, no flags set: all defaults.
	var dyn0: Dictionary = state.source_type_io_read_status_state("freezing", 2.0, true, 0, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 3.0)
	proof["status_dynamic_flag_absent_defaults"] = dyn0.get("damage_multiplier") == 1.0 and dyn0.get("drag_multiplier") == 1.0 and dyn0.get("armor_override") == -1.0
	proof["status_returns_nine_key_envelope"] = result.size() == 9 and result.has("effect") and result.has("time") and result.has("damage_multiplier") and result.has("health_multiplier") and result.has("speed_multiplier") and result.has("reload_multiplier") and result.has("build_speed_multiplier") and result.has("drag_multiplier") and result.has("armor_override")
	var again: Dictionary = state.source_type_io_read_status_state("burning", 5.0, false, 127, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 3.0)
	proof["status_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_status_state("burning", 5.0, false, 127, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 3.0)
	proof["status_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStatusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
