# World.addMapLoader(Map, Runnable) (N2690,
# World.java:56-58): registers a custom map
# loader in the customMapLoaders ObjectMap
# (World.java:38). Frame: the loaders map as a
# Dictionary, the Map as a String token, the
# Runnable as a descriptor -- registered only,
# never invoked. ObjectMap.put overwrites an
# existing key and stores a null value as a
# present key. GD returns a NEW Dictionary;
# the input is never mutated. First function
# in this file by Java order (56 < 60).
static func source_world_add_map_loader_state(custom_map_loaders: Dictionary, map: String, loader: Variant) -> Dictionary:
	var result: Dictionary = custom_map_loaders.duplicate()
	result[map] = loader
	return {"custom_map_loaders": result}

# World.isInvalidMap() (N2600, World.java:60-62):
#     public boolean isInvalidMap(){
#         return invalidMap;
#     }
# A single pure accessor: whether the loaded map is
# invalid. invalidMap is the field (World.java:37,
# `private boolean generating, invalidMap;`), passed
# in as a precomputed bool input, not hard-coded.
# TRAP: this is a DIFFERENT field from
# World.isGenerating() (N2580, the `generating`
# field declared on the same line) -- the two
# methods must not be confused. TRAP (bool result):
# the result is a real bool, not int 1/0. This is
# the FIRST function in this file by Java order
# (60 < 90); later World slices follow after it.
static func source_world_is_invalid_map_state(invalid_map: bool) -> Dictionary:
	return {"is_invalid_map": invalid_map}

# World.solid(int, int) (N2702, World.java:64-68):
# tile(x, y) lookup-result frame: tiles dict
# keyed "x,y" to a tile descriptor; a missing
# key is the null tile. The tile(int,int) body
# itself is a twin via N918 and is NOT ported.
# Null tile counts as solid; a present tile
# delegates to Tile.solid() (frame field
# solid), not block().solid.
static func source_world_solid_state(tiles: Dictionary, x: int, y: int) -> Dictionary:
	var tile: Variant = tiles.get(str(x) + "," + str(y))
	return {"solid": tile == null or bool(tile.get("solid", false))}

# World.passable(int, int) (N2702,
# World.java:70-74): same lookup-result frame.
# Inverse null polarity vs solid(): the null
# tile is NOT passable; a present tile
# delegates to Tile.passable() (frame field
# passable).
static func source_world_passable_state(tiles: Dictionary, x: int, y: int) -> Dictionary:
	var tile: Variant = tiles.get(str(x) + "," + str(y))
	return {"passable": tile != null and bool(tile.get("passable", false))}

# World.wallSolid(int, int) (N2702,
# World.java:76-79): same lookup-result frame.
# Null tile counts as wall-solid; a present
# tile reads block().solid (frame field
# block_solid), not Tile.solid().
static func source_world_wall_solid_state(tiles: Dictionary, x: int, y: int) -> Dictionary:
	var tile: Variant = tiles.get(str(x) + "," + str(y))
	return {"wall_solid": tile == null or bool(tile.get("block_solid", false))}

# World.wallSolidFull(int, int) (N2702,
# World.java:81-84): same lookup-result frame.
# Null tile counts as wall-solid-full; a
# present tile needs BOTH block().solid AND
# block().fillsTile (frame fields block_solid
# and fills_tile).
static func source_world_wall_solid_full_state(tiles: Dictionary, x: int, y: int) -> Dictionary:
	var tile: Variant = tiles.get(str(x) + "," + str(y))
	return {"wall_solid_full": tile == null or (bool(tile.get("block_solid", false)) and bool(tile.get("fills_tile", false)))}

# World.isAccessible(int, int) (N2702,
# World.java:86-88): calls wallSolid of this
# same slot on the four neighbors in Java
# short-circuit order down, up, left, right.
# Null neighbors are wall-solid, so a center
# with no present open neighbor is NOT
# accessible; the center tile is never read.
static func source_world_is_accessible_state(tiles: Dictionary, x: int, y: int) -> Dictionary:
	return {"is_accessible": not bool(source_world_wall_solid_state(tiles, x, y - 1).get("wall_solid", true)) or not bool(source_world_wall_solid_state(tiles, x, y + 1).get("wall_solid", true)) or not bool(source_world_wall_solid_state(tiles, x - 1, y).get("wall_solid", true)) or not bool(source_world_wall_solid_state(tiles, x + 1, y).get("wall_solid", true))}

# World.width() (N2565, World.java:90-92):
#     public int width(){
#         return tiles.width;
#     }
# A single pure accessor: the map width in
# tiles, not pixels. tiles.width is the Tiles
# field (Tiles.java:13, `public final int
# width, height;`, reached via the World.tiles
# field at World.java:33), passed in as a
# precomputed int input, not hard-coded.
# TRAP (tile count, not pixels): the return is
# the number of tiles horizontally, NOT
# width() * tilesize -- that product is
# unitWidth(), a separate later slice that
# delegates into width(). TRAP (no clamp):
# Java does no null or bounds check -- a
# negative tiles_width passes straight
# through. TRAP (int32 range): Java int is
# 32-bit while GDScript int is 64-bit -- the
# function adds NO wrap emulation, and the
# proof pins only values inside the int32
# range. This slice is CLEAN -- conv
# (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
# World.height() (World.java:94-96) is the
# pair of this method and is a separate
# later slice.
static func source_world_width_state(tiles_width: int) -> Dictionary:
	return {"width": tiles_width}

# World.height() (N2578, World.java:94-96):
#     public int height(){
#         return tiles.height;
#     }
# A single pure accessor: the map height in
# tiles, not pixels. tiles.height is the Tiles
# field (Tiles.java:13, `public final int
# width, height;`, reached via the World.tiles
# field at World.java:33), passed in as a
# precomputed int input, not hard-coded.
# TRAP (tile count, not pixels): the return is
# the number of tiles vertically, NOT
# height() * tilesize -- that product is
# unitHeight(), a separate later slice that
# delegates into height(). TRAP (no clamp):
# Java does no null or bounds check -- a
# negative tiles_height passes straight
# through. TRAP (int32 range): Java int is
# 32-bit while GDScript int is 64-bit -- the
# function adds NO wrap emulation, and the
# proof pins only values inside the int32
# range. This slice is CLEAN -- conv
# (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
# World.unitHeight() (World.java:102-104) is
# the pair of this method and delegates into
# height(), a separate later slice.
static func source_world_height_state(tiles_height: int) -> Dictionary:
	return {"height": tiles_height}

# World.unitWidth() (N2574, World.java:98-100):
#     public int unitWidth(){
#         return width()*tilesize;
#     }
# A pure delegate into width() (N2565): the map
# width in pixels, not tiles. width() returns the
# tile count (Tiles.width, Tiles.java:13) and
# tilesize is the Vars constant (Vars.java:135,
# `public static final int tilesize = 8`, via
# `import static mindustry.Vars.*` in
# World.java:28); both are precomputed int
# inputs, not hard-coded, and the multiplication
# is int * int, returning an int. TRAP (pixel
# width, not tile count): 100 tiles at tilesize
# 8 is 800 pixels, not 100 -- that product is
# this method, not width(). TRAP (tilesize not
# hard-coded): the proof pins tilesize 16 and 4
# to prove the function does not hard-code 8.
# TRAP (no clamp): Java multiplies straight
# through -- a negative tiles_width passes
# through. TRAP (int32 range): Java int is
# 32-bit while GDScript int is 64-bit -- the
# function adds NO wrap emulation, and the
# proof pins only products inside the int32
# range. This slice is CLEAN -- conv
# (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
# World.unitHeight() (World.java:102-104) is
# the pair of this method and delegates into
# height(), a separate later slice.
static func source_world_unit_width_state(tiles_width: int, tilesize: int) -> Dictionary:
	return {"unit_width": source_world_width_state(tiles_width)["width"] * tilesize}

# World.unitHeight() (N2579, World.java:102-104):
#     public int unitHeight(){
#         return height()*tilesize;
#     }
# A pure delegate into height() (N2578): the map
# height in pixels, not tiles. height() returns
# the tile count (Tiles.height, Tiles.java:13)
# and tilesize is the Vars constant
# (Vars.java:135, `public static final int
# tilesize = 8`, via `import static
# mindustry.Vars.*` in World.java:28); both are
# precomputed int inputs, not hard-coded, and
# the multiplication is int * int, returning
# an int. TRAP (pixel height, not tile count):
# 100 tiles at tilesize 8 is 800 pixels, not
# 100 -- that product is this method, not
# height(). TRAP (tilesize not hard-coded):
# the proof pins tilesize 16 and 4 to prove
# the function does not hard-code 8.
# TRAP (no clamp): Java multiplies straight
# through -- a negative tiles_height passes
# through. TRAP (int32 range): Java int is
# 32-bit while GDScript int is 64-bit -- the
# function adds NO wrap emulation, and the
# proof pins only products inside the int32
# range. This slice is CLEAN -- conv
# (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
# The registry key
# `unit_update_bounds.world_unit_height` is
# only a call-site input of
# `PortGame.source_unit_update_bounds_state`
# (UnitComp.update() bounds), NOT a port of
# this method.
static func source_world_unit_height_state(tiles_height: int, tilesize: int) -> Dictionary:
	return {"unit_height": source_world_height_state(tiles_height)["height"] * tilesize}

# Shared lookup-result frame helper for the
# N2690 World delegates: the tiles Dictionary
# maps an x,y key string to a tile Dictionary
# {id,x,y,build,floor,build_tile}; out of
# bounds or a missing key is a null tile,
# matching Tiles.get. The twin callee
# tile(int,int) body itself is NOT ported.
static func _world_tile_lookup(tiles: Dictionary, width: int, height: int, x: int, y: int) -> Variant:
	if x < 0 or x >= width or y < 0 or y >= height:
		return null
	return tiles.get(str(x) + "," + str(y), null)

# World.floor(int, int) (N2690, World.java:106-109):
# the tile floor, or the air floor descriptor
# when the tile is missing -- the guard checks
# the tile, not the floor, so a present tile
# with a null floor keeps null. After
# unitHeight (102) in Java order.
static func source_world_floor_xy_state(tiles: Dictionary, width: int, height: int, x: int, y: int, air_floor: Variant) -> Dictionary:
	var tile: Variant = _world_tile_lookup(tiles, width, height, x, y)
	return {"floor": air_floor if tile == null else tile.get("floor")}

# World.floorWorld(float, float) (N2690,
# World.java:111-114): same air-floor guard,
# but the tile coords arrive precomputed by
# the twin tileWorld callee (N918) -- its
# rounding body is NOT ported here.
static func source_world_floor_world_state(tiles: Dictionary, width: int, height: int, tile_x: int, tile_y: int, air_floor: Variant) -> Dictionary:
	var tile: Variant = _world_tile_lookup(tiles, width, height, tile_x, tile_y)
	return {"floor": air_floor if tile == null else tile.get("floor")}

# World.tile(int) (N2690, World.java:117-119):
# unpacks the packed position into signed
# short components (Point2.x/y) and looks the
# tile up. Components wrap modulo 65536 and
# 0xFFFF unpacks to -1, out of bounds.
static func source_world_tile_pos_state(tiles: Dictionary, width: int, height: int, pos: int) -> Dictionary:
	var packed: int = pos & 0xFFFFFFFF
	var x: int = packed >> 16
	if x >= 32768:
		x -= 65536
	var y: int = packed & 0xFFFF
	if y >= 32768:
		y -= 65536
	return {"tile": _world_tile_lookup(tiles, width, height, x, y)}


# World.tile(int,int) (N2866, World.java:122-124):
# twin-register via N918. Tiles.get bounds/null semantics
# via the shared lookup; between tile(pos) and tileBuilding.
static func source_world_tile_xy_state(tiles: Dictionary, width: int, height: int, x: int, y: int) -> Dictionary:
	return {"tile": _world_tile_lookup(tiles, width, height, x, y)}

# World.tileBuilding(int, int) (N2690,
# World.java:127-134): with a build, returns
# the build center tile (tile.build.tile),
# not the queried tile; without a build, the
# tile itself; missing tile is null.
static func source_world_tile_building_state(tiles: Dictionary, width: int, height: int, x: int, y: int) -> Dictionary:
	var tile: Variant = _world_tile_lookup(tiles, width, height, x, y)
	if tile == null:
		return {"tile": null}
	if tile.get("build") != null:
		return {"tile": tile.get("build_tile")}
	return {"tile": tile}

# World.build(int, int) (N2690,
# World.java:136-140): the tile build
# descriptor, or null when the tile is
# missing or has no build -- the two cases
# are indistinguishable, as in Java.
static func source_world_build_xy_state(tiles: Dictionary, width: int, height: int, x: int, y: int) -> Dictionary:
	var tile: Variant = _world_tile_lookup(tiles, width, height, x, y)
	if tile == null:
		return {"build": null}
	return {"build": tile.get("build")}

# World.build(int) (N2690, World.java:142-146):
# delegates to tile(pos) of this same slice,
# mirroring the Java delegation chain.
static func source_world_build_pos_state(tiles: Dictionary, width: int, height: int, pos: int) -> Dictionary:
	var tile: Variant = source_world_tile_pos_state(tiles, width, height, pos).get("tile")
	if tile == null:
		return {"build": null}
	return {"build": tile.get("build")}

# World.rawTile(int, int) (N2690,
# World.java:148-150): Tiles.getn THROWS out
# of bounds, unlike tile() -- the exception
# message is modeled in the error key; an
# empty in-bounds slot is a null tile with a
# null error.
static func source_world_raw_tile_state(tiles: Dictionary, width: int, height: int, x: int, y: int) -> Dictionary:
	if x < 0 or x >= width or y < 0 or y >= height:
		return {"tile": null, "error": str(x) + ", " + str(y) + " out of bounds: width=" + str(width) + ", height=" + str(height)}
	return {"tile": tiles.get(str(x) + "," + str(y), null), "error": null}


# World.tileWorld(float,float) (N2866, World.java:152-154):
# twin-register via N918. Math.round is floor(v + 0.5),
# so exact halves round up (toward +inf for negatives).
static func source_world_tile_world_state(tiles: Dictionary, width: int, height: int, x: float, y: float, tilesize: int) -> Dictionary:
	var tile_x: int = int(floor(x / float(tilesize) + 0.5))
	var tile_y: int = int(floor(y / float(tilesize) + 0.5))
	return {"tile": _world_tile_lookup(tiles, width, height, tile_x, tile_y), "tile_x": tile_x, "tile_y": tile_y}

# World.buildWorld(float, float) (N2690,
# World.java:156-158): rounds world coords to
# tile coords with Java Math.round semantics
# (floor of v + 0.5, so -0.5 rounds to 0,
# unlike GD round) and delegates to
# build(x, y) of this same slice. tilesize
# is a frame input, not hard-coded.
static func source_world_build_world_xy_state(tiles: Dictionary, width: int, height: int, x: float, y: float, tilesize: int) -> Dictionary:
	var tile_x: int = int(floor(x / float(tilesize) + 0.5))
	var tile_y: int = int(floor(y / float(tilesize) + 0.5))
	return source_world_build_xy_state(tiles, width, height, tile_x, tile_y)

# World.buildWorld(Position) (N2690,
# World.java:160-162): the Position is
# unpacked by the frame into pos_x/pos_y and
# delegates to buildWorld(float, float) of
# this same slice. Before unconv (170).
static func source_world_build_world_position_state(tiles: Dictionary, width: int, height: int, pos_x: float, pos_y: float, tilesize: int) -> Dictionary:
	return source_world_build_world_xy_state(tiles, width, height, pos_x, pos_y, tilesize)

# World.conv(float) (N2884, World.java:165-167):
# twin-register via original owner N638 (approved
# 2026-12-22); static divide by the tilesize frame
# input, never hard-coded, no rounding.
static func source_world_conv_state(coord: float, tilesize: float) -> Dictionary:
	return {"tile_coord": float(coord / tilesize)}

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

# World.toTile(float) (N2884, World.java:174-176):
# twin-register via original owner N918 (approved
# 2026-12-22); Java Math.round is floor(v + 0.5),
# exact halves up, -0.5 rounds to 0.
static func source_world_to_tile_state(coord: float, tilesize: float) -> Dictionary:
	return {"tile": int(floor(coord / tilesize + 0.5))}

# World.packArray(int, int) (N2557, World.java:178-180):
#     public int packArray(int x, int y){
#         return x + y * tiles.width;
#     }
# A single pure row-major index: the flat index of
# tile (x, y) in a map whose width is tiles.width.
# tiles.width is the Tiles field (Tiles.java:13,
# `public final int width, height;`, reached via
# the World.tiles field at World.java:33), passed
# in as a precomputed int input, not hard-coded.
# TRAP (expression order): Java evaluates
# `y * tiles.width` before adding `x` -- the GD
# function keeps the plain expression verbatim.
# TRAP (int32 overflow): Java int arithmetic wraps
# on overflow while GDScript int is 64-bit -- the
# function adds NO wrap emulation, and the proof
# pins only values inside the int32 range. TRAP
# (no clamp): a negative x or y computes straight
# through -- Java does no bounds or null check.
# This is a flat index, the row-major partner of
# Tiles.geti -- not a coordinate. This slice is
# CLEAN -- conv (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
static func source_world_pack_array_state(x: int, y: int, tiles_width: int) -> Dictionary:
	return {"index": x + y * tiles_width}

# World.clearBuildings() (World.java:182-188, N2730):
# Frame: tile descriptors, removed-buildings
# list result; input not mutated. After
# packArray (178), before resize (194).
static func source_world_clear_buildings_state(tiles: Array) -> Dictionary:
	var removed: Array = []
	var result_tiles: Array = []
	for tile in tiles:
		if tile == null:
			result_tiles.append(null)
			continue
		var copy: Dictionary = tile.duplicate()
		if copy.get("build") != null:
			removed.append(copy.get("build"))
			copy["build"] = null
		result_tiles.append(copy)
	return {"tiles": result_tiles, "removed_builds": removed, "removed_count": removed.size()}

# World.resize(int, int) (World.java:194-202, N2730):
# Frame: Tiles descriptor; clearBuildings
# sibling always first, fresh grid only when
# dimensions differ. Before getQuadBounds (240).
static func source_world_resize_state(width: int, height: int, tiles: Dictionary) -> Dictionary:
	var cleared: Dictionary = source_world_clear_buildings_state(tiles.get("tiles", []))
	if int(tiles.get("width", 0)) != width or int(tiles.get("height", 0)) != height:
		if width < 0 or height < 0:
			return {"tiles": {"width": tiles.get("width"), "height": tiles.get("height"), "tiles": cleared.get("tiles")}, "resized": false, "removed_builds": cleared.get("removed_builds"), "throws": true}
		var empty: Array = []
		empty.resize(width * height)
		return {"tiles": {"width": width, "height": height, "tiles": empty}, "resized": true, "removed_builds": cleared.get("removed_builds"), "throws": false}
	return {"tiles": {"width": tiles.get("width"), "height": tiles.get("height"), "tiles": cleared.get("tiles")}, "resized": false, "removed_builds": cleared.get("removed_builds"), "throws": false}

# World.beginMapLoad() (World.java:208-211, N2737):
# Frame: no inputs; generating=true field write
# plus the WorldLoadBeginEvent descriptor, in
# Java order (field first, event second). After
# resize (194), before getQuadBounds (240).
static func source_world_begin_map_load_state() -> Dictionary:
	return {"generating": true, "event": "WorldLoadBeginEvent"}

# World.endMapLoad() (World.java:217-238,
# N2752): Frame: tile descriptor list
# {is_legacy, has_build} in tiles order --
# legacy tiles emit remove_legacy and are
# skipped (Java continue, no proximity even
# with a build); non-legacy build tiles emit
# update_proximity. addDarkness delegates the
# N2715 sibling source_world_add_darkness_state
# on the same grid descriptor; groups resize
# bounds are computed in GD from tiles dims,
# tilesize and final_world_bounds (floats);
# generating=false; WorldLoadEndEvent first,
# WorldLoadEvent last, ops in Java order.
# After beginMapLoad (208), before
# getQuadBounds (240).
static func source_world_end_map_load_state(tiles: Array, tiles_width: int, tiles_height: int, tilesize: int, final_world_bounds: float, darkened: Array, data: Array) -> Dictionary:
	var ops: Array = [["world_load_end_event"]]
	for i in range(tiles.size()):
		var tile: Dictionary = tiles[i]
		if bool(tile.get("is_legacy", false)):
			ops.append(["remove_legacy", i])
			continue
		if bool(tile.get("has_build", false)):
			ops.append(["update_proximity", i])
	ops.append(["add_darkness"])
	var darkness: Dictionary = source_world_add_darkness_state(tiles_width, tiles_height, darkened, data)
	ops.append(["groups_resize", -final_world_bounds, -final_world_bounds, tiles_width * tilesize + final_world_bounds * 2.0, tiles_height * tilesize + final_world_bounds * 2.0])
	ops.append(["world_load_event"])
	return {"ops": ops, "generating": false, "darkness_data": darkness.get("data")}

# World.getQuadBounds(Rect) (N2627, World.java:240-242):
#     public Rect getQuadBounds(Rect in){
#         return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);
#     }
# The frame carries the tile width/height, the tilesize and the
# final-world-bounds margin as precomputed inputs; the GD function
# returns a NEW 4-float Array [x, y, w, h] -- Java mutates the `in`
# Rect, GD never mutates an input. Fourth of the six N2627 bundled
# methods, in Java order packArray (178) -> getQuadBounds (240) ->
# isGenerating (248).
# TRAP (floats, not ints): the bounds are floats -- width * tilesize
# is int arithmetic, but adding the float margin makes every slot a
# float; the proof pins typeof == TYPE_FLOAT on all four slots.
static func source_world_get_quad_bounds_state(tiles_width: int, tiles_height: int, tilesize: int, final_world_bounds: float) -> Dictionary:
	return {"quad_bounds": [-final_world_bounds, -final_world_bounds, tiles_width * tilesize + final_world_bounds * 2.0, tiles_height * tilesize + final_world_bounds * 2.0]}

# World.setGenerating(boolean) (N2690,
# World.java:244-246): setter pair of
# isGenerating (N2580, same field line
# World.java:37); the result envelope
# carries the generating field as a real
# bool, not int 1/0. After getQuadBounds
# (240), before isGenerating (248).
static func source_world_set_generating_state(gen: bool) -> Dictionary:
	return {"generating": gen}

# World.isGenerating() (N2580, World.java:248-250):
#     public boolean isGenerating(){
#         return generating;
#     }
# A pure field accessor: the private boolean field
# `generating` (World.java:37, `private boolean
# generating, invalidMap;`), passed in as a
# precomputed bool input, returned unchanged in
# the one-key envelope. TRAP (outer vs inner):
# the decl `isGenerating()` appears twice --
# the outer method at 248 (this slot) and the
# inner `Context` override at 612 (`return
# World.this.isGenerating();`, a delegate back
# to the outer method, a different method of
# the inner class) -- only the outer body is
# ported here; the proof drives this function
# directly, never through any Context. TRAP
# (lifecycle not modelled): `generating` is
# lifecycle state, set true/false in several
# places (World.java:209, 236, 245 via
# setGenerating) -- this slice ports ONLY the
# accessor, no load/generate is run. TRAP (bool,
# not int): Dictionary equality in Godot 4 is
# type-strict -- the value is a real bool, not
# int 0/1; the proof pins `is bool` / `typeof
# == TYPE_BOOL`. TRAP (no hidden state): the
# pure function keeps no state between calls.
# This slice is CLEAN -- conv
# (World.java:165-167) is a twin of
# N638/N1078/N2284/N2293 and toTile
# (World.java:174-176) is a twin of
# N918/N1401-N1404; neither is ported here.
# World.isInvalidMap() (World.java:60-62) is
# the pair of this method (same field line)
# and is NOT ported here -- it is a later
# slice.
static func source_world_is_generating_state(generating: bool) -> Dictionary:
	return {"is_generating": generating}

# World.loadGenerator(int, int, Cons) (World.java:252-259,
# N2812): begin/resize/generator/end in Java order, no
# try-finally -- a generator throw skips the end leg and
# generating stays true; a resize throw skips both the
# generator and the end leg. After isGenerating (248),
# before loadSector(Sector) (261), Java order.
static func source_world_load_generator_state(width: int, height: int, tiles: Dictionary, generator_throws: bool, error: Variant) -> Dictionary:
	var begin: Dictionary = source_world_begin_map_load_state()
	var ops: Array = [["begin_map_load"], ["resize", width, height]]
	var resized: Dictionary = source_world_resize_state(width, height, tiles)
	if bool(resized.get("throws", false)):
		return {"ops": ops, "tiles": resized.get("tiles"), "generating": begin.get("generating"), "end_called": false, "throws": true, "error": error}
	var new_tiles: Dictionary = resized.get("tiles")
	ops.append(["generator_get", int(new_tiles.get("width", 0)), int(new_tiles.get("height", 0))])
	if generator_throws:
		return {"ops": ops, "tiles": new_tiles, "generating": begin.get("generating"), "end_called": false, "throws": true, "error": error}
	ops.append(["end_map_load"])
	return {"ops": ops, "tiles": new_tiles, "generating": false, "end_called": true, "throws": false, "error": null}

# World.loadSector(Sector) (World.java:261-263,
# N2776): delegate descriptor to the two-arg
# overload with a fresh WorldParams marker; sector
# identity. After isGenerating (248), before
# filterContext (337), Java order.
static func source_world_load_sector_state(sector: Variant) -> Dictionary:
	return {"ops": [["load_sector_params", sector, "new_world_params"]], "sector": sector}


# World.loadSector(Sector, WorldParams) (World.java:265-297,
# N2812): sector rules first, then the generator lambda --
# preset branch (generate then preset rules), else planet
# generator branch, else the exact RuntimeException and
# the rules sector is never set; info waves only when
# saveInfo and rules waves; postGenerate only for a
# preset-less planet generator; rules reset by a second
# sector-rules call; spawn position only with a core.
# After loadSector(Sector) (261), before filterContext
# (337), Java order.
static func source_world_load_sector_params_state(sector: Variant, sector_id: int, planet_name: String, save_info: bool, size: int, preset_present: bool, planet_generator_present: bool, rules_waves: bool, core_present: bool, core_pos: Variant, generator_throws: bool, error: Variant) -> Dictionary:
	var ops: Array = [["set_sector_rules", save_info], ["load_generator", size, size]]
	if preset_present:
		ops.append(["preset_generate"])
		if generator_throws:
			return {"ops": ops, "throws": true, "error": error, "info_waves": null, "spawn_position": null, "rules_sector_set": false}
		ops.append(["preset_rules_get"])
	elif planet_generator_present:
		ops.append(["planet_generate", sector])
		if generator_throws:
			return {"ops": ops, "throws": true, "error": error, "info_waves": null, "spawn_position": null, "rules_sector_set": false}
	else:
		var message := "Sector " + str(sector_id) + " on planet " + planet_name + " has no generator or preset defined. Provide a planet generator or preset map."
		return {"ops": ops, "throws": true, "error": message, "info_waves": null, "spawn_position": null, "rules_sector_set": false}
	ops.append(["rules_sector_set", sector])
	var info_waves: Variant = null
	if save_info and rules_waves:
		info_waves = true
		ops.append(["info_waves_set", true])
	if not preset_present and planet_generator_present:
		ops.append(["post_generate"])
	ops.append(["set_sector_rules", save_info])
	var spawn_position: Variant = null
	if core_present:
		spawn_position = core_pos
		ops.append(["spawn_position_set", core_pos])
	return {"ops": ops, "throws": false, "error": null, "info_waves": info_waves, "spawn_position": spawn_position, "rules_sector_set": true}

# World.setSectorRules(Sector, boolean)
# (World.java:299-335, N2838): entity descriptor
# frame -- sector dict carries preset name (null
# when preset-less), planet name/id and planet
# fields; tiles carry precomputed darkness and
# drop descriptors {name, type_ordinal, id} or
# null. Map name from preset else planet plus
# sector id; weather op; limitMapArea saved,
# cleared for the scan, restored after; tiles at
# darkness >= 3 skipped; floor/overlay/liquid
# drops need a static block, wall drop does not;
# content deduped first-seen then resources
# sorted by content type then id; planet cloud
# color/env/planet assigned; applyRules gets
# the negated saveInfo; saveInfo last when set.
# After loadSector params (265), before
# filterContext (337), Java order.
static func source_world_set_sector_rules_state(sector: Dictionary, save_info: bool, tiles: Array, limit_map_area: bool) -> Dictionary:
	var preset_name: Variant = sector.get("preset_name")
	var map_name: String = str(preset_name) if preset_name != null else str(sector.get("planet_name")) + "; Sector " + str(int(sector.get("sector_id", 0)))
	var ops: Array = [["map_new", map_name], ["rules_sector", sector], ["add_weather", sector]]
	var border: bool = limit_map_area
	var content_seen: Array = []
	var seen_names: Array = []
	var skipped_dark: int = 0
	for tile in tiles:
		if float(tile.get("darkness", 0.0)) >= 3.0:
			skipped_dark += 1
			continue
		var is_static: bool = tile.get("block_static") == true
		var floor_item: Variant = tile.get("floor_item")
		if floor_item != null and is_static and not seen_names.has(floor_item.get("name")):
			seen_names.append(floor_item.get("name"))
			content_seen.append(floor_item)
		var overlay_item: Variant = tile.get("overlay_item")
		if overlay_item != null and is_static and not seen_names.has(overlay_item.get("name")):
			seen_names.append(overlay_item.get("name"))
			content_seen.append(overlay_item)
		var wall_drop: Variant = tile.get("wall_drop")
		if wall_drop != null and not seen_names.has(wall_drop.get("name")):
			seen_names.append(wall_drop.get("name"))
			content_seen.append(wall_drop)
		var liquid: Variant = tile.get("floor_liquid")
		if liquid != null and is_static and not seen_names.has(liquid.get("name")):
			seen_names.append(liquid.get("name"))
			content_seen.append(liquid)
	var resources: Array = content_seen.duplicate()
	resources.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		if int(a.get("type_ordinal", 0)) != int(b.get("type_ordinal", 0)):
			return int(a.get("type_ordinal", 0)) < int(b.get("type_ordinal", 0))
		return int(a.get("id", 0)) < int(b.get("id", 0)))
	ops.append(["cloud_color", sector.get("land_cloud_color")])
	ops.append(["env", sector.get("default_env")])
	ops.append(["rules_planet", sector.get("planet")])
	ops.append(["apply_rules", not save_info])
	ops.append(["resources", resources])
	if save_info:
		ops.append(["save_info"])
	return {"ops": ops, "map_name": map_name, "resources": resources, "content_seen": content_seen, "skipped_dark": skipped_dark, "limit_map_area": border, "cloud_color": sector.get("land_cloud_color"), "env": sector.get("default_env"), "apply_rules_generate": not save_info, "save_info_called": save_info}


# World.filterContext(Map) (N2613, World.java:337-338):
#     public Context filterContext(Map map){
#         return new FilterContext(map);
#     }
# A pure factory: the frame carries the Map as
# its id int and the GD function builds the
# context dict model this slice defines --
# {"kind": "filter", "map": id} for a
# FilterContext (World.java:634, extends
# Context and adds the map). The methods ON a
# context are separate slices. After
# isGenerating (248) in Java order.
static func source_world_filter_context_state(map_id: int) -> Dictionary:
	return {"context": {"kind": "filter", "map": map_id}}

# World.loadMap(Map) (World.java:341-343, N2776):
# delegate descriptor to the two-arg overload with
# a fresh Rules marker; map identity. After
# filterContext (337), before addDarkness (395).
static func source_world_load_map_state(map: Variant) -> Dictionary:
	return {"ops": [["load_map_rules", map, "new_rules"]], "map": map}


# World.loadMap(Map, Rules) (World.java:345-393,
# N2838): entity/file descriptor frame -- custom
# loader, load throw, headless and team core
# counts precomputed in context; check_rules
# carries pvp/attack flags and colored names.
# Custom loader short-circuits before SaveIO; a
# load throw logs, shows the invalid message and
# posts menu only when not headless, clears
# generating and returns; state map assigned
# only after a clean load; invalid reset, then
# default no-spawn, pvp two-core and attack
# branches in Java order; headless invalid
# throws the no-cores MapException before any
# menu post; invalid posts menu last. After
# loadMap delegate (341), before addDarkness.
static func source_world_load_map_rules_state(map: Variant, check_rules: Dictionary, context: Dictionary) -> Dictionary:
	var ops: Array = []
	if context.get("custom_loader") == true:
		ops.append(["custom_loader_run", map])
		return {"ops": ops, "invalid_map": context.get("invalid_map_initial") == true, "generating": context.get("generating_initial") == true, "state_map": context.get("state_map_initial"), "throws": false, "error": null}
	ops.append(["saveio_load", map])
	if context.get("load_throws") == true:
		ops.append(["log_err", context.get("error")])
		var invalid: bool = context.get("invalid_map_initial") == true
		if context.get("headless") != true:
			ops.append(["show_error", "@map.invalid"])
			ops.append(["post_menu"])
			invalid = true
		return {"ops": ops, "invalid_map": invalid, "generating": false, "state_map": context.get("state_map_initial"), "throws": false, "error": null}
	var invalid_map: bool = false
	var headless: bool = context.get("headless") == true
	if not headless:
		if int(context.get("default_team_cores", 0)) == 0 and check_rules.get("pvp") != true:
			invalid_map = true
			ops.append(["show_error", "map.nospawn:" + str(check_rules.get("default_team_colored"))])
		elif check_rules.get("pvp") == true:
			if int(context.get("active_has_core_count", 0)) < 2:
				invalid_map = true
				ops.append(["show_error", "@map.nospawn.pvp"])
		elif check_rules.get("attack_mode") == true:
			invalid_map = context.get("wave_team_no_cores") == true
			if invalid_map:
				ops.append(["show_error", "map.nospawn.attack:" + str(check_rules.get("wave_team_colored"))])
	else:
		invalid_map = context.get("any_active_has_core") != true
		if invalid_map:
			return {"ops": ops, "invalid_map": true, "generating": context.get("generating_initial") == true, "state_map": map, "throws": true, "error": "Map has no cores!"}
	if invalid_map:
		ops.append(["post_menu"])
	return {"ops": ops, "invalid_map": invalid_map, "generating": context.get("generating_initial") == true, "state_map": map, "throws": false, "error": null}


# World.addDarkness(Tiles) (N2715, World.java:395-446):
# grid descriptor frame -- width/height plus the
# row-major darkened flags and the initial tile
# data bytes; GD returns a NEW data Array, the
# inputs are never mutated. darkRadius is the
# Vars constant 4. Darkened tiles start at 4,
# then four erosion passes: a tile drops by one
# when any in-bounds d4 neighbor is darker
# (strictly smaller), floored at 0, double
# buffered so a pass reads only the previous
# pass. Finally darkened tiles take their dark
# value, and a tile still at 4 whose in-bounds
# neighbors are all darkened-at-4 (or which has
# no in-bounds neighbor at all) is promoted to
# 5 -- note the full check also runs on
# non-darkened tiles, but a non-darkened tile
# with any in-bounds neighbor can never be
# full. After filterContext (337), before
# getWallDarkness (449).
static func source_world_add_darkness_state(width: int, height: int, darkened: Array, data: Array) -> Dictionary:
	var dark: Array = []
	dark.resize(width * height)
	for i in range(width * height):
		dark[i] = 4 if bool(darkened[i]) else 0
	var write_buffer: Array = []
	write_buffer.resize(width * height)
	var d4: Array = [[1, 0], [0, 1], [-1, 0], [0, -1]]
	for iteration in range(4):
		for y in range(height):
			for x in range(width):
				var idx: int = y * width + x
				var min_found: bool = false
				for point in d4:
					var new_x: int = x + int(point[0])
					var new_y: int = y + int(point[1])
					if new_x >= 0 and new_x < width and new_y >= 0 and new_y < height and int(dark[new_y * width + new_x]) < int(dark[idx]):
						min_found = true
						break
				write_buffer[idx] = maxi(0, int(dark[idx]) - (1 if min_found else 0))
		dark = write_buffer.duplicate()
	var result: Array = data.duplicate()
	for y in range(height):
		for x in range(width):
			var idx: int = y * width + x
			if bool(darkened[idx]):
				result[idx] = wrapi(int(dark[idx]), -128, 128)
			if int(dark[idx]) == 4:
				var full: bool = true
				for point in d4:
					var px: int = x + int(point[0])
					var py: int = y + int(point[1])
					if px >= 0 and px < width and py >= 0 and py < height and not (bool(darkened[idx]) and int(dark[py * width + px]) == 4):
						full = false
						break
				if full:
					result[idx] = 5
	return {"data": result}

# World.getWallDarkness(Tile) (N2715,
# World.java:449-463): same grid descriptor
# frame as addDarkness plus the tile coords and
# its own darkened flag. A non-darkened tile is
# 0. A darkened tile scans the darkRadius (4)
# square around itself, cx outer / cy inner,
# for the nearest non-darkened in-bounds tile
# by Manhattan distance (rawTile is only read
# after the in-bounds guard, so out-of-bounds
# never throws); the result is that distance
# minus one, floored at 0, capped at 4 when no
# open tile is inside the square. After
# addDarkness (395), before raycastEachWorld
# (533).
static func source_world_get_wall_darkness_state(width: int, height: int, darkened: Array, x: int, y: int, is_darkened: bool) -> Dictionary:
	if not is_darkened:
		return {"wall_darkness": 0}
	var min_dst: int = 5
	for cx in range(x - 4, x + 5):
		for cy in range(y - 4, y + 5):
			if cx >= 0 and cx < width and cy >= 0 and cy < height and not bool(darkened[cy * width + cx]):
				min_dst = mini(min_dst, absi(cx - x) + absi(cy - y))
	return {"wall_darkness": wrapi(maxi(min_dst - 1, 0), -128, 128)}

# World.checkMapArea(int, int, int, int)
# (N2749, World.java:465-477): disabled
# autoResetEnabled buildings outside the map
# area are re-enabled; Rect.contains is
# inclusive on both edges. checkAllowUpdate
# runs for every building in team/building
# visited order, modelled as ops; inputs are
# never mutated. After getWallDarkness (449),
# before raycastEachWorld (533).
static func source_world_check_map_area_state(x: int, y: int, w: int, h: int, teams: Array) -> Dictionary:
	var out_teams: Array = []
	var ops: Array = []
	for t in range(teams.size()):
		var out_buildings: Array = []
		var buildings: Array = teams[t]
		for b in range(buildings.size()):
			var build: Dictionary = buildings[b].duplicate()
			var px: int = build.get("tile_x", 0)
			var py: int = build.get("tile_y", 0)
			var contains: bool = x <= px and x + w >= px and y <= py and y + h >= py
			if not bool(build.get("enabled", false)) and bool(build.get("auto_reset_enabled", false)) and not contains:
				build["enabled"] = true
			out_buildings.append(build)
			ops.append(["check_allow_update", t, b])
		out_teams.append(out_buildings)
	return {"teams": out_teams, "ops": ops}

# World.getDarkness(int, int) (World.java:
# 480-531, N2838): entity descriptor frame --
# rules flags, limit rect, sector geometry and
# the noise/distance callee values precomputed
# in context. Border leg: edgeBlend 2, edge
# distance to the map or limit rect, darkness
# (2 - edgeDst) * 2 when edgeDst <= 2. Sector
# leg only for a preset-less sector: polygon
# step/prev/next from corners, raw distance
# over sqrt3 minus 1 plus both noises, circle
# distance truncated toward zero, only a
# positive value raises darkness. Darkened
# tile data max-combined last. After
# checkMapArea (465), before raycastEachWorld.
static func source_world_get_darkness_state(x: int, y: int, context: Dictionary) -> Dictionary:
	var dark: float = 0.0
	var edge_dst: Variant = null
	var circle_dst: Variant = null
	var border_evaluated: bool = context.get("border_darkness") == true
	if border_evaluated:
		var edge_blend: int = 2
		var width: int = int(context.get("tiles_width", 0))
		var height: int = int(context.get("tiles_height", 0))
		if context.get("limit_map_area") != true:
			edge_dst = mini(x, mini(y, mini(-(x - (width - 1)), -(y - (height - 1)))))
		else:
			var limit_x: int = int(context.get("limit_x", 0))
			var limit_y: int = int(context.get("limit_y", 0))
			edge_dst = mini(x - limit_x, mini(y - limit_y, mini(-(x - (limit_x + int(context.get("limit_width", 0)) - 1)), -(y - (limit_y + int(context.get("limit_height", 0)) - 1)))))
		if int(edge_dst) <= edge_blend:
			dark = maxf(float(edge_blend - int(edge_dst)) * (4.0 / float(edge_blend)), dark)
	var sector_evaluated: bool = context.get("has_sector") == true and context.get("preset_present") != true
	if sector_evaluated:
		var circle_blend: int = 5
		var offset: float = float(context.get("rect_rotation", 0.0)) + 90.0
		var angle: float = float(context.get("angle_to_center", 0.0)) + offset
		var sides: int = int(context.get("corners", 1))
		var step: float = 360.0 / float(sides)
		var prev: float = floorf(angle / step + 0.5) * step
		var length: float = float(context.get("sector_size", 0.0)) / 2.0
		var raw_dst: float = float(context.get("distance_line_point", 0.0)) / sqrt(3.0) - 1.0
		raw_dst += float(context.get("noise_1", 0.0)) + float(context.get("noise_2", 0.0))
		circle_dst = int(raw_dst - (length - float(circle_blend)))
		if int(circle_dst) > 0:
			dark = maxf(float(int(circle_dst)), dark)
	var tile_evaluated: bool = context.get("tile_present") == true and context.get("tile_darkened") == true
	if tile_evaluated:
		dark = maxf(dark, float(int(context.get("tile_data", 0))))
	return {"darkness": dark, "edge_dst": edge_dst, "circle_dst": circle_dst, "border_evaluated": border_evaluated, "sector_evaluated": sector_evaluated, "tile_evaluated": tile_evaluated}


# World.raycastEachWorld(float, float, float,
# float, Raycaster) (N2715, World.java:533-535):
# the frame carries the four tile coords
# precomputed -- the toTile callee body is a
# twin via N918 and is NOT ported here -- plus
# the accept list (the tiles where the
# Raycaster returns true). Delegates to
# raycastEach of this same slot. After
# getWallDarkness (449), before raycastEach
# (537).
static func source_world_raycast_each_world_state(tile_x0: int, tile_y0: int, tile_x1: int, tile_y1: int, accept: Array) -> Dictionary:
	return source_world_raycast_each_state(tile_x0, tile_y0, tile_x1, tile_y1, accept)

# World.raycastEach(int, int, int, int,
# Raycaster) (N2715, World.java:537-557):
# Bresenham walk; the accept list stands in for
# the Raycaster callback (never invoked) and GD
# returns the visited tiles in walk order. The
# accept check runs BEFORE the endpoint check
# each step, so an accepting tile -- including
# the endpoint and the start -- is visited and
# then stops the walk. After raycastEachWorld
# (533), before raycast (559).
static func source_world_raycast_each_state(x1: int, y1: int, x2: int, y2: int, accept: Array) -> Dictionary:
	var visited: Array = []
	var x: int = x1
	var dx: int = absi(x2 - x)
	var sx: int = 1 if x < x2 else -1
	var y: int = y1
	var dy: int = absi(y2 - y)
	var sy: int = 1 if y < y2 else -1
	var err: int = dx - dy
	while true:
		visited.append([x, y])
		if accept.has([x, y]):
			break
		if x == x2 and y == y2:
			break
		var e2: int = 2 * err
		if e2 > -dy:
			err -= dy
			x += sx
		if e2 < dx:
			err += dx
			y += sy
	return {"visited": visited}

# World.raycast(int, int, int, int, Raycaster)
# (N2715, World.java:559-579): the same
# Bresenham walk as raycastEach, returning
# whether any visited tile accepted; the
# envelope also carries the visited list as
# frame evidence. Accept is checked before the
# endpoint, so accepting the endpoint or the
# single start tile returns true. After
# raycastEach (537), before makeSectorContext
# (581).
static func source_world_raycast_state(x1: int, y1: int, x2: int, y2: int, accept: Array) -> Dictionary:
	var visited: Array = []
	var x: int = x1
	var dx: int = absi(x2 - x)
	var sx: int = 1 if x < x2 else -1
	var y: int = y1
	var dy: int = absi(y2 - y)
	var sy: int = 1 if y < y2 else -1
	var err: int = dx - dy
	while true:
		visited.append([x, y])
		if accept.has([x, y]):
			return {"visited": visited, "accepted": true}
		if x == x2 and y == y2:
			return {"visited": visited, "accepted": false}
		var e2: int = 2 * err
		if e2 > -dy:
			err = err - dy
			x = x + sx
		if e2 < dx:
			err = err + dx
			y = y + sy
	return {"visited": visited, "accepted": false}

# World.makeSectorContext(Sector) (N2613, World.java:581-582):
#     public WorldContext makeSectorContext(Sector sector){
#         return new Context(sector);
#     }
# A pure factory: the declared return type is
# the WorldContext interface but the body
# builds the base Context (World.java:585) --
# the dict model is {"kind": "sector",
# "sector": id}, NOT the filter kind. The
# frame carries the Sector as its id int (the
# C8-25 F19 design). After filterContext
# (337) in Java order.
static func source_world_make_sector_context_state(sector_id: int) -> Dictionary:
	return {"context": {"kind": "sector", "sector": sector_id}}

# World.Context.tile(int) (World.java:595-597,
# N2737): Frame: Tiles backing array plus index;
# GD does the raw array lookup itself (geti is
# array[idx], no clamping), out-of-bounds is the
# throws leg, a null slot passes through. After
# makeSectorContext (581), before Context.resize
# (600).
static func source_world_context_tile_state(tiles: Array, index: int) -> Dictionary:
	if index < 0 or index >= tiles.size():
		return {"tile": null, "throws": true}
	return {"tile": tiles[index], "throws": false}

# World.Context.resize(int, int)
# (World.java:600-602, N2737): Frame: width/height
# plus Tiles descriptor; forwards to the outer
# resize sibling already ported, envelope wrapped
# with the delegate tag. Before
# Context.isGenerating (612).
static func source_world_context_resize_state(width: int, height: int, tiles: Dictionary) -> Dictionary:
	return {"delegate": "world_resize", "result": source_world_resize_state(width, height, tiles)}

# World.Context.create(int, int, int, int, int)
# (World.java:605-609, N2812): fresh tile descriptor with
# short-narrowed x/y, stored at the raw y*width+x index
# with no bounds check -- x past the width wraps into
# the next row, an out-of-range index throws and the
# tile is not stored. Input array never mutated. After
# Context.resize (600), before Context.isGenerating
# (612), Java order.
static func source_world_context_create_state(tiles: Array, width: int, x: int, y: int, floor_id: int, overlay_id: int, wall_id: int) -> Dictionary:
	var tile: Dictionary = {"x": wrapi(x, -32768, 32768), "y": wrapi(y, -32768, 32768), "floor_id": floor_id, "overlay_id": overlay_id, "wall_id": wall_id}
	var index := y * width + x
	if index < 0 or index >= tiles.size():
		return {"tiles": tiles, "tile": tile, "index": index, "throws": true, "error": "ArrayIndexOutOfBoundsException: Index " + str(index) + " out of bounds for length " + str(tiles.size())}
	var stored: Array = tiles.duplicate()
	stored[index] = tile
	return {"tiles": stored, "tile": tile, "index": index, "throws": false, "error": null}

# World.Context.isGenerating() (N2628, World.java:612-613):
#     private class Context implements WorldContext{
#         @Override
#         public boolean isGenerating(){
#             return World.this.isGenerating();
#         }
# A method of the inner Context class
# (World.java:585), NOT the outer
# World.isGenerating() (World.java:248,
# ported N2580) -- C8-18 decided the inner
# method is its own slot with its own
# java_method. The body delegates to the
# outer isGenerating, so the frame carries
# the generating bool precomputed. After
# makeSectorContext (581) in Java order.
static func source_world_context_is_generating_state(generating: bool) -> Dictionary:
	return {"is_generating": generating}

# World.Context.begin() (World.java:617-619,
# N2737): Frame: no inputs; calls the beginMapLoad
# sibling of this slice and wraps its envelope
# with the delegate tag. After
# Context.isGenerating (612), before Context.end
# (622).
static func source_world_context_begin_state() -> Dictionary:
	var sibling: Dictionary = source_world_begin_map_load_state()
	return {"delegate": "begin_map_load", "generating": sibling.get("generating"), "event": sibling.get("event")}

# World.Context.end() (World.java:622-624, N2737):
# Frame: no inputs; endMapLoad delegate descriptor
# only, callee body stays unported. Before
# Context.getSector (628).
static func source_world_context_end_state() -> Dictionary:
	return {"delegate": "end_map_load"}

# World.Context.getSector() (N2628, World.java:628-629):
#     private class Context implements WorldContext{
#         @Nullable
#         @Override
#         public Sector getSector(){
#             return sector;
#         }
# A field getter of the inner Context class:
# the sector the context was built from (by
# makeSectorContext/filterContext). The Sector
# travels as its id int, or null when the
# context has no sector (the @Nullable
# contract) -- Variant because it may be
# null. After Context.isGenerating (612)
# in Java order.
static func source_world_context_get_sector_state(sector_id) -> Dictionary:
	return {"sector": sector_id}

# World.FilterContext.end() (World.java:642-646,
# N2737): Frame: no inputs; ordered op list
# apply_filters then super_end (filters BEFORE
# the super endMapLoad leg) plus the delegate of
# the super leg. After Context.getSector (628).
static func source_world_filter_context_end_state() -> Dictionary:
	return {"ops": ["apply_filters", "super_end"], "delegate": "end_map_load"}

# World.FilterContext.applyFilters() (N2749,
# World.java:648-661): empty filter list
# creates no input and emits no ops; otherwise
# per filter, in order: randomize, input.begin
# with the outer width()/height(), apply. The
# abstract apply bodies are callee-result
# descriptors, not ported here. After
# FilterContext.end (642) in Java order.
static func source_world_filter_context_apply_filters_state(filters: Array, width: int, height: int) -> Dictionary:
	if filters.is_empty():
		return {"ops": [], "input_created": false}
	var ops: Array = []
	for filter in filters:
		ops.append(["randomize", filter])
		ops.append(["begin", width, height])
		ops.append(["apply", filter])
	return {"ops": ops, "input_created": true}
