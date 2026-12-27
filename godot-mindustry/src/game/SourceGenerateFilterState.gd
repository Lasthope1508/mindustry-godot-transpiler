extends RefCounted
class_name SourceGenerateFilterState

# GenerateFilter.apply(Tiles, GenerateInput) (N2728,
# GenerateFilter.java:20-54): the two-branch tile
# application. The abstract per-tile apply(GenerateInput)
# is NOT ported -- the frame carries its precomputed
# result per tile (subclass behavior stays out of scope).
# Buffered: every result is first packed into a long
# buffer (PackTile struct: short block at bits 0..15,
# floor 16..31, overlay 32..47, per StructProcess),
# then decoded back through the content table keyed by
# the sign-extended short id; packedData is NOT written.
# Unbuffered: results apply in place and packedData is
# always written. Both branches set floor/overlay only
# when the new floor is a Floor, swap a needs-surface
# ore overlay for air when the floor has no surface,
# and set the block only when neither the current nor
# the new block is synthetic. First function in the
# file (Java line 20, before simpleName at 76).
static func source_generate_filter_apply_tiles_state(buffered: bool, width: int, height: int, tiles: Array, apply_results: Array, content: Dictionary, air_name: String) -> Dictionary:
	var out_tiles: Array = []
	var buffer: Array = []
	if buffered:
		var count: int = width * height
		for i in count:
			var r: Dictionary = apply_results[i]
			buffer.append((int(r.get("block_id")) & 0xFFFF) | ((int(r.get("floor_id")) & 0xFFFF) << 16) | ((int(r.get("overlay_id")) & 0xFFFF) << 32))
		for i in count:
			var b: int = buffer[i]
			var block: Dictionary = content.get(wrapi(b & 0xFFFF, -32768, 32768))
			var floorb: Dictionary = content.get(wrapi((b >> 16) & 0xFFFF, -32768, 32768))
			var overlay: Dictionary = content.get(wrapi((b >> 32) & 0xFFFF, -32768, 32768))
			var tile: Dictionary = tiles[i].duplicate()
			if floorb.get("is_floor"):
				tile["floor"] = floorb.get("name")
				tile["overlay"] = air_name if (not floorb.get("has_surface") and overlay.get("needs_surface") and overlay.get("is_ore")) else overlay.get("name")
			if not tile.get("block_synthetic") and not block.get("synthetic"):
				tile["block"] = block.get("name")
				tile["block_synthetic"] = block.get("synthetic")
			out_tiles.append(tile)
	else:
		for i in tiles.size():
			var r: Dictionary = apply_results[i]
			var tile: Dictionary = tiles[i].duplicate()
			if r.get("floor_is_floor"):
				tile["floor"] = r.get("floor")
				tile["overlay"] = air_name if (not r.get("floor_has_surface") and r.get("overlay_needs_surface") and r.get("overlay_is_ore")) else r.get("overlay")
			if not tile.get("block_synthetic") and not r.get("block_synthetic"):
				tile["block"] = r.get("block")
				tile["block_synthetic"] = r.get("block_synthetic")
			tile["packed_data"] = r.get("packed_data")
			out_tiles.append(tile)
	return {"tiles": out_tiles, "buffer": buffer}

# GenerateFilter.apply(GenerateInput) (N2816,
# GenerateFilter.java:71): the empty base default,
# called per tile by apply(Tiles, GenerateInput)
# (ported N2728). Base changes no input field and a
# null input does not throw; subclasses override to
# apply the actual filter. Distinct overload from the
# N2728 apply(Tiles, GenerateInput).
static func source_generate_filter_apply_state(input: Variant) -> Dictionary:
	return {"ops": [], "input": input}

# GenerateFilter.simpleName() (N2613, GenerateFilter.java:76-79):
#     public String simpleName(){
#         Class c = getClass();
#         if(c.isAnonymousClass()) c = c.getSuperclass();
#         return c.getSimpleName().toLowerCase().replace("filter", "");
#     }
# GD has no Java reflection: the frame carries
# the runtime class simple name, the anonymous
# flag and the superclass simple name already
# read. Java String.replace removes EVERY
# occurrence and GD String.replace does the
# same. First of the two N2613 GenerateFilter
# methods, before name() and isBuffered() in
# Java order (76 < 83 < 97).
static func source_generate_filter_simple_name_state(class_name_value: String, is_anonymous: bool, superclass_name: String) -> Dictionary:
	return {"simple_name": (superclass_name if is_anonymous else class_name_value).to_lower().replace("filter", "")}

# GenerateFilter.name() (N2613, GenerateFilter.java:83-84):
#     public String name(){
#         return Core.bundle.get("filter." + simpleName());
#     }
# The bundle lookup is precomputed: the frame
# carries simpleName() (ported just above) and
# the resolved bundle value. Second of the two
# N2613 GenerateFilter methods, before
# isBuffered() in Java order.
static func source_generate_filter_name_state(simple_name: String, localized: String) -> Dictionary:
	return {"name": localized}

# GenerateFilter.isBuffered() (N2591, GenerateFilter.java:97-99):
#     public boolean isBuffered(){
#         return false;
#     }
# A trivial-default constant: this filter
# needs NO read/write buffer. The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the first
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_generate_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": false}

# BlendFilter.isBuffered() (N2591, BlendFilter.java:24-26):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the second
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_blend_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# DistortFilter.isBuffered() (N2591, DistortFilter.java:19-21):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the third
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_distort_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# MedianFilter.isBuffered() (N2591, MedianFilter.java:26-28):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the fourth
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_median_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# OreMedianFilter.isBuffered() (N2591, OreMedianFilter.java:26-28):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the fifth
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_ore_median_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# GenerateFilter.isPost() (N2592, GenerateFilter.java:102-104):
#     public boolean isPost(){
#         return false;
#     }
# A trivial-default constant: this filter
# can be used at any generation stage -- it is
# NOT post-only. The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the sixth
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2), after the
# isBuffered family; later GenerateFilter
# slices append after isPost in Java order.
static func source_generate_filter_is_post_state() -> Dictionary:
	return {"is_post": false}


# CoreSpawnFilter.isPost() (N2592, CoreSpawnFilter.java:44-46):
#     public boolean isPost(){
#         return true;
#     }
# A trivial-default constant: this filter
# can *only* be used while generating the map
# (e.g. is not undoable). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the seventh
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2); later
# GenerateFilter slices append after isPost in Java order.
static func source_core_spawn_filter_is_post_state() -> Dictionary:
	return {"is_post": true}


# EnemySpawnFilter.isPost() (N2592, EnemySpawnFilter.java:44-46):
#     public boolean isPost(){
#         return true;
#     }
# A trivial-default constant: this filter
# can *only* be used while generating the map
# (e.g. is not undoable). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the eighth
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2); later
# GenerateFilter slices append after isPost in Java order.
static func source_enemy_spawn_filter_is_post_state() -> Dictionary:
	return {"is_post": true}


# LogicFilter.isPost() (N2592, LogicFilter.java:48-50):
#     public boolean isPost(){
#         return true;
#     }
# A trivial-default constant: this filter
# can *only* be used while generating the map
# (e.g. is not undoable). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the ninth
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2); later
# GenerateFilter slices append after isPost in Java order.
static func source_logic_filter_is_post_state() -> Dictionary:
	return {"is_post": true}


# RandomItemFilter.isPost() (N2592, RandomItemFilter.java:32-34):
#     public boolean isPost(){
#         return true;
#     }
# A trivial-default constant: this filter
# can *only* be used while generating the map
# (e.g. is not undoable). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the tenth
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2); later
# GenerateFilter slices append after isPost in Java order.
static func source_random_item_filter_is_post_state() -> Dictionary:
	return {"is_post": true}


# SpawnPathFilter.isPost() (N2592, SpawnPathFilter.java:69-71):
#     public boolean isPost(){
#         return true;
#     }
# A trivial-default constant: this filter
# can *only* be used while generating the map
# (e.g. is not undoable). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the eleventh
# function in this file -- the GenerateFilter
# isPost home (draft C8-23 §2); later
# GenerateFilter slices append after isPost in Java order.
static func source_spawn_path_filter_is_post_state() -> Dictionary:
	return {"is_post": true}

# MirrorFilter.left(Vec2, Vec2, Vec2) (N2613, MirrorFilter.java:92-93):
#     boolean left(Vec2 a, Vec2 b, Vec2 c){
#         return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));
#     }
# A package-private pure cross-product test:
# c is left of the directed line a->b exactly
# when (b-a) x (c-a) > 0. The comparison is
# strict -- a collinear c is NOT left. The
# frame carries the six coordinates as floats.
# MirrorFilter has no earlier function in this
# file, so left() appends at the end.
static func source_mirror_filter_left_state(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> Dictionary:
	return {"left": (bx - ax) * (cy - ay) > (by - ay) * (cx - ax)}

# BlendFilter.options() (N2642, BlendFilter.java:14-21):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = f, 1f, 10f),
#             new BlockOption("block", () -> block, b -> block = b, anyOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, anyOptional),
#             new BlockOption("ignore", () -> ignore, b -> ignore = b, anyOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/block/floor/ignore values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); a BlockOption filter predicate travels by name ("anyOptional").
# Descriptor order follows the Java declaration order.
static func source_blend_filter_options_state(radius: float, block_name: String, floor_name: String, ignore_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "radius", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": radius, "int": false, "display": true},
		{"kind": "block", "name": "block", "value": block_name, "filter": "anyOptional"},
		{"kind": "block", "name": "floor", "value": floor_name, "filter": "anyOptional"},
		{"kind": "block", "name": "ignore", "value": ignore_name, "filter": "anyOptional"},
	]}

# ClearFilter.options() (N2642, ClearFilter.java:15-20):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("replacement", () -> replace, b -> replace = b, anyOptional),
#             new BlockOption("ignore", () -> ignore, b -> ignore = b, anyOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current target/replacement/ignore block names precomputed; BlockOption filter predicates travel by name ("anyOptional").
# Descriptor order follows the Java declaration order.
static func source_clear_filter_options_state(target_name: String, replacement_name: String, ignore_name: String) -> Dictionary:
	return {"options": [
		{"kind": "block", "name": "target", "value": target_name, "filter": "anyOptional"},
		{"kind": "block", "name": "replacement", "value": replacement_name, "filter": "anyOptional"},
		{"kind": "block", "name": "ignore", "value": ignore_name, "filter": "anyOptional"},
	]}

# CoreSpawnFilter.options() (N2671, CoreSpawnFilter.java:15-19):
#     public FilterOption[] options(){
#         //disabled until necessary
#         return new FilterOption[]{};
#     }
# The amount SliderOption is commented out in Java, so this
# is a pure empty-array constant -- no UI callback frame.
# GD returns a fresh empty Array each call (Java allocates
# a new array per call). Options family in alphabetical
# filter order, between ClearFilter and DistortFilter.
static func source_core_spawn_filter_options_state() -> Dictionary:
	return {"options": []}

# DistortFilter.options() (N2642, DistortFilter.java:11-16):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 200f),
#             new SliderOption("mag", () -> mag, f -> mag = f, 0.5f, 100f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current scl/mag values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); the return literal is SliderOption[] but the declared return type is FilterOption[].
# Descriptor order follows the Java declaration order.
static func source_distort_filter_options_state(scl: float, mag: float) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "scale", "min": 1.0, "max": 200.0, "step": (200.0 - 1.0) / 200.0, "value": scl, "int": false, "display": true},
		{"kind": "slider", "name": "mag", "min": 0.5, "max": 100.0, "step": (100.0 - 0.5) / 200.0, "value": mag, "int": false, "display": true},
	]}

# EnemySpawnFilter.options() (N2642, EnemySpawnFilter.java:14-17):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("amount", () -> amount, f -> amount = (int)f, 1, 10).display()
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current amount precomputed. The .display() call is a no-op in effect: SliderOption.display defaults to true (FilterOption.java); the int setter casts with (int)f, recorded as "int": true in the descriptor.
# Descriptor order follows the Java declaration order.
static func source_enemy_spawn_filter_options_state(amount: int) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "amount", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": amount, "int": true, "display": true},
	]}

# LogicFilter.options() (N2873, LogicFilter.java:18-32):
# anonymous code FilterOption then ToggleOption loop.
# Descriptor frame: pencil button (iconSmall, pad 4,
# margin 12), dialog args code/null/true + code setter,
# label @filter.option.code; toggle carries loop value.
static func source_logic_filter_options_state(code: Variant, loop: bool) -> Dictionary:
	return {"options": [
		{"kind": "custom", "button_icon": "pencil", "icon_size": "iconSmall", "pad": 4, "margin": 12.0, "dialog_code": code, "dialog_executor": null, "dialog_flag": true, "dialog_setter": "set_code", "label": "@filter.option.code"},
		{"kind": "toggle", "name": "loop", "value": loop},
	], "count": 2}

# MedianFilter.options() (N2642, MedianFilter.java:18-23):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = f, 1f, 10f),
#             new SliderOption("percentile", () -> percentile, f -> percentile = f, 0f, 1f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/percentile values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); the return literal is SliderOption[] but the declared return type is FilterOption[].
# Descriptor order follows the Java declaration order.
static func source_median_filter_options_state(radius: float, percentile: float) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "radius", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": radius, "int": false, "display": true},
		{"kind": "slider", "name": "percentile", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": percentile, "int": false, "display": true},
	]}

# MirrorFilter.options() (N2642, MirrorFilter.java:20-24):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("angle", () -> angle, f -> angle = (int)f, 0, 360, 15),
#             new ToggleOption("rotate", () -> rotate, f -> rotate = f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current angle/rotate values precomputed. The angle slider uses the 6-arg SliderOption constructor with explicit step 15 and an int setter; the rotate ToggleOption carries no display/min/max fields.
# Descriptor order follows the Java declaration order.
static func source_mirror_filter_options_state(angle: int, rotate: bool) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "angle", "min": 0.0, "max": 360.0, "step": 15.0, "value": angle, "int": true, "display": true},
		{"kind": "toggle", "name": "rotate", "value": rotate},
	]}

# NoiseFilter.options() (N2642, NoiseFilter.java:14-23):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, 0f, 1f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new SliderOption("tilt", () -> tilt, f -> tilt = f, -4f, 4f),
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("anyOptional" / "floorsOptional" / "wallsOptional").
# Descriptor order follows the Java declaration order.
static func source_noise_filter_options_state(scl: float, threshold: float, octaves: float, falloff: float, tilt: float, target_name: String, floor_name: String, wall_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "scale", "min": 1.0, "max": 500.0, "step": (500.0 - 1.0) / 200.0, "value": scl, "int": false, "display": true},
		{"kind": "slider", "name": "threshold", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": threshold, "int": false, "display": true},
		{"kind": "slider", "name": "octaves", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": octaves, "int": false, "display": true},
		{"kind": "slider", "name": "falloff", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": falloff, "int": false, "display": true},
		{"kind": "slider", "name": "tilt", "min": -4.0, "max": 4.0, "step": (4.0 - -4.0) / 200.0, "value": tilt, "int": false, "display": true},
		{"kind": "block", "name": "target", "value": target_name, "filter": "anyOptional"},
		{"kind": "block", "name": "floor", "value": floor_name, "filter": "floorsOptional"},
		{"kind": "block", "name": "wall", "value": wall_name, "filter": "wallsOptional"},
	]}

# OreFilter.options() (N2643, OreFilter.java:14-24):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, 0f, 1f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new SliderOption("tilt", () -> tilt, f -> tilt = f, -4f, 4f),
#             new BlockOption("ore", () -> ore, b -> ore = b, oresOnly),
#             new BlockOption("target", () -> target, b -> target = b, oresFloorsOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("oresOnly" / "oresFloorsOptional").
# Descriptor order follows the Java declaration order.
static func source_ore_filter_options_state(scl: float, threshold: float, octaves: float, falloff: float, tilt: float, ore_name: String, target_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "scale", "min": 1.0, "max": 500.0, "step": (500.0 - 1.0) / 200.0, "value": scl, "int": false, "display": true},
		{"kind": "slider", "name": "threshold", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": threshold, "int": false, "display": true},
		{"kind": "slider", "name": "octaves", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": octaves, "int": false, "display": true},
		{"kind": "slider", "name": "falloff", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": falloff, "int": false, "display": true},
		{"kind": "slider", "name": "tilt", "min": -4.0, "max": 4.0, "step": (4.0 - -4.0) / 200.0, "value": tilt, "int": false, "display": true},
		{"kind": "block", "name": "ore", "value": ore_name, "filter": "oresOnly"},
		{"kind": "block", "name": "target", "value": target_name, "filter": "oresFloorsOptional"},
	]}

# OreMedianFilter.options() (N2643, OreMedianFilter.java:18-23):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = f, 1f, 12f),
#             new SliderOption("percentile", () -> percentile, f -> percentile = f, 0f, 1f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/percentile values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); the return literal is SliderOption[] but the declared return type is FilterOption[].
# Descriptor order follows the Java declaration order.
static func source_ore_median_filter_options_state(radius: float, percentile: float) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "radius", "min": 1.0, "max": 12.0, "step": (12.0 - 1.0) / 200.0, "value": radius, "int": false, "display": true},
		{"kind": "slider", "name": "percentile", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": percentile, "int": false, "display": true},
	]}

# RandomItemFilter.options() (N2643, RandomItemFilter.java:14-16):
#     public FilterOption[] options(){
#         return new FilterOption[0];
#     }
# The method returns an empty FilterOption array -- the proof pins the empty Array; no field is read, so the function takes no inputs.
static func source_random_item_filter_options_state() -> Dictionary:
	return {"options": []}

# RiverNoiseFilter.options() (N2643, RiverNoiseFilter.java:14-26):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, -1f, 1f),
#             new SliderOption("threshold2", () -> threshold2, f -> threshold2 = f, -1f, 1f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("block", () -> block, b -> block = b, wallsOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("floor2", () -> floor2, b -> floor2 = b, floorsOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("anyOptional" / "wallsOptional" / "floorsOptional").
# Descriptor order follows the Java declaration order.
static func source_river_noise_filter_options_state(scl: float, threshold: float, threshold2: float, octaves: float, falloff: float, target_name: String, block_name: String, floor_name: String, floor2_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "scale", "min": 1.0, "max": 500.0, "step": (500.0 - 1.0) / 200.0, "value": scl, "int": false, "display": true},
		{"kind": "slider", "name": "threshold", "min": -1.0, "max": 1.0, "step": (1.0 - -1.0) / 200.0, "value": threshold, "int": false, "display": true},
		{"kind": "slider", "name": "threshold2", "min": -1.0, "max": 1.0, "step": (1.0 - -1.0) / 200.0, "value": threshold2, "int": false, "display": true},
		{"kind": "slider", "name": "octaves", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": octaves, "int": false, "display": true},
		{"kind": "slider", "name": "falloff", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": falloff, "int": false, "display": true},
		{"kind": "block", "name": "target", "value": target_name, "filter": "anyOptional"},
		{"kind": "block", "name": "block", "value": block_name, "filter": "wallsOptional"},
		{"kind": "block", "name": "floor", "value": floor_name, "filter": "floorsOptional"},
		{"kind": "block", "name": "floor2", "value": floor2_name, "filter": "floorsOptional"},
	]}

# ScatterFilter.options() (N2643, ScatterFilter.java:14-21):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("chance", () -> chance, f -> chance = f, 0f, 1f),
#             new BlockOption("flooronto", () -> flooronto, b -> flooronto = b, floorsOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("block", () -> block, b -> block = b, wallsOresOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("floorsOptional" / "wallsOresOptional").
# Descriptor order follows the Java declaration order.
static func source_scatter_filter_options_state(chance: float, flooronto_name: String, floor_name: String, block_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "chance", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": chance, "int": false, "display": true},
		{"kind": "block", "name": "flooronto", "value": flooronto_name, "filter": "floorsOptional"},
		{"kind": "block", "name": "floor", "value": floor_name, "filter": "floorsOptional"},
		{"kind": "block", "name": "block", "value": block_name, "filter": "wallsOresOptional"},
	]}

# SpawnPathFilter.options() (N2643, SpawnPathFilter.java:22-27):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = (int)f, 1, 20).display(),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOnly)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/block values precomputed. The radius slider uses the 5-arg SliderOption constructor (step defaults to (max - min) / 200) with an int setter and a .display() no-op (display defaults to true); the "wall" BlockOption uses the wallsOnly predicate.
# Descriptor order follows the Java declaration order.
static func source_spawn_path_filter_options_state(radius: int, block_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "radius", "min": 1.0, "max": 20.0, "step": (20.0 - 1.0) / 200.0, "value": radius, "int": true, "display": true},
		{"kind": "block", "name": "wall", "value": block_name, "filter": "wallsOnly"},
	]}

# TerrainFilter.options() (N2643, TerrainFilter.java:15-27):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("mag", () -> magnitude, f -> magnitude = f, 0f, 2f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, 0f, 1f),
#             new SliderOption("circle-scale", () -> circleScl, f -> circleScl = f, 0f, 3f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new SliderOption("tilt", () -> tilt, f -> tilt = f, -4f, 4f),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOnly)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("floorsOptional" / "wallsOnly"). The "mag" slider reads the magnitude field and "circle-scale" reads circleScl.
# Descriptor order follows the Java declaration order.
static func source_terrain_filter_options_state(scl: float, magnitude: float, threshold: float, circle_scl: float, octaves: float, falloff: float, tilt: float, floor_name: String, wall_name: String) -> Dictionary:
	return {"options": [
		{"kind": "slider", "name": "scale", "min": 1.0, "max": 500.0, "step": (500.0 - 1.0) / 200.0, "value": scl, "int": false, "display": true},
		{"kind": "slider", "name": "mag", "min": 0.0, "max": 2.0, "step": (2.0 - 0.0) / 200.0, "value": magnitude, "int": false, "display": true},
		{"kind": "slider", "name": "threshold", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": threshold, "int": false, "display": true},
		{"kind": "slider", "name": "circle-scale", "min": 0.0, "max": 3.0, "step": (3.0 - 0.0) / 200.0, "value": circle_scl, "int": false, "display": true},
		{"kind": "slider", "name": "octaves", "min": 1.0, "max": 10.0, "step": (10.0 - 1.0) / 200.0, "value": octaves, "int": false, "display": true},
		{"kind": "slider", "name": "falloff", "min": 0.0, "max": 1.0, "step": (1.0 - 0.0) / 200.0, "value": falloff, "int": false, "display": true},
		{"kind": "slider", "name": "tilt", "min": -4.0, "max": 4.0, "step": (4.0 - -4.0) / 200.0, "value": tilt, "int": false, "display": true},
		{"kind": "block", "name": "floor", "value": floor_name, "filter": "floorsOptional"},
		{"kind": "block", "name": "wall", "value": wall_name, "filter": "wallsOnly"},
	]}

# GenerateFilter.GenerateInput.set(int, int, Block,
# Block, Block, long) (N2719, GenerateFilter.java:
# 156-162): writes x, y, block, floor, overlay and
# packedData into the input state. Parameter order
# is block, floor, overlay -- floor is assigned
# first in Java but each field keeps its own
# parameter. Frame: the state Dictionary (width,
# height and buffer ride through unchanged) plus
# block descriptor name Strings or null. GD
# duplicates the state; the input is not mutated.
# Before set(Tile) (165) and tile (175) in Java
# order.
static func source_generate_input_set_state(state: Dictionary, x: int, y: int, block: Variant, floor: Variant, overlay: Variant, packed_data: int) -> Dictionary:
	var out: Dictionary = state.duplicate()
	out["floor"] = floor
	out["block"] = block
	out["overlay"] = overlay
	out["x"] = x
	out["y"] = y
	out["packed_data"] = packed_data
	return {"state": out}

# GenerateFilter.GenerateInput.set(Tile) (N2719,
# GenerateFilter.java:165-166): delegates into
# set/6 above with the tile x, y, block, floor,
# overlay and packed data -- note the delegate
# passes block before floor, matching set/6
# parameter order. Frame: the Tile descriptor
# precomputed with those six fields. Between
# set/6 (156) and tile (175) in Java order.
static func source_generate_input_set_tile_state(state: Dictionary, tile: Dictionary) -> Dictionary:
	return source_generate_input_set_state(state, tile.get("x"), tile.get("y"), tile.get("block"), tile.get("floor"), tile.get("overlay"), tile.get("packed_data"))

# GenerateFilter.GenerateInput.begin(int, int,
# TileProvider) (N2728, GenerateFilter.java:169-173):
# stores the tile buffer provider and the generation
# dimensions on the input state; every other field
# rides through unchanged. The buffer is an opaque
# token (the TileProvider itself is not ported).
# Between set(Tile) (165) and tile (175) in Java order.
static func source_generate_input_begin_state(state: Dictionary, width: int, height: int, buffer: Variant) -> Dictionary:
	var out: Dictionary = state.duplicate()
	out["buffer"] = buffer
	out["width"] = width
	out["height"] = height
	return {"state": out}

# GenerateFilter.GenerateInput.tile(float, float) (N2645, GenerateFilter.java:175-176):
#         Tile tile(float x, float y){
#             return buffer.get(Mathf.clamp((int)x, 0, width - 1), Mathf.clamp((int)y, 0, height - 1));
#         }
# Frame: buffer is the generation buffer (local generator data, NOT the live
# world -- the C8-27 section 0.1 tier rule); tiles arrive as ids in a flat
# row-major Array, so GD indexes buffer[y * width + x]. (int)x is a Java
# truncate-toward-zero cast and GD int() truncates the same way; negative
# coords clamp to 0 AFTER the cast. First of the six N2645 bundled methods,
# after the B9/B10 options() family.
static func source_generate_input_tile_state(buffer: Array, width: int, height: int, x: float, y: float) -> Dictionary:
	return {"tile": buffer[clampi(int(y), 0, height - 1) * width + clampi(int(x), 0, width - 1)]}

# BlendFilter.icon() (N2667, BlendFilter.java:29-30):
#     public char icon(){
#         return Iconc.blockSandFloor;
#     }
# Iconc.blockSandFloor is the generated char constant for codepoint 63102
# (U+F67E) -- icons.properties `63102=...|block-sand-floor-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63102), a real String (TYPE_STRING).
# First of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_blend_filter_icon_state() -> Dictionary:
	return {"icon": char(63102)}

# ClearFilter.icon() (N2667, ClearFilter.java:24-25):
#     public char icon(){
#         return Iconc.blockSnow;
#     }
# Iconc.blockSnow is the generated char constant for codepoint 63724
# (U+F8EC) -- icons.properties `63724=...|block-snow-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63724), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_clear_filter_icon_state() -> Dictionary:
	return {"icon": char(63724)}

# CoreSpawnFilter.icon() (N2667, CoreSpawnFilter.java:22-23):
#     public char icon(){
#         return Iconc.blockCoreShard;
#     }
# Iconc.blockCoreShard is the generated char constant for codepoint 63593
# (U+F869) -- icons.properties `63593=...|block-core-shard-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63593), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_core_spawn_filter_icon_state() -> Dictionary:
	return {"icon": char(63593)}

# DistortFilter.icon() (N2667, DistortFilter.java:24-25):
#     public char icon(){
#         return Iconc.blockTendrils;
#     }
# Iconc.blockTendrils is the generated char constant for codepoint 63685
# (U+F8C5) -- icons.properties `63685=...|block-tendrils-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63685), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_distort_filter_icon_state() -> Dictionary:
	return {"icon": char(63685)}

# EnemySpawnFilter.icon() (N2667, EnemySpawnFilter.java:21-22):
#     public char icon(){
#         return Iconc.blockSpawn;
#     }
# Iconc.blockSpawn is the generated char constant for codepoint 63743
# (U+F8FF) -- icons.properties `63743=...|block-spawn-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63743), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_enemy_spawn_filter_icon_state() -> Dictionary:
	return {"icon": char(63743)}

# GenerateFilter.icon() (N2667, GenerateFilter.java:87-88):
#     public char icon(){
#         return '\0';
#     }
# The base icon is the '\0' sentinel (no icon): the only
# consumer (MapGenerateDialog.java:349) renders it as the empty
# string (`icon == '\0' ? "" : icon + " "`). GD returns the
# empty String -- Godot replaces a NUL char with U+FFFD
# (verified live 2026-12-10: char(0) reads back as code
# 65533), so the sentinel must NOT travel as char(0).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_generate_filter_icon_state() -> Dictionary:
	return {"icon": ""}

# LogicFilter.icon() (N2667, LogicFilter.java:43-44):
#     public char icon(){
#         return Iconc.blockMicroProcessor;
#     }
# Iconc.blockMicroProcessor is the generated char constant for codepoint 63460
# (U+F7E4) -- icons.properties `63460=...|block-micro-processor-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63460), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_logic_filter_icon_state() -> Dictionary:
	return {"icon": char(63460)}

# MedianFilter.icon() (N2667, MedianFilter.java:31-32):
#     public char icon(){
#         return Iconc.blockSporePine;
#     }
# Iconc.blockSporePine is the generated char constant for codepoint 63711
# (U+F8DF) -- icons.properties `63711=...|block-spore-pine-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63711), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_median_filter_icon_state() -> Dictionary:
	return {"icon": char(63711)}

# MirrorFilter.icon() (N2667, MirrorFilter.java:28-29):
#     public char icon(){
#         return Iconc.blockMetalFloor5;
#     }
# Iconc.blockMetalFloor5 is the generated char constant for codepoint 63694
# (U+F8CE) -- icons.properties `63694=...|block-metal-floor-5-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63694), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_mirror_filter_icon_state() -> Dictionary:
	return {"icon": char(63694)}

# NoiseFilter.icon() (N2667, NoiseFilter.java:28-29):
#     public char icon(){
#         return Iconc.blockPebbles;
#     }
# Iconc.blockPebbles is the generated char constant for codepoint 63686
# (U+F8C6) -- icons.properties `63686=...|block-pebbles-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63686), a real String (TYPE_STRING).
# Next of the ten N2667 icon() methods, appended at the end of
# the file in draft order (Blend, Clear, CoreSpawn, Distort,
# EnemySpawn, Generate, Logic, Median, Mirror, Noise); the
# icon() family is new in this file.
static func source_noise_filter_icon_state() -> Dictionary:
	return {"icon": char(63686)}

# OreFilter.icon() (N2668, OreFilter.java:27-28):
#     public char icon(){
#         return Iconc.blockOreCopper;
#     }
# Iconc.blockOreCopper is the generated char constant for codepoint 63684
# (U+F8C4) -- icons.properties `63684=ore-copper|block-ore-copper-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63684), a real String (TYPE_STRING).
# First of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_ore_filter_icon_state() -> Dictionary:
	return {"icon": char(63684)}

# OreMedianFilter.icon() (N2668, OreMedianFilter.java:31-32):
#     public char icon(){
#         return Iconc.blockOreLead;
#     }
# Iconc.blockOreLead is the generated char constant for codepoint 63683
# (U+F8C3) -- icons.properties `63683=ore-lead|block-ore-lead-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63683), a real String (TYPE_STRING).
# Second of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_ore_median_filter_icon_state() -> Dictionary:
	return {"icon": char(63683)}

# RiverNoiseFilter.icon() (N2668, RiverNoiseFilter.java:29-30):
#     public char icon(){
#         return Iconc.blockShallowWater;
#     }
# Iconc.blockShallowWater is the generated char constant for codepoint 63741
# (U+F8FD) -- icons.properties `63741=shallow-water|block-shallow-water-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63741), a real String (TYPE_STRING).
# Third of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_river_noise_filter_icon_state() -> Dictionary:
	return {"icon": char(63741)}

# ScatterFilter.icon() (N2668, ScatterFilter.java:24-25):
#     public char icon(){
#         return Iconc.blockBoulder;
#     }
# Iconc.blockBoulder is the generated char constant for codepoint 63435
# (U+F7CB) -- icons.properties `63435=boulder|block-boulder-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63435), a real String (TYPE_STRING).
# Fourth of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_scatter_filter_icon_state() -> Dictionary:
	return {"icon": char(63435)}

# SpawnPathFilter.icon() (N2668, SpawnPathFilter.java:30-31):
#     public char icon(){
#         return Iconc.blockCoreZone;
#     }
# Iconc.blockCoreZone is the generated char constant for codepoint 63159
# (U+F6B7) -- icons.properties `63159=core-zone|block-core-zone-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63159), a real String (TYPE_STRING).
# Fifth of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_spawn_path_filter_icon_state() -> Dictionary:
	return {"icon": char(63159)}

# TerrainFilter.icon() (N2668, TerrainFilter.java:30-31):
#     public char icon(){
#         return Iconc.blockStoneWall;
#     }
# Iconc.blockStoneWall is the generated char constant for codepoint 63447
# (U+F7D7) -- icons.properties `63447=stone-wall|block-stone-wall-ui`, generated
# by AssetsProcess (kebabToCamel + strip 'Ui'). GD returns
# the one-char String char(63447), a real String (TYPE_STRING).
# Sixth and last of the six N2668 icon() methods, appended at the end of
# the file in draft order (Ore, OreMedian, RiverNoise, Scatter,
# SpawnPath, Terrain); the icon() family continues from N2667.
static func source_terrain_filter_icon_state() -> Dictionary:
	return {"icon": char(63447)}

# ClearFilter.apply(GenerateInput) (N2670, ClearFilter.java:29-48):
#     public void apply(GenerateInput in){
#         if(ignore != Blocks.air && (in.block == ignore || in.floor == ignore || in.overlay == ignore)) return;
#         if(in.block == target || in.floor == target || (target.isOverlay() && in.overlay == target)){
#             //special case: when air is the result, replace only the overlay or wall
#             if(replace == Blocks.air){
#                 if(in.overlay == target){
#                     in.overlay = Blocks.air;
#                 }else{
#                     in.block = Blocks.air;
#                 }
#             }else if(replace.isOverlay()){ //replace the best match based on type
#                 in.overlay = replace;
#             }else if(replace.isFloor()){
#                 in.floor = replace;
#             }else{
#                 in.block = replace;
#             }
#         }
#     }
# Blocks travel by name String (the options() precedent in this file);
# "air" is Blocks.air. target.isOverlay() / replace.isOverlay() /
# replace.isFloor() are live type tests, so the frame carries them
# precomputed as bools. First of the five N2670 apply() methods,
# appended at the end of the file in draft order (Clear, Blend,
# Median, OreMedian, Mirror), after the icon() family.
static func source_clear_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, target: String, replace: String, ignore: String, target_is_overlay: bool, replace_is_overlay: bool, replace_is_floor: bool) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	var out_overlay: String = in_overlay
	if ignore != "air" and (in_block == ignore or in_floor == ignore or in_overlay == ignore):
		return {"block": out_block, "floor": out_floor, "overlay": out_overlay}
	if in_block == target or in_floor == target or (target_is_overlay and in_overlay == target):
		if replace == "air":
			if in_overlay == target:
				out_overlay = "air"
			else:
				out_block = "air"
		elif replace_is_overlay:
			out_overlay = replace
		elif replace_is_floor:
			out_floor = replace
		else:
			out_block = replace
	return {"block": out_block, "floor": out_floor, "overlay": out_overlay}

# BlendFilter.apply(GenerateInput) (N2670, BlendFilter.java:34-60):
#     public void apply(GenerateInput in){
#         if(in.floor == block || block == Blocks.air || in.floor == ignore || (!floor.isFloor() && (in.block == block || in.block == ignore))) return;
#         int rad = (int)radius;
#         boolean found = false;
#         outer:
#         for(int x = -rad; x <= rad; x++){
#             for(int y = -rad; y <= rad; y++){
#                 if(x*x + y*y > rad*rad) continue;
#                 Tile tile = in.tile(in.x + x, in.y + y);
#                 if(tile.floor() == block || tile.block() == block || tile.overlay() == block){
#                     found = true;
#                     break outer;
#                 }
#             }
#         }
#         if(found){
#             if(!floor.isFloor()){
#                 in.block = floor;
#             }else{
#                 in.floor = floor;
#             }
#         }
#     }
# Java has a labeled break (outer:); GDScript has none, so the found
# flag plus an outer break after the inner loop is the equivalent.
# in.tile() clamps (GenerateInput.tile, N2645 precedent), so the
# frame carries the neighborhood as a Dictionary keyed "x,y" of
# {block, floor, overlay} name triples and GD clamps the lookup.
# floor.isFloor() is a live type test, carried precomputed.
# Second of the five N2670 apply() methods, after Clear.
static func source_blend_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, block: String, floor: String, ignore: String, floor_is_floor: bool, radius: float, in_x: int, in_y: int, width: int, height: int, neighborhood: Dictionary) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	var out_overlay: String = in_overlay
	if in_floor == block or block == "air" or in_floor == ignore or (not floor_is_floor and (in_block == block or in_block == ignore)):
		return {"block": out_block, "floor": out_floor, "overlay": out_overlay}
	var rad: int = int(radius)
	var found: bool = false
	for dx in range(-rad, rad + 1):
		for dy in range(-rad, rad + 1):
			if dx * dx + dy * dy > rad * rad:
				continue
			var tx: int = clampi(in_x + dx, 0, width - 1)
			var ty: int = clampi(in_y + dy, 0, height - 1)
			var tile: Dictionary = neighborhood.get("%d,%d" % [tx, ty], {})
			if tile.get("floor", "") == block or tile.get("block", "") == block or tile.get("overlay", "") == block:
				found = true
				break
		if found:
			break
	if found:
		if not floor_is_floor:
			out_block = floor
		else:
			out_floor = floor
	return {"block": out_block, "floor": out_floor, "overlay": out_overlay}

# MedianFilter.apply(GenerateInput) (N2670, MedianFilter.java:36-57):
#     public void apply(GenerateInput in){
#         int rad = (int)radius;
#         blocks.clear();
#         floors.clear();
#         for(int x = -rad; x <= rad; x++){
#             for(int y = -rad; y <= rad; y++){
#                 if(Mathf.dst2(x, y) > rad*rad) continue;
#                 Tile tile = in.tile(in.x + x, in.y + y);
#                 blocks.add(tile.block().id);
#                 floors.add(tile.floor().id);
#             }
#         }
#         floors.sort();
#         blocks.sort();
#         int floor = floors.get(Math.min((int)(floors.size * percentile), floors.size - 1)), block = blocks.get(Math.min((int)(blocks.size * percentile), blocks.size - 1));
#         in.floor = content.block(floor);
#         if(!content.block(block).synthetic() && !in.block.synthetic()) in.block = content.block(block);
#     }
# Java sorts by block ID (int), so the frame carries the neighborhood
# as {block_id, floor_id} int triples plus the id -> name and
# id -> synthetic lookups precomputed (content.block(id) is a live
# lookup). The static IntSeqs are cleared per call in Java; GD uses
# fresh local Arrays (no shared mutable state). The center tile is
# always in the circle, so both lists are non-empty. in.overlay is
# untouched and carried through. Third of the five N2670 apply()
# methods, after Blend.
static func source_median_filter_apply_state(in_block: String, in_block_synthetic: bool, in_overlay: String, radius: float, percentile: float, in_x: int, in_y: int, width: int, height: int, neighborhood: Dictionary, block_name_by_id: Dictionary, block_synthetic_by_id: Dictionary) -> Dictionary:
	var rad: int = int(radius)
	var block_ids: Array = []
	var floor_ids: Array = []
	for dx in range(-rad, rad + 1):
		for dy in range(-rad, rad + 1):
			if dx * dx + dy * dy > rad * rad:
				continue
			var tx: int = clampi(in_x + dx, 0, width - 1)
			var ty: int = clampi(in_y + dy, 0, height - 1)
			var tile: Dictionary = neighborhood.get("%d,%d" % [tx, ty], {})
			block_ids.append(int(tile.get("block_id", 0)))
			floor_ids.append(int(tile.get("floor_id", 0)))
	block_ids.sort()
	floor_ids.sort()
	var floor_index: int = mini(int(floor_ids.size() * percentile), floor_ids.size() - 1)
	var block_index: int = mini(int(block_ids.size() * percentile), block_ids.size() - 1)
	var out_floor: String = String(block_name_by_id.get(int(floor_ids[floor_index]), ""))
	var out_block: String = in_block
	if not bool(block_synthetic_by_id.get(int(block_ids[block_index]), false)) and not in_block_synthetic:
		out_block = String(block_name_by_id.get(int(block_ids[block_index]), ""))
	return {"block": out_block, "floor": out_floor, "overlay": in_overlay}

# OreMedianFilter.apply(GenerateInput) (N2670, OreMedianFilter.java:36-67):
#     public void apply(GenerateInput in){
#         if(in.overlay == Blocks.spawn) return;
#         int cx = (in.x / 2) * 2;
#         int cy = (in.y / 2) * 2;
#         if(in.overlay != Blocks.air){
#             if(!(in.tile(cx + 1, cy).overlay() == in.overlay && ... )){
#                 in.overlay = Blocks.air;
#             }
#         }
#         int rad = (int)radius;
#         blocks.clear();
#         for(int x = -rad; x <= rad; x++){
#             for(int y = -rad; y <= rad; y++){
#                 if(Mathf.dst2(x, y) > rad*rad) continue;
#                 Tile tile = in.tile(in.x + x, in.y + y);
#                 if(tile.overlay() != Blocks.spawn)
#                 blocks.add(tile.overlay().id);
#             }
#         }
#         blocks.sort();
#         int index = Math.min((int)(blocks.size * percentile), blocks.size - 1);
#         int overlay = blocks.get(index);
#         in.overlay = Vars.content.block(overlay);
#     }
# Overlay identity is by id (Java sorts overlay ids); the frame
# carries air/spawn ids, the neighborhood as {overlay_id, block_id}
# triples, and the id -> name / id -> static lookups precomputed.
# The 2x2 reset is implemented faithfully even though the median
# assignment afterwards always overwrites in.overlay -- in the
# original Java the reset is unobservable through the returned
# triple (see DEFERRED). The scan always finds at least the center
# tile (its overlay is not spawn past the early return), so the
# list is non-empty. Fourth of the five N2670 apply() methods,
# after Median.
static func source_ore_median_filter_apply_state(in_block: String, in_floor: String, in_overlay_id: int, in_x: int, in_y: int, width: int, height: int, radius: float, percentile: float, air_id: int, spawn_id: int, neighborhood: Dictionary, block_name_by_id: Dictionary, block_static_by_id: Dictionary) -> Dictionary:
	var out_overlay_id: int = in_overlay_id
	if in_overlay_id != spawn_id:
		var cx: int = (in_x / 2) * 2
		var cy: int = (in_y / 2) * 2
		var all_match: bool = true
		for pos in [[cx + 1, cy], [cx, cy], [cx + 1, cy + 1], [cx, cy + 1]]:
			var tx: int = clampi(int(pos[0]), 0, width - 1)
			var ty: int = clampi(int(pos[1]), 0, height - 1)
			var tile: Dictionary = neighborhood.get("%d,%d" % [tx, ty], {})
			if int(tile.get("overlay_id", -1)) != in_overlay_id or bool(block_static_by_id.get(int(tile.get("block_id", 0)), false)):
				all_match = false
				break
		if not all_match:
			out_overlay_id = air_id
		var rad: int = int(radius)
		var overlay_ids: Array = []
		for dx in range(-rad, rad + 1):
			for dy in range(-rad, rad + 1):
				if dx * dx + dy * dy > rad * rad:
					continue
				var tx2: int = clampi(in_x + dx, 0, width - 1)
				var ty2: int = clampi(in_y + dy, 0, height - 1)
				var tile2: Dictionary = neighborhood.get("%d,%d" % [tx2, ty2], {})
				var oid: int = int(tile2.get("overlay_id", -1))
				if oid != spawn_id:
					overlay_ids.append(oid)
		overlay_ids.sort()
		var index: int = mini(int(overlay_ids.size() * percentile), overlay_ids.size() - 1)
		out_overlay_id = int(overlay_ids[index])
	return {"block": in_block, "floor": in_floor, "overlay": String(block_name_by_id.get(out_overlay_id, ""))}

# MirrorFilter.apply(GenerateInput) (N2670, MirrorFilter.java:33-52):
#     public void apply(GenerateInput in){
#         v1.trnsExact(angle - 90, 1f);
#         v2.set(v1).scl(-1f);
#         v1.add(in.width/2f - 0.5f, in.height/2f - 0.5f);
#         v2.add(in.width/2f - 0.5f, in.height/2f - 0.5f);
#         v3.set(in.x, in.y);
#         if(!left(v1, v2, v3)){
#             mirror(in.width, in.height, v3, v1.x, v1.y, v2.x, v2.y);
#             Tile tile = in.tile(v3.x, v3.y);
#             in.floor = tile.floor();
#             if(!tile.block().synthetic()){
#                 in.block = tile.block();
#             }
#             in.overlay = tile.overlay();
#             in.packedData = tile.getPackedData();
#         }
#     }
# The left() test reuses the N2613 GD function
# source_mirror_filter_left_state (call-share, not re-registered).
# mirror() (MirrorFilter.java:71-81) is inlined below -- it is only
# ever called from apply(). trnsExact rotates (1,0) with double trig
# (Vec2.rotateRadExact uses Math.cos/Math.sin, not the Mathf table);
# GD cos/sin are double too, but the Java radians are float32
# ((angle-90) * 0.017453292f) while GD deg_to_rad is double -- a
# ~1e-8 approximation, noted in DEFERRED. The mirrored point is
# looked up through the clamped grid (GenerateInput.tile, N2645
# precedent). Fifth and last of the five N2670 apply() methods,
# after OreMedian.
static func source_mirror_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, in_packed_data: int, in_x: int, in_y: int, width: int, height: int, angle: int, rotate: bool, grid: Dictionary) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	var out_overlay: String = in_overlay
	var out_packed_data: int = in_packed_data
	var theta: float = deg_to_rad(float(angle - 90))
	var v1x: float = cos(theta)
	var v1y: float = sin(theta)
	var v2x: float = -v1x
	var v2y: float = -v1y
	var center_x: float = float(width) / 2.0 - 0.5
	var center_y: float = float(height) / 2.0 - 0.5
	v1x += center_x
	v1y += center_y
	v2x += center_x
	v2y += center_y
	var v3x: float = float(in_x)
	var v3y: float = float(in_y)
	if not bool(source_mirror_filter_left_state(v1x, v1y, v2x, v2y, v3x, v3y).get("left", false)):
		var mx: float = v3x
		var my: float = v3y
		if (width != height and angle % 90 != 0) or rotate:
			mx = float(width) - v3x - 1.0
			my = float(height) - v3y - 1.0
		else:
			var dx: float = v2x - v1x
			var dy: float = v2y - v1y
			var a: float = (dx * dx - dy * dy) / (dx * dx + dy * dy)
			var b: float = 2.0 * dx * dy / (dx * dx + dy * dy)
			mx = a * (v3x - v1x) + b * (v3y - v1y) + v1x
			my = b * (v3x - v1x) - a * (v3y - v1y) + v1y
		var tx: int = clampi(int(mx), 0, width - 1)
		var ty: int = clampi(int(my), 0, height - 1)
		var tile: Dictionary = grid.get("%d,%d" % [tx, ty], {})
		out_floor = String(tile.get("floor", in_floor))
		if not bool(tile.get("block_synthetic", false)):
			out_block = String(tile.get("block", in_block))
		out_overlay = String(tile.get("overlay", in_overlay))
		out_packed_data = int(tile.get("packed_data", in_packed_data))
	return {"block": out_block, "floor": out_floor, "overlay": out_overlay, "packed_data": out_packed_data}

# MirrorFilter.draw(Image) (N2923,
# MirrorFilter.java:54-74): presentation
# descriptor. The empty super draw runs
# first, so a null image only explodes at
# the width read; half sizes and the max
# are float32, Scaling.fit computes for
# real into its shared temp (zero min size
# yields NaN), the half line is clipped
# by the plain helper below, mirrored,
# recentered on the image, then stroke,
# line and reset ops run in order -- a
# throw before the reset skips it.
static func source_mirror_filter_draw_state(image_null: bool, image_width: float, image_height: float, drawable_null: bool, drawable_min_width: float, drawable_min_height: float, angle: int, image_x: float, image_y: float, scl_thickness: float, tmp_v1_before_x: float, tmp_v1_before_y: float, tmp_v2_before_x: float, tmp_v2_before_y: float, stroke_throws: bool, line_throws: bool) -> Dictionary:
	var ops: Array = [["super_draw"]]
	var v1 := Vector2(tmp_v1_before_x, tmp_v1_before_y)
	var v2 := Vector2(tmp_v2_before_x, tmp_v2_before_y)
	if image_null:
		return {"image_get_width": null, "image_get_height": null, "size": null, "vsize": null, "tmp_v1": v1, "tmp_v2": v2, "ops": ops, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "image_get_width"}
	var image_get_width: float = _generate_filter_f32(image_width / 2.0)
	var image_get_height: float = _generate_filter_f32(image_height / 2.0)
	var size: float = NAN if is_nan(image_get_width) or is_nan(image_get_height) else _generate_filter_f32(maxf(image_get_width, image_get_height))
	if drawable_null:
		return {"image_get_width": image_get_width, "image_get_height": image_get_height, "size": size, "vsize": null, "tmp_v1": v1, "tmp_v2": v2, "ops": ops, "reset_called": false, "thrown_error": "NullPointerException", "thrown_stage": "drawable_get_min_width"}
	ops.append(["scaling_fit", drawable_min_width, drawable_min_height, image_get_width, image_get_height])
	var target_ratio: float = _generate_filter_f32(image_get_height / image_get_width)
	var source_ratio: float = _generate_filter_f32(drawable_min_height / drawable_min_width)
	var scale: float = _generate_filter_f32(image_get_width / drawable_min_width) if target_ratio > source_ratio else _generate_filter_f32(image_get_height / drawable_min_height)
	var vsize := Vector2(_generate_filter_f32(drawable_min_width * scale), _generate_filter_f32(drawable_min_height * scale))
	ops.append(["trns", angle - 90, size])
	var theta: float = _generate_filter_f32(float(angle - 90) * 0.017453292)
	v1 = Vector2(_generate_filter_f32(size * cos(theta)), _generate_filter_f32(size * sin(theta)))
	ops.append(["clip_half_line", -vsize.x, -vsize.y, vsize.x, vsize.y])
	v1 = _mirror_filter_clip_half_line(v1.x, v1.y, -vsize.x, -vsize.y, vsize.x, vsize.y)
	v2 = Vector2(-v1.x, -v1.y)
	v1 = Vector2(_generate_filter_f32(v1.x + _generate_filter_f32(image_get_width + image_x)), _generate_filter_f32(v1.y + _generate_filter_f32(image_get_height + image_y)))
	v2 = Vector2(_generate_filter_f32(v2.x + _generate_filter_f32(image_get_width + image_x)), _generate_filter_f32(v2.y + _generate_filter_f32(image_get_height + image_y)))
	ops.append(["stroke", scl_thickness, "accent"])
	if stroke_throws:
		return {"image_get_width": image_get_width, "image_get_height": image_get_height, "size": size, "vsize": vsize, "tmp_v1": v1, "tmp_v2": v2, "ops": ops, "reset_called": false, "thrown_error": "StrokeThrow", "thrown_stage": "lines_stroke"}
	ops.append(["line", v1.x, v1.y, v2.x, v2.y])
	if line_throws:
		return {"image_get_width": image_get_width, "image_get_height": image_get_height, "size": size, "vsize": vsize, "tmp_v1": v1, "tmp_v2": v2, "ops": ops, "reset_called": false, "thrown_error": "LineThrow", "thrown_stage": "lines_line"}
	ops.append(["draw_reset"])
	return {"image_get_width": image_get_width, "image_get_height": image_get_height, "size": size, "vsize": vsize, "tmp_v1": v1, "tmp_v2": v2, "ops": ops, "reset_called": true, "thrown_error": null, "thrown_stage": null}

# MirrorFilter.clipHalfLine(Vec2, float, float, float, float) (MirrorFilter.java:96-99):
#     void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){
#         //finds the coordinates of the intersection of the half line created by the vector at (0,0) with the clipping rectangle
#         v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));
#     }
# A draw()-only helper riding unregistered in this slice (not a
# separate method, not its own slice): it scales v so the half line
# from (0,0) through v meets the clipping rectangle. Plain helper
# (no source_ prefix) so the SSOT validator does not discover it as
# an owner; it returns the scaled vector instead of mutating in place.
static func _mirror_filter_clip_half_line(vx: float, vy: float, xmin: float, ymin: float, xmax: float, ymax: float) -> Vector2:
	var s: float = 1.0 / maxf(absf((vx / xmin) if vx < 0.0 else (vx / xmax)), absf((vy / ymin) if vy < 0.0 else (vy / ymax)))
	return Vector2(vx * s, vy * s)

# DistortFilter.apply(GenerateInput) (N2872,
# DistortFilter.java:29-35): twin-register
# owner N2670 (generic apply decl not
# re-claimed). Noise results precomputed
# (seed offsets 0 then 1); sample truncates
# toward zero then clamps like
# GenerateInput.tile; floor/overlay always
# copy, block only when neither synthetic.
static func source_distort_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, in_block_synthetic: bool, in_x: int, in_y: int, scl: float, mag: float, noise_x: float, noise_y: float, width: int, height: int, grid: Dictionary) -> Dictionary:
	var sample_x: float = _generate_filter_f32(float(in_x) + noise_x - mag / 2.0)
	var sample_y: float = _generate_filter_f32(float(in_y) + noise_y - mag / 2.0)
	var tile_x: int = clampi(int(sample_x), 0, width - 1)
	var tile_y: int = clampi(int(sample_y), 0, height - 1)
	var tile: Dictionary = grid.get("%d,%d" % [tile_x, tile_y], {})
	var evaluated: bool = not bool(tile.get("block_synthetic", false))
	var replaced: bool = evaluated and not in_block_synthetic
	return {"block": String(tile.get("block", in_block)) if replaced else in_block, "floor": String(tile.get("floor", in_floor)), "overlay": String(tile.get("overlay", in_overlay)), "sample_x": sample_x, "sample_y": sample_y, "tile_x": tile_x, "tile_y": tile_y, "block_replaced": replaced, "in_block_synthetic_evaluated": evaluated, "ops": [["noise", 0, scl, mag], ["noise", 1, scl, mag]]}

# MirrorFilter.mirror (N2872,
# MirrorFilter.java:76-90): twin-register
# owner N2670 (body lines not re-claimed;
# it was inlined into apply there).
# Rotational leg first, angle remainder
# short-circuits on square maps; reflection
# coefficients a/b, both components from
# the old point.
static func source_mirror_filter_mirror_state(width: int, height: int, px: float, py: float, angle: int, rotate: bool, x0: float, y0: float, x1: float, y1: float) -> Dictionary:
	var angle_evaluated: bool = width != height
	var rotational: bool = (angle_evaluated and angle % 90 != 0) or rotate
	if rotational:
		return {"p": Vector2(float(width) - px - 1.0, float(height) - py - 1.0), "rotational": true, "a": null, "b": null, "angle_evaluated": angle_evaluated}
	var dx: float = x1 - x0
	var dy: float = y1 - y0
	var denom: float = dx * dx + dy * dy
	var a: float = _generate_filter_f32((dx * dx - dy * dy) / denom)
	var b: float = _generate_filter_f32(2.0 * dx * dy / denom)
	var mx: float = a * (px - x0) + b * (py - y0) + x0
	var my: float = b * (px - x0) - a * (py - y0) + y0
	return {"p": Vector2(mx, my), "rotational": false, "a": a, "b": b, "angle_evaluated": angle_evaluated}

# MirrorFilter.clipHalfLine (N2872,
# MirrorFilter.java:96-99): twin-register
# owner N2670 (decl + scl line not
# re-claimed; plain helper rides above).
# Sign-selected bounds, abs ratios,
# Math.max NaN propagation, reciprocal.
static func source_mirror_filter_clip_half_line_state(vx: float, vy: float, xmin: float, ymin: float, xmax: float, ymax: float) -> Dictionary:
	var x_ratio: float = (vx / xmin) if vx < 0.0 else (vx / xmax)
	var y_ratio: float = (vy / ymin) if vy < 0.0 else (vy / ymax)
	var ax: float = absf(x_ratio)
	var ay: float = absf(y_ratio)
	var m: float = NAN if is_nan(ax) or is_nan(ay) else maxf(ax, ay)
	var scale: float = 1.0 / m
	return {"v": Vector2(vx * scale, vy * scale), "scale": scale, "x_ratio": x_ratio, "y_ratio": y_ratio}

# ScatterFilter.apply(GenerateInput) (N2872,
# ScatterFilter.java:29-42): twin-register
# owner N2670 (generic apply decl not
# re-claimed). Two independent legs, full
# short-circuit chance ops; floor leg has
# no input-block guard.
static func source_scatter_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, block: String, floor: String, flooronto: String, block_is_overlay: bool, chance_value: float, chance: float, in_x: int, in_y: int) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	var out_overlay: String = in_overlay
	var branch: String = "none"
	var floor_replaced: bool = false
	var chance_first: bool = false
	var chance_second: bool = false
	var ops: Array = []
	if block != "air" and (in_floor == flooronto or flooronto == "air") and in_block == "air":
		chance_first = true
		ops.append(["chance", in_x, in_y])
		if chance_value <= chance:
			if not block_is_overlay:
				out_block = block
				branch = "block"
			else:
				out_overlay = block
				branch = "overlay"
	if floor != "air" and (in_floor == flooronto or flooronto == "air"):
		chance_second = true
		ops.append(["chance", in_x, in_y])
		if chance_value <= chance:
			out_floor = floor
			floor_replaced = true
	return {"block": out_block, "floor": out_floor, "overlay": out_overlay, "block_branch": branch, "floor_replaced": floor_replaced, "chance_evaluated_first": chance_first, "chance_evaluated_second": chance_second, "ops": ops}

# OreFilter.apply(GenerateInput) (N2748, OreFilter.java:32-38):
#     public void apply(GenerateInput in){
#         float noise = noise(in.x, in.y + in.x * tilt, scl, 1f, octaves, falloff);
#         if(noise > threshold && in.overlay != Blocks.spawn && (target == Blocks.air || in.floor == target || in.overlay == target) && in.floor.asFloor().hasSurface()){
#             in.overlay = ore;
#         }
#     }
# Main thread confirmed the noise-value precomputed frame at
# N2748 numbering: the bit-exact noise callee is not ported
# or quoted, its value arrives precomputed, and GD decides
# the strict threshold / spawn / target / surface branches
# in exact Java order. Blocks travel by name String (the
# N2670 apply-family precedent); hasSurface() is a live
# test carried precomputed. First of the six N2748 apply()
# methods, appended after the N2670 apply family in draft
# order (Ore, Noise, Terrain, SpawnPath, Logic, RandomItem).
static func source_ore_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, floor_has_surface: bool, noise: float, threshold: float, ore: String, target: String) -> Dictionary:
	var out_overlay: String = in_overlay
	if noise > threshold and in_overlay != "spawn" and (target == "air" or in_floor == target or in_overlay == target) and floor_has_surface:
		out_overlay = ore
	return {"block": in_block, "floor": in_floor, "overlay": out_overlay}

# NoiseFilter.apply(GenerateInput) (N2748, NoiseFilter.java:33-40):
#     public void apply(GenerateInput in){
#         float noise = noise(in.x, in.y + in.x * tilt, scl, 1f, octaves, falloff);
#         if(noise > threshold && (target == Blocks.air || in.floor == target || in.block == target)){
#             if(floor != Blocks.air) in.floor = floor;
#             if(block != Blocks.air && in.block != Blocks.air && !in.block.synthetic()) in.block = block;
#         }
#     }
# Same confirmed noise-value precomputed frame as OreFilter
# above; the two writes are independent ifs in Java order.
# synthetic() is a live type test carried precomputed.
# Second of the six N2748 apply() methods, after Ore.
static func source_noise_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, in_block_synthetic: bool, noise: float, threshold: float, target: String, floor: String, block: String) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	if noise > threshold and (target == "air" or in_floor == target or in_block == target):
		if floor != "air":
			out_floor = floor
		if block != "air" and in_block != "air" and not in_block_synthetic:
			out_block = block
	return {"block": out_block, "floor": out_floor, "overlay": in_overlay}

# TerrainFilter.apply(GenerateInput) (N2748, TerrainFilter.java:35-45):
#     public void apply(GenerateInput in){
#         float noise = noise(in.x, in.y + in.x * tilt, scl, magnitude, octaves, falloff) + Mathf.dst((float)in.x / in.width, (float)in.y / in.height, 0.5f, 0.5f) * circleScl;
#         if(floor != Blocks.air){
#             in.floor = floor;
#         }
#         if(noise >= threshold){
#             in.block = block;
#         }
#     }
# Same confirmed noise-value precomputed frame: the base
# noise value arrives precomputed WITHOUT the circle term;
# GD adds Mathf.dst(...) * circleScl itself (plain distance
# math, float division like Java). Note the asymmetries:
# the floor write ignores noise, the block test is >=.
# Third of the six N2748 apply() methods, after Noise.
static func source_terrain_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, noise: float, in_x: int, in_y: int, width: int, height: int, circle_scl: float, threshold: float, floor: String, block: String) -> Dictionary:
	var total: float = noise + Vector2(float(in_x) / float(width), float(in_y) / float(height)).distance_to(Vector2(0.5, 0.5)) * circle_scl
	var out_block: String = in_block
	var out_floor: String = in_floor
	if floor != "air":
		out_floor = floor
	if total >= threshold:
		out_block = block
	return {"block": out_block, "floor": out_floor, "overlay": in_overlay}

# SpawnPathFilter.apply(Tiles, GenerateInput) (N2748,
# SpawnPathFilter.java:35-66): collects spawn-overlay tiles
# and non-wave-team cores in iteration order, then for each
# core x spawn pair walks the Astar path and setBlock()s
# every non-synthetic tile in the strict-within radius
# circle around each path tile. Astar is not ported or
# quoted: path point lists arrive precomputed indexed
# [core][spawn] in collected visited order. GD runs the
# collection, the radius double loop, Structs.inBounds and
# strict Mathf.within (dist2 < radius2) itself and emits
# setBlock ops in exact Java call order, duplicates kept.
# Fourth of the six N2748 apply() methods, after Terrain.
static func source_spawn_path_filter_apply_state(tiles: Array, paths: Array, grid: Dictionary, radius: int, block: String, width: int, height: int) -> Dictionary:
	var cores: Array = []
	var spawns: Array = []
	for tile in tiles:
		if tile.get("overlay") == "spawn":
			spawns.append([int(tile.get("x")), int(tile.get("y"))])
		if tile.get("is_core") and not tile.get("team_is_wave"):
			cores.append([int(tile.get("x")), int(tile.get("y"))])
	var ops: Array = []
	for ci in cores.size():
		for si in spawns.size():
			var path: Array = paths[ci][si]
			for tile in path:
				for x in range(-radius, radius + 1):
					for y in range(-radius, radius + 1):
						var wx: int = int(tile.get("x")) + x
						var wy: int = int(tile.get("y")) + y
						if wx >= 0 and wy >= 0 and wx < width and wy < height and x * x + y * y < radius * radius:
							var other: Dictionary = grid.get("%d,%d" % [wx, wy], {})
							if not other.get("synthetic", false):
								ops.append([wx, wy, block])
	return {"cores": cores, "spawns": spawns, "ops": ops}

# LogicFilter.apply(Tiles, GenerateInput) (N2748,
# LogicFilter.java:35-40):
#     public void apply(Tiles tiles, GenerateInput in){
#         //this updates map width/height global variables
#         logicVars.update();
#         LExecutor.runLogicScript(code, maxInstructionsExecution, loop);
#     }
# Descriptor frame: neither callee body is ported or
# quoted; GD emits both calls as ops in Java order with
# maxInstructionsExecution = 500 * 500 * 25 computed here.
# tiles/in are unused by the Java body; code passes by
# identity and may be null. Fifth of the six N2748 apply()
# methods, after SpawnPath.
static func source_logic_filter_apply_state(code: Variant, loop: bool) -> Dictionary:
	return {"ops": [["logic_vars_update"], ["run_logic_script", code, 500 * 500 * 25, loop]]}

# RandomItemFilter.apply(Tiles, GenerateInput) (N2748,
# RandomItemFilter.java:19-29): for each storage non-core
# tile and each drop, on a successful chance roll adds
# min(random(amount), itemCapacity) of the item. Chance
# results and random amounts arrive precomputed, consumed
# in exact Java evaluation order (eligible tile x drop;
# random only when chance passed); Mathf.chance/random are
# not ported or quoted. GD decides eligibility and the
# capacity cap itself. Sixth and last of the six N2748
# apply() methods, after Logic.
static func source_random_item_filter_apply_state(tiles: Array, drops: Array, chance_results: Array, random_amounts: Array) -> Dictionary:
	var ops: Array = []
	var chance_index: int = 0
	var random_index: int = 0
	for ti in tiles.size():
		var tile: Dictionary = tiles[ti]
		if tile.get("is_storage") and not tile.get("is_core"):
			for stack in drops:
				var passed: bool = bool(chance_results[chance_index])
				chance_index += 1
				if passed:
					var amount: int = mini(int(random_amounts[random_index]), int(tile.get("item_capacity")))
					random_index += 1
					ops.append([ti, stack.get("item"), amount])
	return {"ops": ops, "chance_evaluated": chance_index}

# CoreSpawnFilter.apply(Tiles, GenerateInput) (N2785,
# CoreSpawnFilter.java:27-41): collects default-team core
# centers in tile iteration order, shuffles, keeps the
# first min(size, amount) and removes the rest in shuffled
# order. Main thread CONFIRMED the noise/Rand-value
# precomputed frame at N2785 numbering (2026-12-15,
# precedent N2748): the shuffle result arrives precomputed
# as the shuffled position list; GD decides eligibility,
# the used count and the remove ops itself. A negative
# amount makes used negative and Java throws on the first
# get(used) before any remove. First of the three N2785
# filter apply() methods, after the N2748 family.
static func source_core_spawn_filter_apply_state(tiles: Array, shuffled: Array, amount: int) -> Dictionary:
	var spawns: Array = []
	for tile in tiles:
		if tile.get("team_is_default") and tile.get("is_core") and tile.get("is_center"):
			spawns.append(int(tile.get("pos")))
	var used: int = mini(spawns.size(), amount)
	if used < 0:
		return {"spawns": spawns, "used": used, "ops": [], "throws": "IndexOutOfBoundsException"}
	var ops: Array = []
	for i in range(used, spawns.size()):
		ops.append(["remove", int(shuffled[i])])
	return {"spawns": spawns, "used": used, "ops": ops, "throws": ""}

# EnemySpawnFilter.apply(Tiles, GenerateInput) (N2785,
# EnemySpawnFilter.java:26-41): same shape as CoreSpawn
# above but collects spawn-overlay tiles and clears the
# overlay of the rest in shuffled order instead of
# removing. Same confirmed precomputed frame; negative
# amount throws before any clear. Second of the three
# N2785 filter apply() methods, after CoreSpawn.
static func source_enemy_spawn_filter_apply_state(tiles: Array, shuffled: Array, amount: int) -> Dictionary:
	var spawns: Array = []
	for tile in tiles:
		if tile.get("overlay") == "spawn":
			spawns.append(int(tile.get("pos")))
	var used: int = mini(spawns.size(), amount)
	if used < 0:
		return {"spawns": spawns, "used": used, "ops": [], "throws": "IndexOutOfBoundsException"}
	var ops: Array = []
	for i in range(used, spawns.size()):
		ops.append(["clear_overlay", int(shuffled[i])])
	return {"spawns": spawns, "used": used, "ops": ops, "throws": ""}

# RiverNoiseFilter.apply(GenerateInput) (N2785,
# RiverNoiseFilter.java:34-48): on noise >= threshold with
# a matching target, writes floor (unless air), then the
# wall block only when the input block is solid and both
# block names are non-air, then floor2 overwrites the
# floor on noise >= threshold2. Same confirmed noise-value
# precomputed frame: the rnoise value arrives precomputed,
# GD decides both >= branches in exact Java order; solid
# is a live type test carried precomputed. Third and last
# of the N2785 filter apply() methods, after EnemySpawn.
static func source_river_noise_filter_apply_state(in_block: String, in_floor: String, in_overlay: String, in_block_solid: bool, noise: float, threshold: float, threshold2: float, target: String, floor: String, floor2: String, block: String) -> Dictionary:
	var out_block: String = in_block
	var out_floor: String = in_floor
	if noise >= threshold and (target == "air" or in_floor == target or in_block == target):
		if floor != "air":
			out_floor = floor
		if in_block_solid and block != "air" and in_block != "air":
			out_block = block
		if noise >= threshold2 and floor2 != "air":
			out_floor = floor2
	return {"block": out_block, "floor": out_floor, "overlay": in_overlay}


# FilterOption.SliderOption.display() (FilterOption.java:57-60, N2828):
# sets the display flag true in place and returns the same option.
static func source_filter_option_slider_display_state(option: Dictionary) -> Dictionary:
	option["display"] = true
	return {"option": option, "display": true}


# FilterOption.SliderOption.build(Table) (FilterOption.java:63-88,
# N2828): presentation-descriptor op sequence. Without display the base
# is a wrapped outline label and the getter runs once (slider value);
# with display the base is a margin table whose value label reads the
# getter, so it runs twice. Base is touch-disabled either way; the
# slider hooks changed or released by the editor-update flag, then the
# stack row spans both columns.
static func source_filter_option_slider_build_state(name: String, display: bool, getter_value: float, min_value: float, max_value: float, step: float, update_editor_on_change: bool) -> Dictionary:
	var ops: Array = []
	var base_kind: String
	var getter_evaluations: int = 1
	if not display:
		base_kind = "label"
		ops.append(["label_new", "@filter.option." + name])
		ops.append(["label_wrap", true])
		ops.append(["label_style", "outlineLabel"])
	else:
		base_kind = "table"
		getter_evaluations = 2
		ops.append(["table_new", 11.0, 11.0])
		ops.append(["table_add", "@filter.option." + name, true, true, "outlineLabel"])
		ops.append(["table_label_auto_fixed", getter_value, 2, "outlineLabel", "right", "right", 6])
	ops.append(["base_touchable", "disabled"])
	ops.append(["slider_new", min_value, max_value, step, false])
	ops.append(["slider_moved", "setter"])
	ops.append(["slider_set_value", getter_value])
	if update_editor_on_change:
		ops.append(["slider_changed", "changed"])
	else:
		ops.append(["slider_released", "changed"])
	ops.append(["table_stack", "slider", "base", 2, 3, true, true])
	return {"ops": ops, "base_kind": base_kind, "getter_evaluations": getter_evaluations}


# FilterOption.BlockOption.build(Table) (FilterOption.java:105-142,
# N2850): entity-descriptor op sequence. The button image starts as
# the supplier uiIcon unconditionally; its update lambda re-reads
# the supplier (once for air, twice otherwise) and swaps in the
# none region for air. The click dialog grids only filter-passing
# blocks in content order, row after every tenth, fill-parent only
# past 100; air cells use the none region and "@none" tooltip.
# Middle click copies the supplier name; right click looks the
# clipboard block up once, again for the filter when present, and
# a third time for the consumer when it passes (short-circuit).
static func source_filter_option_block_build_state(name: String, supplier_name: String, supplier_is_air: bool, supplier_ui_icon: String, blocks: Array, clipboard_block: Variant, clipboard_filter_pass: bool) -> Dictionary:
	var ops: Array = []
	ops.append(["table_button", supplier_ui_icon, "none" if supplier_is_air else supplier_ui_icon, 24.0, 4, 12.0])
	ops.append(["button_clicked_middle"])
	ops.append(["button_clicked_right"])
	ops.append(["table_add", "@filter.option." + name])
	var grid: Array = []
	var count: int = 0
	for block in blocks:
		if not block.get("filter_pass"):
			continue
		var is_air: bool = block.get("is_air")
		grid.append([block.get("name"), "none" if is_air else block.get("ui_icon"), 32.0, 3, "@none" if is_air else block.get("localized_name"), ["consumer", "dialog_hide", "changed"]])
		count += 1
		if count % 10 == 0:
			grid.append(["row"])
	var fill_parent: bool = count > 100
	var dialog_ops: Array = [["dialog_new", "@filter.option." + name], ["dialog_pane_scroll_x", false], ["dialog_set_fill_parent", fill_parent], ["dialog_add_close_button"], ["dialog_show"]]
	var middle_click_ops: Array = [["set_clipboard", supplier_name], ["show_info_fade", "@copied"]]
	var right_click_ops: Array = []
	var clipboard_lookups: int = 1
	if clipboard_block != null:
		clipboard_lookups = 2
		if clipboard_filter_pass:
			clipboard_lookups = 3
			right_click_ops = [["consumer", clipboard_block], ["changed"]]
	return {"ops": ops, "dialog_ops": dialog_ops, "dialog_grid": grid, "filtered_count": count, "fill_parent": fill_parent, "supplier_update_evaluations": 1 if supplier_is_air else 2, "middle_click_ops": middle_click_ops, "right_click_ops": right_click_ops, "clipboard_lookups": clipboard_lookups}


# FilterOption.ToggleOption.build(Table) (FilterOption.java:157-162,
# N2828): row first, then the checkbox wired to the setter, its checked
# state read from the getter once, then the changed hook.
static func source_filter_option_toggle_build_state(name: String, getter_value: bool) -> Dictionary:
	var ops: Array = []
	ops.append(["table_row"])
	ops.append(["table_check", "@filter.option." + name, "setter", true, 5, 5, "center"])
	ops.append(["check_set_checked", getter_value])
	ops.append(["check_changed", "changed"])
	return {"ops": ops, "getter_evaluations": 1}


# LogicFilter.build(Table) (LogicFilter.java:22-28, N2850): the
# anonymous FilterOption inside options(); pencil button (iconSmall
# 24, pad 4, margin 12) whose click opens the logic dialog with the
# current code, null executor, true flag and the code setter, then
# the "@filter.option.code" label.
static func source_logic_filter_build_state(code: Variant) -> Dictionary:
	var ops: Array = [["table_button_image", "pencil", 24.0, 4, 12.0], ["table_add", "@filter.option.code"]]
	return {"ops": ops, "handler_ops": [["logic_show", code, null, true, "set_code"]]}


# GenerateFilter.randomize() (GenerateFilter.java:92-94, N2829):
# noise/chance-value descriptor; the random value is precomputed
# (arc Rand is not ported). Mathf.random(int) is nextInt(range + 1),
# so the bound 999999999 is itself reachable.
static func source_generate_filter_randomize_state(random_value: int) -> Dictionary:
	return {"seed": random_value, "random_bound": 999999999}


static func _generate_filter_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


# GenerateFilter.noise(int, GenerateInput, float, float)
# (GenerateFilter.java:108-110, N2829): Simplex value precomputed;
# descriptor pins effective seed (seedOffset + seed, int32 wrap),
# fixed 1 octave / 0 persistence, frequency 1/scl float32, and the
# +10 sample offset on both input coordinates.
static func source_generate_filter_noise_offset_state(seed: int, seed_offset: int, in_x: int, in_y: int, scl: float, mag: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": wrapi(seed_offset + seed, -2147483648, 2147483648), "octaves": 1.0, "persistence": 0.0, "frequency": _generate_filter_f32(1.0 / scl), "sample_x": in_x + 10, "sample_y": in_y + 10}


# GenerateFilter.noise(GenerateInput, float, float)
# (GenerateFilter.java:112-114, N2829): same descriptor with the
# plain seed, fixed 1 octave / 0 persistence, +10 sample offset.
static func source_generate_filter_noise_input_state(seed: int, in_x: int, in_y: int, scl: float, mag: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": seed, "octaves": 1.0, "persistence": 0.0, "frequency": _generate_filter_f32(1.0 / scl), "sample_x": in_x + 10, "sample_y": in_y + 10}


# GenerateFilter.noise(GenerateInput, float, float, float, float)
# (GenerateFilter.java:116-118, N2829): octaves/persistence pass
# through as floats (fractional octaves kept), +10 sample offset.
static func source_generate_filter_noise_input_octaves_state(seed: int, in_x: int, in_y: int, scl: float, mag: float, octaves: float, persistence: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": seed, "octaves": octaves, "persistence": persistence, "frequency": _generate_filter_f32(1.0 / scl), "sample_x": in_x + 10, "sample_y": in_y + 10}


# GenerateFilter.noise(float, float, float, float, float, float)
# (GenerateFilter.java:120-122, N2829): float coordinates keep
# their fraction through the +10 sample offset.
static func source_generate_filter_noise_xy_state(seed: int, x: float, y: float, scl: float, mag: float, octaves: float, persistence: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": seed, "octaves": octaves, "persistence": persistence, "frequency": _generate_filter_f32(1.0 / scl), "sample_x": _generate_filter_f32(x + 10.0), "sample_y": _generate_filter_f32(y + 10.0)}


# GenerateFilter.rnoise(float, float, float, float)
# (GenerateFilter.java:124-126, N2829): Ridged value precomputed;
# effective seed is seed + 1 (int32 wrap), coordinates truncate
# toward zero via the Java (int) cast, and there is NO +10 offset.
static func source_generate_filter_rnoise_state(seed: int, x: float, y: float, scl: float, mag: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": wrapi(seed + 1, -2147483648, 2147483648), "frequency": _generate_filter_f32(1.0 / scl), "sample_x": int(x), "sample_y": int(y)}


# GenerateFilter.rnoise(float, float, int, float, float, float)
# (GenerateFilter.java:128-130, N2830): Ridged value precomputed;
# effective seed is seed + 1 (int32 wrap), octaves/falloff pass
# through, coordinates truncate toward zero, NO +10 offset.
static func source_generate_filter_rnoise_octaves_state(seed: int, x: float, y: float, octaves: int, scl: float, falloff: float, mag: float, noise_value: float) -> Dictionary:
	return {"value": _generate_filter_f32(noise_value * mag), "effective_seed": wrapi(seed + 1, -2147483648, 2147483648), "octaves": octaves, "falloff": falloff, "frequency": _generate_filter_f32(1.0 / scl), "sample_x": int(x), "sample_y": int(y)}


# GenerateFilter.chance(int, int) (GenerateFilter.java:132-134,
# N2830): random value precomputed (arc Rand not ported); the
# packed seed is Pack.longInt(x, y + seed) -- seed folds into y
# only (int32 wrap), x sign-extends into the high 32 bits, the
# wrapped y occupies the low 32 bits unsigned.
static func source_generate_filter_chance_state(seed: int, x: int, y: int, random_value: float) -> Dictionary:
	var y_plus_seed: int = wrapi(y + seed, -2147483648, 2147483648)
	return {"value": _generate_filter_f32(random_value), "packed_seed": (x << 32) | (y_plus_seed & 4294967295), "y_plus_seed": y_plus_seed}

# GenerateFilter.copy() (N2873, GenerateFilter.java:136-142):
# Object.clone shallow copy; CloneNotSupportedException
# wraps into RuntimeException verbatim message + cause.
static func source_generate_filter_copy_state(fields: Dictionary, clone_throws: bool) -> Dictionary:
	if clone_throws:
		return {"copy": null, "shallow": true, "completed": false, "error": "java is the best language", "cause": "CloneNotSupportedException"}
	return {"copy": fields.duplicate(), "shallow": true, "completed": true, "error": null, "cause": null}
