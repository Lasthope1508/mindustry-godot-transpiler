extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.setStats() (N2686, core/src/mindustry/type/StatusEffect.java:98-135)
	var defaults: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_defaults_empty"] = defaults.is_empty()
	var mults: Array = state.source_status_effect_set_stats_state(1.5, 1.0, 0.5, 1.0, 2.0, 0.0, 0.0, 0.0, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_mult_modifiers"] = mults == [["mult_modifier", "Stat.damageMultiplier", 1.5], ["mult_modifier", "Stat.speedMultiplier", 0.5], ["mult_modifier", "Stat.buildSpeedMultiplier", 2.0]]
	var dmg: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.25, 0.0, 0.0, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_damage_per_second"] = dmg == [["add", "Stat.damage", 15.0, "StatUnit.perSecond"]]
	var heal: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, -0.5, 0.0, 0.0, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_healing_negative_damage"] = heal == [["add", "Stat.healing", 30.0, "StatUnit.perSecond"]]
	var interval: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 30.0, 2.5, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	var interval_off: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 2.5, [], false, null, 0.0, [], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_interval_rows"] = interval == [["add", "Stat.damage", 2.5], ["add", "Stat.frequency", 2.0, "StatUnit.perSecond"]] and interval_off.is_empty()
	var lists: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, ["Eburning", "Emelting"], false, null, 0.0, ["Ewet"], 0.0, "Damage").get("stats")
	proof["status_effect_set_stats_opposites_affinities"] = lists == [["add", "Stat.opposites", "Eburning"], ["add", "Stat.opposites", "Emelting"], ["add", "Stat.affinities", "Ewet"]]
	var reactive: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, [], true, "Efreezing", 12.9, ["Ewet"], 5.0, "Damage").get("stats")
	proof["status_effect_set_stats_reactive_suppresses_affinities"] = reactive == [["add", "Stat.reactive", "Efreezing / [accent]12[lightgray] Damage"]]
	var transition: Array = state.source_status_effect_set_stats_state(1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, [], true, null, 0.0, ["Ewet"], -3.7, "Damage").get("stats")
	proof["status_effect_set_stats_affinity_transition_row"] = transition == [["add", "Stat.affinities", "Ewet"], ["add", "Stat.affinities", "/ [accent]-3 Damage"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectSetStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
