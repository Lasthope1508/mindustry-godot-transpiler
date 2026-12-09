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
