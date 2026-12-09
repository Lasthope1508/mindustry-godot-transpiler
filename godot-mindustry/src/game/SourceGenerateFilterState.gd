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
