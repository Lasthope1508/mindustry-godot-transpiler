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
