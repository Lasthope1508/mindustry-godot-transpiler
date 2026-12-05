extends RefCounted
class_name SourceMapState

# Map.name() (N2589, Map.java:128-130):
#     public String name(){
#         return tag("name");
#     }
# A pure delegate into tag("name")
# (Map.java:152-154), which falls back to the
# precomputed bundle value "Unknown"
# (bundle.properties:456) when the "name" tag
# is missing, empty or whitespace-only. The
# frame carries the tags Dictionary and the
# precomputed unknown_text -- never the live
# Map. This is the FIRST function in this file
# -- the Map tag-chain home (draft C8-22 §4);
# later Map slices append after hasTag() in
# Java order.
static func source_map_name_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"name": source_map_tag_state("name", tags, unknown_text)["tag"]}

# Map.author() (N2589, Map.java:132-134):
#     public String author(){
#         return tag("author");
#     }
# A pure delegate into tag("author"), same
# fallback as name().
static func source_map_author_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"author": source_map_tag_state("author", tags, unknown_text)["tag"]}

# Map.description() (N2589, Map.java:136-138):
#     public String description(){
#         return tag("description");
#     }
# A pure delegate into tag("description"),
# same fallback as name().
static func source_map_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"description": source_map_tag_state("description", tags, unknown_text)["tag"]}

# Map.tag(String) (N2589, Map.java:152-154):
#     public String tag(String name){
#         return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");
#     }
# Delegates into hasTag(name); the fallback is
# the PRECOMPUTED unknown_text input -- the
# bundle VALUE "Unknown"
# (bundle.properties:456), never the lowercase
# bundle KEY "unknown" (that is the key passed
# to Core.bundle.get, not the value it
# returns). The GD ternary evaluates lazily, so
# tags[name] is only read when hasTag is true.
static func source_map_tag_state(name: String, tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"tag": tags[name] if source_map_has_tag_state(name, tags)["has_tag"] else unknown_text}

# Map.hasTag(String) (N2589, Map.java:156-158):
#     public boolean hasTag(String name){
#         return tags.containsKey(name) && !tags.get(name).trim().isEmpty();
#     }
# True exactly when the key exists AND its
# value is not empty after trimming whitespace
# from both ends. Java short-circuits on &&, so
# .trim() only runs when the key exists; GD
# `and` short-circuits the same way, so
# strip_edges() never runs on a missing key.
# strip_edges() is the GD spelling of Java
# .trim() (main-thread decision).
static func source_map_has_tag_state(name: String, tags: Dictionary) -> Dictionary:
	return {"has_tag": tags.has(name) and str(tags[name]).strip_edges() != ""}
