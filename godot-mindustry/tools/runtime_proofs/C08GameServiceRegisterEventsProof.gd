extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _blocks() -> Array:
	return [
		{"name": "conveyor", "category": "distribution", "on_serpulo": true, "on_erekir": false, "vanilla": true, "visibility": "shown", "synthetic": true, "core_block": false},
		{"name": "duct", "category": "distribution", "on_serpulo": false, "on_erekir": true, "vanilla": true, "visibility": "shown", "synthetic": true, "core_block": false},
		{"name": "core-shard", "category": "effect", "on_serpulo": true, "on_erekir": true, "vanilla": true, "visibility": "shown", "synthetic": true, "core_block": true},
		{"name": "hidden-thing", "category": "distribution", "on_serpulo": true, "on_erekir": true, "vanilla": true, "visibility": "hidden", "synthetic": true, "core_block": false},
		{"name": "mod-thing", "category": "distribution", "on_serpulo": true, "on_erekir": true, "vanilla": false, "visibility": "shown", "synthetic": true, "core_block": false},
		{"name": "wall", "category": "defense", "on_serpulo": true, "on_erekir": false, "vanilla": true, "visibility": "shown", "synthetic": true, "core_block": false},
	]


func _ready() -> void:
	var proof: Dictionary = {}
	var ctx := {"blocks": _blocks(), "units_built_setting": ["dagger"], "blocks_built_setting": ["conveyor", "duct", "wall"],
		"thorium_unlocked": true, "titanium_unlocked": false, "origin_captured": true, "planetary_terminal_captured": false,
		"mods_present": true, "mods_count": 2, "bundle_ok": "rr", "router_emoji": "r",
		"serpulo_sectors": [{"captured": true}, {"captured": true}],
		"router_unlocked": true, "any_locked": false, "micro_unlocked": true, "events": []}
	var r := state.source_game_service_register_events_state(ctx)
	proof["filters_and_t5"] = r.get("all_transport_serpulo") == ["conveyor"] and r.get("all_transport_erekir") == ["duct"] and r.get("all_serpulo_blocks") == ["conveyor", "wall"] and r.get("all_erekir_blocks") == ["duct"] and r.get("t5s") == ["omura", "reign", "toxopid", "eclipse", "oct", "corvus"]
	proof["immediate_completed_order"] = r.get("completed") == ["allBlocksErekir", "allBlocksSerpulo", "obtainThorium", "completeErekir", "installMod", "routerLanguage", "captureAllSectors", "researchRouter", "researchAll", "researchLogic"] and r.get("ops").has(["timer_schedule", "check_update", 2.0, 2.0])
	var regs: Array = r.get("registrations")
	proof["registrations_order_count"] = regs.size() == 52 and regs[0] == ["run", "openConsole", "openConsole"] and regs[2] == ["on", "UnitDestroyEvent", "unit_destroy"] and regs[regs.size() - 1] == ["on", "ClientChatEvent", "client_chat"] and r.get("check_unlocks_index") == 47
	# mods null short-circuits the size leg; bundle mismatch and an uncaptured sector drop their legs.
	var ctx2 := ctx.duplicate(true)
	ctx2["mods_present"] = false
	ctx2["mods_count"] = 5
	ctx2["bundle_ok"] = "ok"
	ctx2["serpulo_sectors"] = [{"captured": true}, {"captured": false}]
	ctx2["blocks_built_setting"] = []
	var r2 := state.source_game_service_register_events_state(ctx2)
	proof["immediate_short_circuits"] = not r2.get("completed").has("installMod") and not r2.get("completed").has("routerLanguage") and not r2.get("completed").has("captureAllSectors") and not r2.get("completed").has("allBlocksSerpulo") and r2.get("mods_size_evaluated") == false
	var ev_ctx := ctx.duplicate(true)
	ev_ctx["events"] = [
		{"kind": "open_console"},
		{"kind": "unit_command_attack", "campaign": false},
		{"kind": "unit_destroy", "campaign": true, "enemy": true, "boss": true},
		{"kind": "unit_destroy", "campaign": true, "enemy": false, "boss": true},
		{"kind": "trigger", "trigger": "impactPower", "achievement": "powerupImpactReactor", "campaign": true},
		{"kind": "trigger", "trigger": "shock", "achievement": "shockWetEnemy", "campaign": false},
		{"kind": "open_wiki"},
	]
	var ev := state.source_game_service_register_events_state(ev_ctx)
	proof["event_handlers_campaign_gates"] = ev.get("event_completed") == ["openConsole", "powerupImpactReactor", "openWiki"] and ev.get("stat_ops") == [["unitsDestroyed", "add", 1], ["bossesDefeated", "add", 1]]
	var bb_ctx := ctx.duplicate(true)
	bb_ctx["blocks_built_setting"] = ["meltdown", "spectre"]
	bb_ctx["events"] = [{"kind": "block_build_end", "campaign": true, "unit_present": true, "unit_default_team": true, "breaking": false,
		"block": "foreshadow", "planet": "serpulo", "transport_counts": {"conveyor": 1},
		"circle_achieved": true}]
	var bb := state.source_game_service_register_events_state(bb_ctx)
	proof["block_build_end_chain"] = bb.get("event_completed").has("allTransportOneMap") and bb.get("event_completed").has("buildMeltdownSpectre") and bb.get("stat_ops").has(["blocksBuilt", "add", 1]) and bb.get("save_ops") == 1 and bb.get("blocks_built").has("foreshadow")
	var sc_ctx := ctx.duplicate(true)
	sc_ctx["events"] = [{"kind": "sector_capture", "being_played": false, "net_client": false, "wave": 3, "attack_mode": true,
		"buildings_destroyed": 0, "planet": "serpulo", "preset_present": true, "preset_last": true,
		"planet_sectors": [{"has_base": true}, {"has_base": true}]}]
	var sc := state.source_game_service_register_events_state(sc_ctx)
	proof["sector_capture_legs"] = sc.get("event_completed") == ["captureBackground", "captureAllSectors", "completeSerpulo"] and sc.get("stat_ops") == [["attacksWon", "add", 1], ["sectorsControlled", "set", 2]]
	var st_ctx := ctx.duplicate(true)
	st_ctx["events"] = [
		{"kind": "turn_production", "sectors": [{"has_base": true, "means": [1.5, -2.0, 0.0]}, {"has_base": false, "means": [100.0]}]},
		{"kind": "wave", "campaign": true, "wave": 10, "buildings_built": 0},
		{"kind": "launch_item_stat", "amount": 42},
		{"kind": "unit_create_built", "campaign": true, "unit_default_team": true, "type": "reign", "unit_types_built_count": 7},
	]
	var st := state.source_game_service_register_events_state(st_ctx)
	proof["stat_ops_and_saves"] = st.get("stat_ops") == [["maxProduction", "max", 90], ["maxWavesSurvived", "max", 10], ["itemsLaunched", "add", 42], ["unitTypesBuilt", "max", 7]] and st.get("event_completed") == ["survive10WavesNoBlocks", "buildT5"] and st.get("save_ops") == 1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceRegisterEventsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
