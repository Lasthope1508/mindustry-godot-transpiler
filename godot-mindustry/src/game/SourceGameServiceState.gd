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
