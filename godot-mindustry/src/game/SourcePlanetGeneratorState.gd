extends RefCounted
class_name SourcePlanetGeneratorState

# PlanetGenerator.allowAcceleratorLanding(Sector) (N2593, PlanetGenerator.java:98-100):
#     public boolean allowAcceleratorLanding(Sector sector){
#         return sector.planet.allowLaunchToNumbered;
#     }
# A field passthrough: the frame carries the
# planet flag allowLaunchToNumbered
# (Planet.java:137) as a precomputed bool --
# never the live Sector or Planet. This is the
# first function in this file -- the
# PlanetGenerator home (draft C8-23 §3); later
# PlanetGenerator slices (subclass generator
# constants, BACKUP-D) append after the base
# trio in Java order.
static func source_planet_generator_allow_accelerator_landing_state(allow_launch_to_numbered: bool) -> Dictionary:
	return {"allow_accelerator_landing": allow_launch_to_numbered}

# PlanetGenerator.getSizeScl() (N2593, PlanetGenerator.java:173-175):
#     public float getSizeScl(){
#         return 3200;
#     }
# A trivial-default constant: the Java int
# literal 3200 becomes the GD float 3200.0.
# The frame carries no state -- the function
# takes no params (the N2486 zero-param
# precedent). This is the second function in
# this file -- the PlanetGenerator home (draft
# C8-23 §3); later PlanetGenerator slices
# append after the base trio in Java order.
static func source_planet_generator_get_size_scl_state() -> Dictionary:
	return {"size_scl": 3200.0}

# PlanetGenerator.getSectorSize(Sector) (N2593, PlanetGenerator.java:177-180):
#     public int getSectorSize(Sector sector){
#         int res = (int)(sector.rect.radius * getSizeScl());
#         return res % 2 == 0 ? res : res + 1;
#     }
# Int math on two precomputed floats: the
# sector rect radius (Sector.java:287) and the
# size scale (the precomputed value of the
# virtual getSizeScl() -- subclass overrides
# return other values, so this function does
# NOT call the GD getSizeScl function). The
# Java `(int)` cast truncates toward zero; GD
# `int()` has the same semantics for the
# non-negative radii in frame. GDScript uses
# the lazy ternary `x if cond else y` (the
# C-style `cond ? a : b` is not valid GDScript).
# This is the third function in this file --
# the PlanetGenerator home (draft C8-23 §3);
# later PlanetGenerator slices append after
# the base trio in Java order.
static func source_planet_generator_get_sector_size_state(sector_rect_radius: float, size_scl: float) -> Dictionary:
	var res: int = int(sector_rect_radius * size_scl)
	return {"sector_size": res if res % 2 == 0 else res + 1}
