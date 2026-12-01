# World.unconv(float) (N2556, World.java:170-172):
#     /** Convert from tile to world coordinates. */
#     public static float unconv(float coord){
#         return coord * tilesize;
#     }
# A single pure multiplication: tile coordinates to
# world coordinates, the multiply direction of the
# conv/unconv pair. tilesize is the Vars constant
# (Vars.java:135, `public static final int tilesize
# = 8`, via `import static mindustry.Vars.*` in
# World.java:28), passed in as a precomputed float
# input, not hard-coded. TRAP (float32 vs float64):
# Java computes in float32 while GDScript float is
# 64-bit -- the pure function adds NO rounding
# epsilon (the N2293 sense / Radar read-write
# precedent); the proof round-trips float32-safe
# values exactly and checks the inexact value 0.1
# with is_equal_approx. TRAP (zero sign, Godot
# 4.6.2): -0.0 * tilesize stays -0.0 in IEEE --
# the proof generates -0.0 by runtime negation.
# This slice is CLEAN -- conv (World.java:165-167,
# the divide direction) is a twin of
# N638/N1078/N2284/N2293 and is NOT ported here.
static func source_world_unconv_state(coord: float, tilesize: float) -> Dictionary:
	return {"world_coord": float(coord * tilesize)}
