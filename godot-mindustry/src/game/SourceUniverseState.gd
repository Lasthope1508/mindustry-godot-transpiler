extends RefCounted
class_name SourceUniverseState


# Universe family (N2633, batch C8-31
# SLOT-A15 -- Tier A). Three accessors of
# mindustry.game.Universe (Universe.java):
# turn (47), secondsMod (273), secondsf (289).
# All inputs are precomputed frame values -- no live
# universe object is read. Function order follows
# the Java order within the family.


# Universe.turn() (Universe.java.java:47-49):
#     public int turn(){
#         return turn;
# Frame: turn is a plain field read; no live tick is involved.
# Frame: Java int maps to GD int (64-bit).
static func source_universe_turn_state(turn: int) -> Dictionary:
	return {"turn": turn}


# Universe.clearLoadoutInfo (Universe.java:99-106):
# lastLoadout nulled, launch resources replaced with a
# fresh empty seq, four settings keys removed as a
# descriptor list in Java order.
static func source_universe_clear_loadout_info_state(last_loadout: Variant, last_launch_resources: Variant) -> Dictionary:
	return {"last_loadout": null, "last_launch_resources": {"values": []}, "settings_removed": ["launch-resources-seq", "lastloadout-core-shard", "lastloadout-core-nucleus", "lastloadout-core-foundation"]}


# Universe.getLaunchResources (Universe.java:108-111):
# the settings-json parse result arrives precomputed;
# an absent key yields a fresh empty seq. The field is
# set and returned as the same descriptor.
static func source_universe_get_launch_resources_state(settings_value: Variant) -> Dictionary:
	var resources: Dictionary = settings_value if settings_value != null else {"values": []}
	return {"last_launch_resources": resources, "settings_key": "launch-resources-seq"}


# Universe.updateLoadout(CoreBlock) (Universe.java:119-121):
#     public void updateLoadout(CoreBlock block){
#         updateLoadout(block, new Schematic(Seq.with(new Stile(block, 0, 0, null, (byte)0)), new StringMap(), block.size, block.size));
# Frame: GD returns the delegate descriptor for the two-arg
# call; the callee settings-write body is not ported here.
static func source_universe_update_loadout_state(block_name: String, block_size: int) -> Dictionary:
	return {"block": block_name, "schematic": {"tiles": [{"block": block_name, "x": 0, "y": 0, "config": null, "rotation": 0}], "tags": {}, "width": block_size, "height": block_size}}


# Universe.getLastLoadout() (Universe.java:129-132):
#     public Schematic getLastLoadout(){
#         if(lastLoadout == null) lastLoadout = state.rules.sector == null || state.rules.sector.planet.generator == null ? Loadouts.basicShard : state.rules.sector.planet.generator.defaultLoadout;
# Frame: Sector and generator presence are precomputed flags;
# the ternary and its short-circuit are mirrored exactly.
static func source_universe_get_last_loadout_state(last_loadout: Variant, has_sector: bool, has_generator: bool, basic_shard: Dictionary, generator_default: Dictionary) -> Dictionary:
	if last_loadout != null:
		return {"last_loadout": last_loadout}
	var chosen: Dictionary = basic_shard if not has_sector or not has_generator else generator_default
	return {"last_loadout": chosen}


# Universe.updateNetSeconds(int) (N2722, Universe.java:269-271):
# plain assignment of the netSeconds field; GD returns the new
# field value.
static func source_universe_update_net_seconds_state(value: int) -> Dictionary:
	return {"net_seconds": value}


# Universe.secondsMod(float, float) (Universe.java.java:273-275):
#     public float secondsMod(float mod, float scale){
#         return (seconds() / scale) % mod;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: Java % on float is fmod; GD uses fmod(float(seconds) / scale, mod), never % on int.
static func source_universe_seconds_mod_state(seconds: int, mod: float, scale: float) -> Dictionary:
	return {"seconds_mod": fmod(float(seconds) / scale, mod)}


# Universe.seconds() (N2722, Universe.java:277-280): the
# net-client flag arrives precomputed; Net.client() itself is
# twin-pending via N804 and is not ported here. GD mirrors the
# ternary between netSeconds and seconds.
static func source_universe_seconds_state(net_client: bool, net_seconds: int, seconds: int) -> Dictionary:
	return {"seconds": net_seconds if net_client else seconds}


# Universe.secondsf() (Universe.java.java:289-291):
#     public float secondsf(){
#         return seconds() + secondCounter;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: secondCounter is a plain field read; the frame hands its fractional value.
static func source_universe_secondsf_state(seconds: int, second_counter: float) -> Dictionary:
	return {"secondsf": float(seconds) + second_counter}
