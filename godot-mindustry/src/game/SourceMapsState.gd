extends RefCounted
class_name SourceMapsState

# Maps.getShuffleMode() (N2588, Maps.java:55-57):
#     public ShuffleMode getShuffleMode(){
#         return shuffleMode;
#     }
# A single pure accessor on the field `private
# ShuffleMode shuffleMode = ShuffleMode.all;`
# (Maps.java:48). ShuffleMode is an inner enum
# of Maps (Maps.java:493-497) with 4 values in
# order: none, all, custom, builtin -- each
# carries a live MapProvider lambda, which is
# NOT ported; only this field accessor is. The
# frame passes the precomputed enum name as a
# String, and the function returns
# "ShuffleMode." + name (the ContentType
# precedent of N2493/N2581/N2582: GD returns
# the simple enum name, not the
# fully-qualified inner-enum name
# "Maps.ShuffleMode.all" -- main-thread
# decision at number assignment). This is the
# FIRST function in this file -- the maps
# cluster opener (draft C8-22 §3); later
# Map/Maps slices append after it in Java
# order.
static func source_maps_get_shuffle_mode_state(shuffle_mode: String) -> Dictionary:
	return {"shuffle_mode": "ShuffleMode." + shuffle_mode}
