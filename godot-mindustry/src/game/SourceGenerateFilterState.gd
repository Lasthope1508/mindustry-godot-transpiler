extends RefCounted
class_name SourceGenerateFilterState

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
