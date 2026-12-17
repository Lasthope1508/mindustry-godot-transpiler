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
