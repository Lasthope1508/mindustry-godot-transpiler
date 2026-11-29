extends Node

const build_turret_state := preload("res://src/game/SourceBuildTurretBuildState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BuildTurret.setStats() (N2501):
	# BuildTurret.setStats() (BuildTurret.java:81-85):
	#     super.setStats();
	#
	#     stats.addPercent(Stat.buildSpeed, buildSpeed);
	# on `public class BuildTurret extends BaseTurret{`
	# (BuildTurret.java:27) -- a BLOCK method, standing
	# after afterPatch (:72-78, N2500) and before the
	# inner class BuildTurretBuild (:92).
	# TRAP: the super.setStats() leg is Block.setStats
	# (N1696) -- already ported, so this slice adds
	# ONLY the one addPercent row; no super row is
	# re-ported here. TRAP: `buildSpeed` is the
	# BuildTurret block field (:33, 1f; build-tower def
	# 1.5f, Blocks.java:2003) -- NOT Rules.buildSpeed
	# (N2472) and NOT unitBuildSpeed (N2464). TRAP:
	# Stats.addPercent renders `(int)(value * 100)` with
	# StatUnit.percent (Stats.java:37-39) -- the row
	# stores the RAW build_speed; the percent conversion
	# happens at display time. TRAP: setStats is
	# stat-display, NOT tick state (N2309/N2224) -- no
	# driver tick line; frame carries no live keys for
	# this block-level stat read.

	var frame: Dictionary = {}

	# The row names the stat and its kind: Stat.buildSpeed
	# (Stat.java:30, `buildSpeed = new Stat("buildSpeed"),`)
	# rendered as a percent row.
	var row: Dictionary = build_turret_state.source_build_turret_set_stats_state(frame, 1.5).get("stat_row")
	proof["stat_row_is_build_speed_percent"] = row.get("stat") == "Stat.buildSpeed" and row.get("kind") == "percent"

	# TRAP: the value comes from the BuildTurret block
	# field input (2.25) -- not the field default 1f,
	# not a rules multiplier.
	proof["value_comes_from_block_field"] = build_turret_state.source_build_turret_set_stats_state(frame, 2.25).get("stat_row").get("value") == 2.25

	# The build-tower def value (Blocks.java:2003,
	# `buildSpeed = 1.5f;`) passes through whole.
	proof["def_build_speed_1_5"] = build_turret_state.source_build_turret_set_stats_state(frame, 1.5).get("stat_row").get("value") == 1.5

	# Stats.addPercent renders (int)(value * 100) with
	# StatUnit.percent (Stats.java:37-39) -- 1.5 displays
	# as 150%; the row itself keeps the raw value.
	proof["display_percent_is_int_value_times_100"] = int(build_turret_state.source_build_turret_set_stats_state(frame, 1.5).get("stat_row").get("value") * 100.0) == 150

	# TRAP: no clamp, no floor -- a zero build speed
	# passes through as 0.0, not a default.
	proof["zero_build_speed_passes_through"] = build_turret_state.source_build_turret_set_stats_state(frame, 0.0).get("stat_row").get("value") == 0.0

	# TRAP: no clamp -- a negative build speed passes
	# through whole, like N2482's unclamped warmup.
	proof["negative_build_speed_passes_through"] = build_turret_state.source_build_turret_set_stats_state(frame, -0.5).get("stat_row").get("value") == -0.5

	# The result has exactly one key.
	proof["returns_only_one_key"] = build_turret_state.source_build_turret_set_stats_state(frame, 1.5).size() == 1

	# The frame carries no live keys for this block-level
	# stat read -- the same row comes back whatever frame
	# is passed (empty, or junk keys).
	var junk_frame: Dictionary = {"power_status": 0.0, "enabled": false, "plans_count": 3}
	proof["frame_carries_no_live_keys"] = build_turret_state.source_build_turret_set_stats_state(junk_frame, 1.5).get("stat_row") == row

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07BuildTurretSetStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
