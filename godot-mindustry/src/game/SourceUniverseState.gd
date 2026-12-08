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


# Universe.secondsMod(float, float) (Universe.java.java:273-275):
#     public float secondsMod(float mod, float scale){
#         return (seconds() / scale) % mod;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: Java % on float is fmod; GD uses fmod(float(seconds) / scale, mod), never % on int.
static func source_universe_seconds_mod_state(seconds: int, mod: float, scale: float) -> Dictionary:
	return {"seconds_mod": fmod(float(seconds) / scale, mod)}


# Universe.secondsf() (Universe.java.java:289-291):
#     public float secondsf(){
#         return seconds() + secondCounter;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
# Frame: secondCounter is a plain field read; the frame hands its fractional value.
static func source_universe_secondsf_state(seconds: int, second_counter: float) -> Dictionary:
	return {"secondsf": float(seconds) + second_counter}
