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

# Maps.ShuffleMode.next(Gamemode, Map) (N2629, Maps.java:521-522):
#         public Map next(Gamemode mode, @Nullable Map previous){
#             return provider.next(mode, previous);
#         }
# A delegate into the MapProvider carried by the
# ShuffleMode enum value. The provider shuffle()
# is RANDOM and reads the live map list (static
# next/3, Maps.java:506), so the frame carries
# the already-chosen map precomputed -- the
# shuffle itself is never modeled. The map is
# represented by name String, id int, or null.
# Sixth of the seven N2629 bundled methods,
# after getShuffleMode in the Maps family.
static func source_maps_shuffle_mode_next_state(chosen_map: Variant) -> Dictionary:
	return {"next": chosen_map}

# MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (N2629, MapPreviewLoader.java:51-52):
#     public Seq<AssetDescriptor> getDependencies(String fileName, Fi file, TextureParameter parameter){
#         return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));
#     }
# A constant single descriptor: the map preview
# always depends on the "contentcreate" Content
# asset. The function takes no params (the N2486
# zero-param precedent) -- the file name, Fi and
# TextureParameter do not affect the result.
# Seventh of the seven N2629 bundled methods,
# after ShuffleMode.next.
static func source_map_preview_loader_get_dependencies_state() -> Dictionary:
	return {"dependencies": ["contentcreate:Content"]}

# SectorDamage.cost(Tile) (N2645, SectorDamage.java:160-164):
#     static float cost(Tile tile){
#         return 1f +
#             (tile.block().isStatic() && tile.solid() ? 200f : 0f) +
#             (tile.build != null ? tile.build.health / (tile.build.block.size * tile.build.block.size) / 20f : 0f) +
#             (tile.floor().isLiquid ? 10f : 0f);
#     }
# Frame: every tile attribute arrives precomputed (static-and-solid, build
# presence/health/block size, floor-is-liquid); GD only evaluates the
# one-line float sum. Package-private static in Java -- the frame is the
# same pure function. Second of the six N2645 bundled methods, after
# MapPreviewLoader.getDependencies.
static func source_sector_damage_cost_state(static_and_solid: bool, build_present: bool, build_health: float, build_block_size: int, floor_is_liquid: bool) -> Dictionary:
	return {"cost": 1.0 + (200.0 if static_and_solid else 0.0) + ((build_health / (build_block_size * build_block_size) / 20.0) if build_present else 0.0) + (10.0 if floor_is_liquid else 0.0)}
