extends Node

const state := preload("res://src/game/SourceWavesState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_waves_generate_full_state(0.5, 12345, 67890, false, false, false)
	var g0: Dictionary = r0.get("spawns")[0]
	var g1: Dictionary = r0.get("spawns")[1]
	var zero_amount: int = 0
	for grp in r0.get("spawns"):
		if grp.get("unitAmount") == 0:
			zero_amount += 1
	proof["base_seed_exact"] = r0.get("spawns").size() == 98 and r0.get("rand_calls") == 382 and r0.get("seed0") == 925054518197159268 and r0.get("seed1") == 537388781995960708 and g0.get("type") == "dagger" and g0.get("begin") == -2 and g0.get("end") == 10 and g0.get("unitAmount") == 1 and g0.get("max") == 13 and is_equal_approx(float(g0.get("unitScaling")), 2.5539021492004395) and g0.get("shieldScaling") == 35.0 and g1.get("begin") == 9 and g1.get("end") == 17 and g1.get("spacing") == 4 and g1.get("unitAmount") == 3 and zero_amount == 18 and r0.get("species").size() == 4 and r0.get("species")[3] == ["flare", "horizon", "zenith", "quad", "quad"]
	var r1 := state.source_waves_generate_full_state(0.5, 12345, 67890, false, true, false)
	proof["air_only_flare_species"] = r1.get("species") == [["flare", "horizon", "zenith", "quad", "quad"]] and r1.get("spawns").size() == 98 and r1.get("spawns")[0].get("type") == "flare" and r1.get("spawns")[-1].get("type") == "quad" and r1.get("rand_calls") == 382 and r1.get("seed0") == r0.get("seed0")
	var r2 := state.source_waves_generate_full_state(0.5, 12345, 67890, false, false, true)
	proof["naval_species_rows"] = r2.get("species").size() == 3 and r2.get("species")[0][0] == "risso" and r2.get("species")[1][0] == "retusa" and r2.get("species")[2][0] == "flare" and r2.get("spawns").size() == 98 and r2.get("rand_calls") == 382
	var r3 := state.source_waves_generate_full_state(0.5, 12345, 67890, true, false, false)
	var megas: int = 0
	for grp in r3.get("spawns"):
		if grp.get("type") == "mega":
			megas += 1
	proof["attack_mega_groups"] = r3.get("spawns").size() == 101 and megas == 3 and r3.get("rand_calls") == 386 and r3.get("seed0") == 4057301919674814913 and r3.get("seed1") == 7512565952108557943 and r3.get("spawns")[-1].get("type") == "mega" and r3.get("spawns")[-1].get("begin") == 1 and r3.get("spawns")[-1].get("end") == 1 and r3.get("spawns")[-1].get("unitScaling") == 2147483648.0 and r3.get("spawns")[0].get("type") == "dagger"
	var r4 := state.source_waves_generate_full_state(1.0, 999, 424242, true, false, false)
	var boss_types: Array = []
	for grp in r4.get("spawns"):
		if grp.get("effect") == "boss":
			boss_types.append(grp.get("type"))
	proof["high_difficulty_boss_tier4_shift"] = r4.get("spawns").size() == 136 and r4.get("shift") == 9 and r4.get("boss_wave") == 26 and r4.get("boss_spacing") == 19 and r4.get("rand_calls") == 539 and r4.get("seed0") == 397751754218857367 and r4.get("seed1") == -2566059961516529114 and boss_types == ["toxopid", "reign", "reign", "quad"] and r4.get("spawns")[0].get("begin") == -9
	var r5 := state.source_waves_generate_full_state(0.0, 7, 13, false, false, false)
	proof["low_difficulty_no_shift"] = r5.get("spawns").size() == 64 and r5.get("shift") == 0 and r5.get("rand_calls") == 245 and r5.get("seed0") == -3121324698747656668 and r5.get("seed1") == 322208224218145444 and r5.get("spawns")[0].get("type") == "nova" and r5.get("spawns")[0].get("begin") == 0 and r5.get("spawns")[0].get("end") == 20 and is_equal_approx(float(r5.get("spawns")[0].get("unitScaling")), 2.5002479553222656) and r5.get("spawns")[-1].get("end") == 2147483647
	var r6 := state.source_waves_generate_full_state(0.8, -1, -2, false, true, true)
	proof["air_and_naval_negative_seeds"] = r6.get("spawns").size() == 122 and r6.get("species").size() == 1 and r6.get("species")[0][0] == "flare" and r6.get("shift") == 6 and r6.get("rand_calls") == 486 and r6.get("seed0") == 7760898635237439223 and r6.get("seed1") == -6189525286666048496 and r6.get("spawns")[-1].get("type") == "eclipse" and r6.get("spawns")[-1].get("end") == 2147483641
	var r7 := state.source_waves_generate_full_state(0.5, 12345, 67890, false, false, false)
	var r8 := state.source_waves_generate_full_state(0.5, 12346, 67890, false, false, false)
	proof["determinism_and_state"] = r7.get("spawns").size() == r0.get("spawns").size() and r7.get("seed0") == r0.get("seed0") and r7.get("seed1") == r0.get("seed1") and r7.get("spawns")[10].get("type") == r0.get("spawns")[10].get("type") and r8.get("seed0") != r0.get("seed0")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WAVES_GENERATE_FULL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
