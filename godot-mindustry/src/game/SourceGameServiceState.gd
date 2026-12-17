extends RefCounted
class_name SourceGameServiceState

# GameService family (N2610, batch C8-26 SLOT-A5 --
# Tier A singles, the last slice of the batch;
# N2628, batch C8-30 SLOT-A10, adds the base
# isAchieved/getStat/campaign accessors plus
# the SStat.get() delegate).
# Only the pure accessors are ported here: the
# base GameService.enabled() constant and the
# N2628 base defaults. All inputs are
# precomputed frame values -- no live service
# object is read.

# GameService.init() (N2739, GameService.java:42-48):
# already loaded clients register events now;
# otherwise registration defers to the
# ClientLoadEvent listener. Descriptor only --
# registerEvents itself stays unported.
static func source_game_service_init_state(client_loaded: bool) -> Dictionary:
	if client_loaded:
		return {"client_loaded": true, "registered_now": true, "waits_for_client_load": false, "calls": [["register_events"]]}
	return {"client_loaded": false, "registered_now": false, "waits_for_client_load": true, "calls": [["events_on", "ClientLoadEvent", "register_events"]]}

# GameService.enabled() (GameService.java:50-52):
#     public boolean enabled(){
#         return false;
#     }
# The base service is never enabled; the Steam
# subclass overrides enabled() with its own
# value. The GD function takes no input and
# returns the constant false in a one-key
# envelope.
static func source_game_service_enabled_state() -> Dictionary:
	return {"enabled": false}

# GameService.completeAchievement(String) (N2756,
# GameService.java:54-56): empty base body -- the
# Steam subclass overrides it. Name identity
# passthrough, ops empty. After enabled (50) in
# Java order.
static func source_game_service_complete_achievement_state(name: Variant) -> Dictionary:
	return {"name": name, "ops": []}

# GameService.clearAchievement(String) (N2756,
# GameService.java:58-60): empty base body. Name
# identity passthrough, ops empty. After
# completeAchievement (54) in Java order.
static func source_game_service_clear_achievement_state(name: Variant) -> Dictionary:
	return {"name": name, "ops": []}

# GameService.isAchieved(String) (N2628, GameService.java:62-63):
#     public boolean isAchieved(String name){
#         return false;
#     }
# The base default: no achievement is ever
# achieved by the base service; the Steam
# subclass overrides isAchieved with its own
# value. Zero-param constant -- the name is
# irrelevant to the base body (the
# N2583/N2602 trivial-default precedent).
# The body literal `return false;` is generic
# (quoted by ~90 slices) and does not decide
# a twin; the decl+return pair decides (the
# N2493 precedent). After enabled (50) in
# Java order.
static func source_game_service_is_achieved_state() -> Dictionary:
	return {"is_achieved": false}

# GameService.getStat(String, int) (N2628, GameService.java:66-67):
#     public int getStat(String name, int def){
#         return def;
#     }
# The base default: return the default value
# unchanged. The frame carries the default
# precomputed. After isAchieved (62) in Java
# order.
static func source_game_service_get_stat_state(def: int) -> Dictionary:
	return {"stat": def}

# GameService.setStat(String, int) (N2756,
# GameService.java:70-72): empty base body. Name
# identity + amount passthrough, ops empty. After
# getStat (66) in Java order.
static func source_game_service_set_stat_state(name: Variant, amount: int) -> Dictionary:
	return {"name": name, "amount": amount, "ops": []}

# GameService.storeStats() (N2756,
# GameService.java:74-76): empty base body,
# zero-param. Ops empty, fresh Array per call.
# After setStat (70) in Java order.
static func source_game_service_store_stats_state() -> Dictionary:
	return {"ops": []}

# GameService.checkAllBlocks(Achievement, Block[])
# (N2739, GameService.java:78-82): complete() fires
# only when every block name is in the built set
# (an empty block list completes vacuously).
# missing keeps blocks order; scanned pins the
# contains short-circuit at the first missing block.
# The complete leg delegates to the sibling
# Achievement.complete() port.
static func source_game_service_check_all_blocks_state(achievement_name: String, completed: bool, service_achieved: bool, blocks: Array, blocks_built: Array, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var missing: Array = []
	var scanned: int = blocks.size()
	for i in blocks.size():
		if not blocks_built.has(blocks[i]):
			if missing.is_empty():
				scanned = i + 1
			missing.append(blocks[i])
	if missing.is_empty():
		var done: Dictionary = source_achievement_complete_state(achievement_name, completed, service_achieved, ui_present, consolefrag_present, console_shown, username)
		return {"achievement": achievement_name, "all_built": true, "missing": missing, "scanned": scanned, "complete_called": true, "completed": done["completed"], "blocked_by_console": done["blocked_by_console"], "throws": done["throws"], "calls": done["calls"]}
	return {"achievement": achievement_name, "all_built": false, "missing": missing, "scanned": scanned, "complete_called": false, "completed": completed, "blocked_by_console": false, "throws": false, "calls": []}

# GameService.registerEvents() (GameService.java:84-552,
# N2840, SLOT-C9 part 1): event descriptor frame
# confirmed by main thread at numbering N2840; C9 is
# split one method per slice, DataImagePacker.pack
# waits for its own slice. Block/content/settings
# inputs are descriptors; immediate completions land
# in Java order, registrations list every listener in
# Java order, and context events are evaluated through
# their handler legs in the order supplied. The
# built sets evolve across events like the Java fields.
static func source_game_service_register_events_state(context: Dictionary) -> Dictionary:
	var all_transport_serpulo: Array = []
	var all_transport_erekir: Array = []
	var all_serpulo_blocks: Array = []
	var all_erekir_blocks: Array = []
	for block in context.get("blocks", []):
		var shown: bool = block.get("visibility", "") == "shown"
		if block.get("category", "") == "distribution" and block.get("vanilla", false) and shown:
			if block.get("on_serpulo", false):
				all_transport_serpulo.append(block.get("name", ""))
			if block.get("on_erekir", false):
				all_transport_erekir.append(block.get("name", ""))
		if block.get("synthetic", false) and block.get("vanilla", false) and not block.get("core_block", false) and shown:
			if block.get("on_serpulo", false):
				all_serpulo_blocks.append(block.get("name", ""))
			if block.get("on_erekir", false):
				all_erekir_blocks.append(block.get("name", ""))
	var units_built: Array = context.get("units_built_setting", []).duplicate()
	var blocks_built: Array = context.get("blocks_built_setting", []).duplicate()
	var t5s: Array = ["omura", "reign", "toxopid", "eclipse", "oct", "corvus"]
	var completed: Array = []
	var ops: Array = []
	ops.append(["check_all_blocks", "allBlocksErekir", all_erekir_blocks.duplicate()])
	if all_erekir_blocks.all(func(n): return blocks_built.has(n)):
		completed.append("allBlocksErekir")
	ops.append(["check_all_blocks", "allBlocksSerpulo", all_serpulo_blocks.duplicate()])
	if all_serpulo_blocks.all(func(n): return blocks_built.has(n)):
		completed.append("allBlocksSerpulo")
	ops.append(["timer_schedule", "check_update", 2.0, 2.0])
	if context.get("thorium_unlocked", false):
		completed.append("obtainThorium")
	if context.get("titanium_unlocked", false):
		completed.append("obtainTitanium")
	if context.get("origin_captured", false):
		completed.append("completeErekir")
	if context.get("planetary_terminal_captured", false):
		completed.append("completeSerpulo")
	var mods_size_evaluated: bool = context.get("mods_present", false)
	if mods_size_evaluated and context.get("mods_count", 0) > 0:
		completed.append("installMod")
	if context.get("bundle_ok", "") == context.get("router_emoji", "") + context.get("router_emoji", ""):
		completed.append("routerLanguage")
	if context.get("serpulo_sectors", []).all(func(s): return s.get("captured", false)):
		completed.append("captureAllSectors")
	var registrations: Array = [
		["run", "openConsole", "openConsole"], ["run", "unitCommandAttack", "unit_command_attack"],
		["on", "UnitDestroyEvent", "unit_destroy"], ["on", "TurnEvent", "turn_production"],
		["run", "update", "update"], ["run", "unitCommandBoost", "unit_command_boost"],
		["run", "newGame", "new_game"], ["on", "BuildingBulletDestroyEvent", "building_bullet_destroy"],
		["on", "BlockBuildEndEvent", "block_build_end_nucleus"], ["on", "BlockBuildEndEvent", "block_build_end"],
		["on", "TurnEvent", "turn_items"], ["on", "SectorLaunchLoadoutEvent", "sector_launch_loadout"],
		["on", "UnitCreateEvent", "unit_create_built"], ["on", "SaveLoadEvent", "save_load"],
		["on", "UnitControlEvent", "unit_control"], ["on", "SchematicCreateEvent", "schematic_create"],
		["on", "BlockDestroyEvent", "block_destroy"], ["on", "MapMakeEvent", "map_make"],
		["on", "MapPublishEvent", "map_publish"], ["on", "UnlockEvent", "unlock"],
		["run", "openWiki", "openWiki"], ["run", "importMod", "installMod"],
		["run", "exclusionDeath", "dieExclusion"], ["on", "UnitDrownEvent", "unit_drown"],
		["trigger", "impactPower", "powerupImpactReactor"], ["trigger", "flameAmmo", "useFlameAmmo"],
		["trigger", "turretCool", "coolTurret"], ["trigger", "suicideBomb", "suicideBomb"],
		["trigger", "blastGenerator", "blastGenerator"], ["trigger", "forceProjectorBreak", "breakForceProjector"],
		["trigger", "neoplasmReact", "neoplasmWater"], ["trigger", "shockwaveTowerUse", "shockwaveTowerUse"],
		["run", "enablePixelation", "enablePixelation"], ["run", "thoriumReactorOverheat", "thorium_overheat"],
		["on", "GeneratorPressureExplodeEvent", "generator_pressure"],
		["trigger", "shock", "shockWetEnemy"], ["trigger", "blastFreeze", "blastFrozenUnit"],
		["on", "UnitBulletDestroyEvent", "unit_bullet_destroy"], ["on", "LaunchItemEvent", "launch_item_pad"],
		["on", "PickupEvent", "pickup"], ["on", "UnitCreateEvent", "unit_create_stat"],
		["on", "SectorLaunchEvent", "sector_launch"], ["on", "LaunchItemEvent", "launch_item_stat"],
		["on", "WaveEvent", "wave"], ["on", "PlayerJoin", "player_join"],
		["on", "ResearchEvent", "check_unlocks"], ["on", "UnlockEvent", "check_unlocks"],
		["on", "WinEvent", "win"], ["on", "ClientPreConnectEvent", "client_pre_connect"],
		["on", "SectorCaptureEvent", "sector_capture"], ["on", "PayloadDropEvent", "payload_drop"],
		["on", "ClientChatEvent", "client_chat"],
	]
	var check_unlocks_index: int = 47
	ops.append(["check_unlocks_run", check_unlocks_index])
	if context.get("router_unlocked", false):
		completed.append("researchRouter")
	if not context.get("any_locked", false):
		completed.append("researchAll")
	if context.get("micro_unlocked", false):
		completed.append("researchLogic")
	var event_completed: Array = []
	var stat_ops: Array = []
	var save_ops: int = 0
	var hover_evaluated: int = 0
	for event in context.get("events", []):
		var kind: String = event.get("kind", "")
		var campaign: bool = event.get("campaign", false)
		match kind:
			"open_console":
				event_completed.append("openConsole")
			"open_wiki":
				event_completed.append("openWiki")
			"import_mod":
				event_completed.append("installMod")
			"exclusion_death":
				event_completed.append("dieExclusion")
			"enable_pixelation":
				event_completed.append("enablePixelation")
			"unit_command_attack":
				if campaign:
					event_completed.append("issueAttackCommand")
			"unit_command_boost":
				if campaign:
					event_completed.append("boostUnit")
			"unit_destroy":
				if campaign and event.get("enemy", false):
					stat_ops.append(["unitsDestroyed", "add", 1])
					if event.get("boss", false):
						stat_ops.append(["bossesDefeated", "add", 1])
			"turn_production":
				var total: float = 0.0
				for sector in event.get("sectors", []):
					if sector.get("has_base", false):
						for mean_value in sector.get("means", []):
							if mean_value > 0:
								total += mean_value * 60.0
				stat_ops.append(["maxProduction", "max", int(floor(total + 0.5))])
			"update":
				if campaign and not event.get("hover_achieved", false) and int(event.get("frame_id", 0)) % 20 == 0:
					hover_evaluated += 1
					for liquid in event.get("elude_floor_liquid", []):
						if liquid:
							event_completed.append("hoverUnitLiquid")
							break
				if campaign and not event.get("player_dead", false) and event.get("can_boost", false) and event.get("elevation", 0.0) >= 0.25:
					event_completed.append("boostUnit")
			"new_game":
				ops.append(["post", "new_game"])
				if campaign and event.get("core_present", false) and event.get("core_items_total", 0) >= 10000:
					event_completed.append("drop10kitems")
			"building_bullet_destroy":
				if campaign and event.get("block", "") == "scatter" and event.get("build_wave_team", false) and event.get("owner_is_unit", false) and event.get("owner_type", "") == "flare" and event.get("owner_player_team", false):
					event_completed.append("destroyScatterFlare")
			"block_build_end_nucleus":
				if campaign and event.get("sector_ground_zero", false) and event.get("block", "") == "core-nucleus":
					event_completed.append("nucleusGroundZero")
			"block_build_end":
				if campaign and event.get("unit_present", false) and event.get("unit_default_team", false) and not event.get("breaking", false):
					stat_ops.append(["blocksBuilt", "add", 1])
					var block_name: String = event.get("block", "")
					if block_name == "router" and event.get("proximity_has_router", false):
						event_completed.append("chainRouters")
					if block_name == "ground-factory":
						event_completed.append("buildGroundFactory")
					if (event.get("attr_crafter", false) and event.get("attrsum", 0.0) > 0.0) or (event.get("solid_pump", false) and event.get("boost", 0.0) > 0.0):
						event_completed.append("boostBuildingFloor")
					if not event.get("all_transport_achieved", false):
						var transports: Array = all_transport_erekir if event.get("planet", "") == "erekir" else all_transport_serpulo
						var counts: Dictionary = event.get("transport_counts", {})
						if transports.all(func(n): return counts.get(n, 0) != 0):
							event_completed.append("allTransportOneMap")
					if block_name == "mend-projector":
						event_completed.append("buildMendProjector")
					if block_name == "overdrive-projector":
						event_completed.append("buildOverdriveProjector")
					if block_name == "water-extractor" and event.get("linked_water", false):
						event_completed.append("buildWexWater")
					if not blocks_built.has(block_name):
						blocks_built.append(block_name)
						var planet_blocks: Array = all_erekir_blocks if event.get("planet", "") == "erekir" else all_serpulo_blocks
						var planet_ach: String = "allBlocksErekir" if event.get("planet", "") == "erekir" else "allBlocksSerpulo"
						ops.append(["check_all_blocks", planet_ach, planet_blocks.duplicate()])
						if planet_blocks.all(func(n): return blocks_built.has(n)):
							event_completed.append(planet_ach)
						if blocks_built.has("meltdown") and blocks_built.has("spectre") and blocks_built.has("foreshadow"):
							event_completed.append("buildMeltdownSpectre")
						save_ops += 1
						ops.append(["save"])
					if not event.get("circle_achieved", false) and event.get("is_conveyor", false):
						var checked: Array = []
						var circled: bool = true
						for step in event.get("circle_steps", []):
							if not checked.has(step.get("pos", -1)):
								checked.append(step.get("pos", -1))
							if step.get("build_null", false):
								circled = false
								break
							if not step.get("next_conveyor", false):
								circled = false
								break
						if circled and event.get("circle_back_at_start", false) and checked.size() == 4:
							event_completed.append("circleConveyor")
				if campaign and event.get("unit_present", false) and event.get("unit_local", false) and event.get("breaking", false):
					if event.get("break_sound", "") == "rockBreak":
						stat_ops.append(["bouldersDeconstructed", "add", 1])
			"turn_items":
				var item_total: int = 0
				for sector in event.get("sectors", []):
					if sector.get("has_base", false):
						item_total += int(sector.get("items_total", 0))
				stat_ops.append(["totalCampaignItems", "max", item_total])
			"sector_launch_loadout":
				if event.get("planet", "") == "serpulo" and not event.get("default_loadout", false):
					event_completed.append("launchCoreSchematic")
			"unit_create_built":
				if campaign and event.get("unit_default_team", false):
					if not units_built.has(event.get("type", "")):
						units_built.append(event.get("type", ""))
						stat_ops.append(["unitTypesBuilt", "max", int(event.get("unit_types_built_count", 0))])
						save_ops += 1
						ops.append(["save"])
					if t5s.has(event.get("type", "")):
						event_completed.append("buildT5")
			"save_load":
				ops.append(["post", "save_load_outer"])
				ops.append(["post", "save_load_inner"])
				if campaign:
					var added: bool = false
					for entry in event.get("unit_types", []):
						if entry.get("count", 0) > 0:
							if t5s.has(entry.get("type", "")):
								event_completed.append("buildT5")
							if not units_built.has(entry.get("type", "")):
								units_built.append(entry.get("type", ""))
								added = true
					if added:
						stat_ops.append(["unitTypesBuilt", "max", int(event.get("unit_types_built_count", 0))])
						save_ops += 1
						ops.append(["save"])
			"unit_control":
				if event.get("block_unit", false) and event.get("tile_block", "") == "router":
					event_completed.append("becomeRouter")
				if event.get("block_unit", false) and event.get("tile_turret_build", false):
					event_completed.append("controlTurret")
			"schematic_create":
				stat_ops.append(["schematicsCreated", "add", 1])
			"block_destroy":
				if campaign and event.get("tile_enemy_team", false):
					stat_ops.append(["blocksDestroyed", "add", 1])
			"map_make":
				stat_ops.append(["mapsMade", "add", 1])
			"map_publish":
				stat_ops.append(["mapsPublished", "add", 1])
			"unlock":
				if event.get("content", "") == "thorium":
					event_completed.append("obtainThorium")
				if event.get("content", "") == "titanium":
					event_completed.append("obtainTitanium")
			"unit_drown":
				if campaign and event.get("unit_is_player", false):
					event_completed.append("drown")
			"trigger":
				if campaign:
					event_completed.append(event.get("achievement", ""))
			"thorium_overheat":
				if campaign:
					stat_ops.append(["reactorsOverheated", "add", 1])
			"generator_pressure":
				if campaign and event.get("block", "") == "neoplasia-reactor":
					event_completed.append("neoplasiaExplosion")
			"unit_bullet_destroy":
				if event.get("is_campaign", false) and event.get("player_present", false) and event.get("bullet_player_team", false):
					if event.get("owner_wall_build", false):
						event_completed.append("killEnemyPhaseWall")
					if event.get("unit_type", "") == "eclipse" and event.get("owner_turret_build", false) and event.get("owner_block", "") == "duo":
						event_completed.append("killEclipseDuo")
					if event.get("bullet_mass_driver", false):
						event_completed.append("killMassDriver")
			"launch_item_pad":
				if campaign:
					event_completed.append("launchItemPad")
			"pickup":
				if event.get("carrier_is_player", false) and campaign and event.get("unit_present", false) and t5s.has(event.get("unit_type", "")):
					event_completed.append("pickupT5")
			"unit_create_stat":
				if campaign and event.get("unit_player_team", false):
					stat_ops.append(["unitsBuilt", "add", 1])
			"sector_launch":
				stat_ops.append(["timesLaunched", "add", 1])
			"launch_item_stat":
				stat_ops.append(["itemsLaunched", "add", int(event.get("amount", 0))])
			"wave":
				if campaign:
					stat_ops.append(["maxWavesSurvived", "max", int(event.get("wave", 0))])
					if event.get("buildings_built", -1) == 0 and event.get("wave", 0) >= 10:
						event_completed.append("survive10WavesNoBlocks")
			"player_join":
				if event.get("net_server", false):
					stat_ops.append(["maxPlayersServer", "max", int(event.get("player_count", 0))])
			"check_unlocks":
				if event.get("router_unlocked", false):
					event_completed.append("researchRouter")
				if not event.get("any_locked", false):
					event_completed.append("researchAll")
				if event.get("micro_unlocked", false):
					event_completed.append("researchLogic")
			"win":
				if event.get("pvp", false):
					stat_ops.append(["pvpsWon", "add", 1])
			"client_pre_connect":
				var address: String = event.get("host_address", "")
				if event.get("host_present", false) and not address.begins_with("steam:") and not address.begins_with("192."):
					event_completed.append("joinCommunityServer")
			"sector_capture":
				if event.get("being_played", false) or event.get("net_client", false):
					if event.get("wave", 99) <= 5 and event.get("attack_mode", false):
						event_completed.append("defeatAttack5Waves")
					if event.get("buildings_destroyed", -1) == 0:
						event_completed.append("captureNoBlocksBroken")
				if event.get("attack_mode", false):
					stat_ops.append(["attacksWon", "add", 1])
				if not event.get("being_played", false) and not event.get("net_client", false):
					event_completed.append("captureBackground")
				var planet_sectors: Array = event.get("planet_sectors", [])
				if event.get("planet", "") == "serpulo" and planet_sectors.all(func(s): return s.get("has_base", false)):
					event_completed.append("captureAllSectors")
				if event.get("planet", "") == "erekir" and event.get("preset_present", false) and event.get("preset_last", false):
					event_completed.append("completeErekir")
				if event.get("planet", "") == "serpulo" and event.get("preset_present", false) and event.get("preset_last", false):
					event_completed.append("completeSerpulo")
				if event.get("planet", "") == "serpulo":
					stat_ops.append(["sectorsControlled", "set", planet_sectors.filter(func(s): return s.get("has_base", false)).size()])
			"payload_drop":
				if campaign and event.get("unit_present", false) and event.get("carrier_default_team", false) and event.get("core_within", false):
					event_completed.append("dropUnitsCoreZone")
			"client_chat":
				if event.get("contains_alpha", false):
					event_completed.append("useAnimdustryEmoji")
	return {"all_transport_serpulo": all_transport_serpulo, "all_transport_erekir": all_transport_erekir, "all_serpulo_blocks": all_serpulo_blocks, "all_erekir_blocks": all_erekir_blocks, "units_built": units_built, "blocks_built": blocks_built, "t5s": t5s, "completed": completed, "ops": ops, "registrations": registrations, "check_unlocks_index": check_unlocks_index, "mods_size_evaluated": mods_size_evaluated, "event_completed": event_completed, "stat_ops": stat_ops, "save_ops": save_ops, "hover_evaluated": hover_evaluated}


# GameService.checkUpdate() (GameService.java:554-580,
# N2839): Frame: entity/settings descriptor confirmed
# by main thread at numbering N2839. Counts, cores and
# power graphs are descriptors with precomputed team /
# planet-item / sample results; achievements complete
# by name in Java order.
static func source_game_service_check_update_state(context: Dictionary) -> Dictionary:
	var completed: Array = []
	var ops: Array = []
	var cores_checked: int = 0
	var graphs_checked: int = 0
	var samples_checked: int = 0
	var balances: Array = []
	if not context.get("campaign", false):
		return {"completed": completed, "ops": ops, "cores_checked": 0, "graphs_checked": 0, "samples_checked": 0, "balances": balances}
	ops.append(["max_unit_active_max", context.get("max_unit_active_count", 0)])
	if context.get("poly_count", 0) >= 10:
		completed.append("active10Polys")
	for core in context.get("cores", []):
		cores_checked += 1
		var has_room: bool = false
		for item in core.get("planet_items", []):
			if core.get("items", {}).get(item, 0) < core.get("item_capacity", 0):
				has_room = true
				break
		if not has_room:
			completed.append("fillCoreAllCampaign")
			break
	for graph in context.get("power_graphs", []):
		graphs_checked += 1
		if graph.get("size", 0) > 1 and graph.get("first_team_is_player", false):
			samples_checked += 1
			if graph.get("has_samples", false):
				var balance: float = graph.get("power_balance", 0.0) * 60.0
				balances.append(balance)
				if balance < -10000.0:
					completed.append("negative10kPower")
				if balance > 100000.0:
					completed.append("positive100kPower")
				if graph.get("battery_stored", 0) > 1000000:
					completed.append("store1milPower")
	return {"completed": completed, "ops": ops, "cores_checked": cores_checked, "graphs_checked": graphs_checked, "samples_checked": samples_checked, "balances": balances}


# GameService.save() (N2739, GameService.java:582-585):
# both built sets persist as settings JSON, units
# before blocks, each tagged with the String class.
# The set descriptors pass through by identity.
static func source_game_service_save_state(units_built: Array, blocks_built: Array) -> Dictionary:
	return {"units_built": units_built, "blocks_built": blocks_built, "calls": [["put_json", "units-built", "String", units_built], ["put_json", "blocks-built", "String", blocks_built]]}

# GameService.trigger(Trigger, Achievement) (N2739,
# GameService.java:587-593): the event handler is
# always registered; its body completes the
# achievement only on the campaign leg, delegating
# to the sibling Achievement.complete() port.
static func source_game_service_trigger_state(trigger: String, achievement_name: String, completed: bool, service_achieved: bool, campaign: bool, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var registration: Array = ["events_run", trigger]
	if campaign:
		var done: Dictionary = source_achievement_complete_state(achievement_name, completed, service_achieved, ui_present, consolefrag_present, console_shown, username)
		return {"trigger": trigger, "achievement": achievement_name, "registered": true, "campaign": true, "complete_called": true, "completed": done["completed"], "blocked_by_console": done["blocked_by_console"], "throws": done["throws"], "registration": registration, "calls": done["calls"]}
	return {"trigger": trigger, "achievement": achievement_name, "registered": true, "campaign": false, "complete_called": false, "completed": completed, "blocked_by_console": false, "throws": false, "registration": registration, "calls": []}

# GameService.campaign() (N2628, GameService.java:595-596):
#     private boolean campaign(){
#         return Vars.state.isCampaign();
#     }
# Private method (the NetServer.invalid private
# precedent of C8-27 A2): a value-frame -- the
# frame carries the campaign flag already read
# (Vars.state.isCampaign(), N2474), and this
# slice does NOT port isCampaign itself. After
# getStat (66) in Java order.
static func source_game_service_campaign_state(is_campaign: bool) -> Dictionary:
	return {"campaign": is_campaign}

# SStat.get() (N2628, SStat.java:29-30):
#     public int get(){
#         return service.getStat(name(), 0);
#     }
# SStat is an enum (SStat.java:5) whose get()
# delegates to GameService.getStat with the
# stat name and default 0. The frame carries
# the already-resolved stat value precomputed
# (the service may be a subclass, so the
# value is resolved outside the frame, as in
# the A10.4 delegate). Home is this file
# because SStat lives in the same service
# package and delegates into GameService;
# no SStat GD function existed before.
static func source_sstat_get_state(stat_value: int) -> Dictionary:
	return {"value": stat_value}

# Achievement.complete() (N2738, Achievement.java:132-140):
# The isAchieved() gate runs first (cache-write
# faithful); the dev-console guard keeps the exact
# Java condition and short-circuit order -- a null
# username throws only when the guard reaches the
# equals leg. complete() itself never sets the
# completed cache; only the service calls land.
static func source_achievement_complete_state(name: String, completed: bool, service_achieved: bool, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var check: Dictionary = source_achievement_is_achieved_state(name, completed, service_achieved)
	var achieved: bool = check["achieved"]
	var cache: bool = check["completed"]
	if achieved:
		return {"name": name, "completed": cache, "achieved": true, "blocked_by_console": false, "throws": false, "calls": []}
	if ui_present and consolefrag_present and console_shown:
		if username == null:
			return {"name": name, "completed": cache, "achieved": false, "blocked_by_console": false, "throws": true, "calls": []}
		if username != "anuke" and name != "openConsole":
			return {"name": name, "completed": cache, "achieved": false, "blocked_by_console": true, "throws": false, "calls": []}
	return {"name": name, "completed": cache, "achieved": false, "blocked_by_console": false, "throws": false, "calls": [["complete_achievement", name], ["store_stats"]]}

# Achievement.uncomplete() (N2738, Achievement.java:142-147):
# Only the achieved leg clears the service entry
# and the completed cache.
static func source_achievement_uncomplete_state(name: String, completed: bool, service_achieved: bool) -> Dictionary:
	var check: Dictionary = source_achievement_is_achieved_state(name, completed, service_achieved)
	if check["achieved"]:
		return {"name": name, "completed": false, "achieved": true, "calls": [["clear_achievement", name]]}
	return {"name": name, "completed": check["completed"], "achieved": false, "calls": []}

# Achievement.checkCompletion() (N2738,
# Achievement.java:149-153): short-circuit order
# pins stat_evaluated; the triggered leg delegates
# to the sibling complete() port above.
static func source_achievement_check_completion_state(name: String, completed: bool, service_achieved: bool, has_stat: bool, stat_value: int, stat_goal: int, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var check: Dictionary = source_achievement_is_achieved_state(name, completed, service_achieved)
	var achieved: bool = check["achieved"]
	var stat_evaluated: bool = not achieved and has_stat
	var triggered: bool = stat_evaluated and stat_value >= stat_goal
	if not triggered:
		return {"name": name, "completed": check["completed"], "achieved": achieved, "stat_evaluated": stat_evaluated, "triggered": false, "blocked_by_console": false, "throws": false, "calls": []}
	var done: Dictionary = source_achievement_complete_state(name, check["completed"], service_achieved, ui_present, consolefrag_present, console_shown, username)
	return {"name": name, "completed": done["completed"], "achieved": achieved, "stat_evaluated": true, "triggered": true, "blocked_by_console": done["blocked_by_console"], "throws": done["throws"], "calls": done["calls"]}

# Achievement.isAchieved() (N2738,
# Achievement.java:155-160): a true cache returns
# without consulting the service; a false cache is
# overwritten by the service result (cache-write).
static func source_achievement_is_achieved_state(name: String, completed: bool, service_achieved: bool) -> Dictionary:
	if completed:
		return {"name": name, "achieved": true, "completed": true, "service_consulted": false, "calls": []}
	return {"name": name, "achieved": service_achieved, "completed": service_achieved, "service_consulted": true, "calls": [["is_achieved", name]]}

# SStat.max(int) (N2738, SStat.java:33-37): strict
# greater-than against the precomputed get(); the
# set leg delegates to the sibling set() port.
static func source_sstat_max_state(name: String, amount: int, current_value: int, achievements: Array, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	if amount > current_value:
		var done: Dictionary = source_sstat_set_state(name, amount, achievements, ui_present, consolefrag_present, console_shown, username)
		return {"name": name, "amount": amount, "current_value": current_value, "did_set": true, "throws": done["throws"], "calls": done["calls"], "achievements": done["achievements"]}
	return {"name": name, "amount": amount, "current_value": current_value, "did_set": false, "throws": false, "calls": [], "achievements": []}

# SStat.set(int) (N2738, SStat.java:39-46):
# setStat/storeStats precede every checkCompletion
# in Achievement.all visited order; an achievement
# whose stat is this stat sees the new amount, the
# rest keep their frame value. A throwing leg
# stops the loop (Java propagation). The input
# descriptors are read only, never mutated.
static func source_sstat_set_state(name: String, amount: int, achievements: Array, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var calls: Array = [["set_stat", name, amount], ["store_stats"]]
	var visited: Array = []
	var throws: bool = false
	for entry in achievements:
		var descriptor: Dictionary = entry
		var stat_value: int = int(descriptor.get("stat_value", 0))
		if descriptor.get("has_stat", false) and descriptor.get("stat_name", "") == name:
			stat_value = amount
		var result: Dictionary = source_achievement_check_completion_state(descriptor.get("name", ""), descriptor.get("completed", false), descriptor.get("service_achieved", false), descriptor.get("has_stat", false), stat_value, int(descriptor.get("stat_goal", 0)), ui_present, consolefrag_present, console_shown, username)
		visited.append({"name": result["name"], "completed": result["completed"], "achieved": result["achieved"], "stat_evaluated": result["stat_evaluated"], "triggered": result["triggered"], "blocked_by_console": result["blocked_by_console"], "throws": result["throws"], "calls": result["calls"]})
		calls.append_array(result["calls"].duplicate())
		if result["throws"]:
			throws = true
			break
	return {"name": name, "amount": amount, "throws": throws, "calls": calls, "achievements": visited}

# SStat.add(int) (N2739, SStat.java:48-50): the
# precomputed get() plus amount, int32-wrapped like
# the Java int addition, delegates to the sibling
# set() port.
static func source_sstat_add_state(name: String, amount: int, current_value: int, achievements: Array, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	var new_value: int = wrapi(current_value + amount, -2147483648, 2147483648)
	var done: Dictionary = source_sstat_set_state(name, new_value, achievements, ui_present, consolefrag_present, console_shown, username)
	return {"name": name, "amount": amount, "current_value": current_value, "new_value": new_value, "throws": done["throws"], "calls": done["calls"], "achievements": done["achievements"]}

# SStat.add() (N2739, SStat.java:52-54): delegates
# to the sibling add(int) port with amount 1; the
# result passes through unchanged.
static func source_sstat_add_one_state(name: String, current_value: int, achievements: Array, ui_present: bool, consolefrag_present: bool, console_shown: bool, username) -> Dictionary:
	return source_sstat_add_state(name, 1, current_value, achievements, ui_present, consolefrag_present, console_shown, username)
