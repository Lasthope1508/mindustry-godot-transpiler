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

