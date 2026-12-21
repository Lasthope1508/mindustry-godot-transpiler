extends RefCounted
class_name SourceMapObjectivesState


# MapMarkers/MapObjectives family (N2634, batch C8-31
# SLOT-A16 -- Tier A). Five accessors of
# mindustry.game.MapMarkers (MapMarkers.java) and
# mindustry.game.MapObjectives (MapObjectives.java):
# get (44), has (48), size (52), get (146), any (151).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within each family.

# MapObjective base + toString (N2636, batch C8-32
# SLOT-A18 -- Tier A). Five base methods of
# mindustry.game.MapObjectives.MapObjective
# (MapObjectives.java:228-288) and toString of ten
# subclasses (MapObjectives.java:322-665), appended
# after any() in Java order.


# MapMarkers.add(int, ObjectiveMarker) (MapMarkers.java:17-27):
# Frame: map Dictionary id -> marker Dictionary {token,
# array_index}, all Array of the same marker Dictionaries.
# Mutation is in place, as in Java: map is updated before
# all.set, so an out-of-bounds prev array_index leaves the
# map already replaced and reports the Seq.set error text.
static func source_map_markers_add_state(id: int, marker: Variant, map: Dictionary, all: Array) -> Dictionary:
	if marker == null:
		return {"map": map, "all": all, "marker": null, "error": ""}
	var prev: Variant = map.get(id)
	map[id] = marker
	if prev != null:
		var prev_index: int = prev.get("array_index")
		if prev_index < 0 or prev_index >= all.size():
			return {"map": map, "all": all, "marker": marker, "error": "index can't be >= size: %d >= %d" % [prev_index, all.size()]}
		all[prev_index] = marker
		marker["array_index"] = prev_index
	else:
		all.append(marker)
		marker["array_index"] = all.size() - 1
	return {"map": map, "all": all, "marker": marker, "error": ""}


# MapMarkers.remove(int) (MapMarkers.java:30-40):
# Frame: same map/all frame as add above. The map entry is
# removed before all.remove; arc Seq is unordered, so the
# last element swaps into the hole and only that swapped
# element gets its array_index fixed (bug-faithful: every
# other element keeps its index, as does the removed one).
static func source_map_markers_remove_state(id: int, map: Dictionary, all: Array) -> Dictionary:
	var prev: Variant = map.get(id)
	map.erase(id)
	if prev != null:
		var prev_index: int = prev.get("array_index")
		if prev_index < 0 or prev_index >= all.size():
			return {"map": map, "all": all, "error": "index can't be >= size: %d >= %d" % [prev_index, all.size()]}
		var replaced: bool = all.size() > prev_index + 1
		all[prev_index] = all[all.size() - 1]
		all.pop_back()
		if replaced:
			all[prev_index]["array_index"] = prev_index
	return {"map": map, "all": all, "error": ""}


# MapMarkers.get(int) (MapMarkers.java:44-46):
#     public @Nullable ObjectiveMarker get(int id){
#         return map.get(id);
# Frame: The frame hands marker_present plus the marker value; null when absent.
static func source_map_markers_get_state(marker_present: bool, marker: Variant) -> Dictionary:
	return {"marker": marker if marker_present else null}


# MapMarkers.has(int) (MapMarkers.java:48-50):
#     public boolean has(int id){
#         return get(id) != null;
# Frame: Delegate into get() in the same slot; the frame hands the precomputed presence bool.
static func source_map_markers_has_state(marker_present: bool) -> Dictionary:
	return {"has": marker_present}


# MapMarkers.size() (MapMarkers.java:52-54):
#     public int size(){
#         return all.size;
# Frame: The frame hands the precomputed count.
static func source_map_markers_size_state(count: int) -> Dictionary:
	return {"size": count}


# MapMarkers.write(DataOutput) (MapMarkers.java:56-58):
# Frame: the map Dictionary is handed to JsonIO as-is;
# the JsonIO body is F2 and stays a call descriptor.
# The same map object is echoed, identity preserved.
static func source_map_markers_write_state(map: Dictionary) -> Dictionary:
	return {"calls": [["json_io_write_bytes", "ObjectiveMarker"]], "map": map, "count": map.size(), "marker_class": "ObjectiveMarker"}


# MapMarkers.read(DataInput) (MapMarkers.java:60-67):
# Frame: entries is the precomputed JsonIO.readBytes
# result as [id, marker] pairs in IntMap iteration
# order (F2 callee result, body not ported). Java
# clears all, replaces map, then appends each entry
# value assigning arrayIndex in GD. A duplicate id
# overwrites the map slot but both markers land in
# all, as in Java. Marker descriptors are copied
# before array_index is assigned.
static func source_map_markers_read_state(entries: Array, all: Array, map: Dictionary) -> Dictionary:
	var new_map: Dictionary = {}
	var new_all: Array = []
	for entry in entries:
		var marker: Dictionary = entry[1].duplicate()
		new_map[entry[0]] = marker
		new_all.append(marker)
		marker["array_index"] = new_all.size() - 1
	return {"map": new_map, "all": new_all, "count": new_all.size()}


# MapMarkers.iterator() (MapMarkers.java:70-72):
# Frame: iteration order is the sequential all order;
# element identity is preserved in the returned copy.
static func source_map_markers_iterator_state(all: Array) -> Dictionary:
	return {"markers": all.duplicate(), "count": all.size()}


# MapObjectives registry + flatten (N2706, batch C8-46
# SLOT-B8 -- Tier B). Six methods of
# mindustry.game.MapObjectives (MapObjectives.java):
# registerObjective (81), registerMarker (93),
# registerLegacyMarker (107), add (124), flatten (129),
# eachRunning (160, inserted after any() below).
# Frame: a provider is its class simple-name descriptor;
# JsonIO.classTag calls become the ordered class_tags
# list of [tag, simple_name] pairs (JsonIO itself is not
# ported); objective nodes are {name, children} dicts.
# GD never mutates frame inputs; results are copies.


# arc Strings.camelize (Strings.java:481): first char
# lowercased, spaces dropped, rest untouched.
static func _map_objectives_camelize(text: String) -> String:
	var result := ""
	for i in text.length():
		var c := text[i]
		if i == 0:
			result += c.to_lower()
		elif c != " ":
			result += c
	return result


# MapObjectives.registerObjective (MapObjectives.java:81-90).
# name = simple name with every Objective substring removed;
# tags are camelize(name) first, then name itself.
static func source_map_objectives_register_objective_state(providers: Array, all_objective_types: Array) -> Dictionary:
	var types := all_objective_types.duplicate()
	var class_tags: Array = []
	var derived_names: Array = []
	for provider in providers:
		types.append(provider)
		var name: String = provider.replace("Objective", "")
		derived_names.append(name)
		class_tags.append([_map_objectives_camelize(name), provider])
		class_tags.append([name, provider])
	return {"all_objective_types": types, "class_tags": class_tags, "derived_names": derived_names}


# MapObjectives.registerMarker (MapObjectives.java:93-105).
# Duplicate registration appends to both lists again and
# overwrites the name map entries, as in Java.
static func source_map_objectives_register_marker_state(providers: Array, all_marker_types: Array, all_marker_type_names: Array, marker_name_to_type: Dictionary) -> Dictionary:
	var types := all_marker_types.duplicate()
	var names := all_marker_type_names.duplicate()
	var name_map := marker_name_to_type.duplicate()
	var class_tags: Array = []
	var derived_names: Array = []
	for provider in providers:
		types.append(provider)
		var name: String = provider.replace("Marker", "")
		derived_names.append(name)
		names.append(_map_objectives_camelize(name))
		name_map[name] = provider
		name_map[_map_objectives_camelize(name)] = provider
		class_tags.append([_map_objectives_camelize(name), provider])
		class_tags.append([name, provider])
	return {"all_marker_types": types, "all_marker_type_names": names, "marker_name_to_type": name_map, "class_tags": class_tags, "derived_names": derived_names}


# MapObjectives.registerLegacyMarker (MapObjectives.java:107-114).
# Only the name map and class tags are touched; the type
# and name lists are NOT appended to.
static func source_map_objectives_register_legacy_marker_state(name: String, provider: String, marker_name_to_type: Dictionary) -> Dictionary:
	var name_map := marker_name_to_type.duplicate()
	name_map[name] = provider
	name_map[_map_objectives_camelize(name)] = provider
	var class_tags: Array = [[_map_objectives_camelize(name), provider], [name, provider]]
	return {"marker_name_to_type": name_map, "class_tags": class_tags}


# MapObjectives.add (MapObjectives.java:124-126):
# flattens each given objective in order.
static func source_map_objectives_add_state(objectives: Array, all: Array) -> Dictionary:
	var result := all.duplicate()
	var added: Array = []
	for objective in objectives:
		var step := source_map_objectives_flatten_state(result, objective)
		result = step["all"]
		added.append_array(step["added"])
	return {"all": result, "added": added}


# MapObjectives.flatten (MapObjectives.java:129-134):
# children first (post-order), own children cleared,
# then the objective itself is appended to all.
static func source_map_objectives_flatten_state(all: Array, objective: Dictionary) -> Dictionary:
	var result := all.duplicate()
	var added: Array = []
	for child in objective.get("children", []):
		var step := source_map_objectives_flatten_state(result, child)
		result = step["all"]
		added.append_array(step["added"])
	var flattened := objective.duplicate()
	flattened["children"] = []
	result.append(flattened)
	added.append(flattened)
	return {"all": result, "objective": flattened, "added": added}

# MapObjectives.update() (MapObjectives.java:137-144):
# Frame: Bits/stream descriptor bundle confirmed by
# main thread at numbering 2026-12-16. all entries are
# descriptors with qualified/update_result precomputed;
# eachRunning visits qualified objectives only, obj
# update runs before the net.client() check (short-
# circuit: net_client_checked counts only true
# updates), completion reports the all index.
static func source_map_objectives_update_state(all: Array, net_client: bool) -> Dictionary:
	var ops: Array = []
	var completed: Array = []
	var net_client_checked: int = 0
	for i in range(all.size()):
		var obj: Dictionary = all[i]
		if obj.get("qualified", false):
			ops.append(["update", i])
			if obj.get("update_result", false):
				net_client_checked += 1
				if not net_client:
					ops.append(["complete_objective", i])
					completed.append(i)
	return {"ops": ops, "completed": completed, "net_client_checked": net_client_checked}


# MapObjectives.get(int) (MapObjectives.java:146-148):
#     public @Nullable MapObjective get(int index){
#         return index < 0 || index >= all.size ? null : all.get(index);
# Frame: Bounds check is done for real in GD; the frame hands the objective value.
static func source_map_objectives_get_state(index: int, size: int, objective: Variant) -> Dictionary:
	return {"objective": objective if (index >= 0 and index < size) else null}


# MapObjectives.any() (MapObjectives.java:151-153):
#     public boolean any(){
#         return all.count(MapObjective::qualified) > 0;
# Frame: qualified() per objective is precomputed; the frame hands the qualified count.
static func source_map_objectives_any_state(qualified_count: int) -> Dictionary:
	return {"any": qualified_count > 0}



# MapObjectives.clear() (N2866, MapObjectives.java:155-157):
# twin-register via N900. Clears only the all seq; the
# frame returns the cleared copy plus the prior count.
static func source_map_objectives_clear_state(all: Array) -> Dictionary:
	return {"all": [], "cleared_count": all.size(), "ops": [["all_clear"]]}

# MapObjectives.eachRunning (MapObjectives.java:160-162):
# qualified objectives only, in all order; the consumer
# is not invoked, the visited names are returned.
static func source_map_objectives_each_running_state(all: Array) -> Dictionary:
	var visited: Array = []
	for objective in all:
		if objective.get("qualified", false):
			visited.append(objective.get("name"))
	return {"visited": visited, "visited_count": visited.size()}


# MapObjectives.eachRunning with predicate
# (MapObjectives.java:165-167): qualified objectives
# only, predicate short-circuits behind qualified;
# pred_evaluated pins which objectives the predicate
# ran on, visited keeps all order.
static func source_map_objectives_each_running_pred_state(all: Array) -> Dictionary:
	var visited: Array = []
	var pred_evaluated: Array = []
	for objective in all:
		if objective.get("qualified", false):
			pred_evaluated.append(objective.get("name"))
			if objective.get("pred_result", false):
				visited.append(objective.get("name"))
	return {"visited": visited, "visited_count": visited.size(), "pred_evaluated": pred_evaluated}


# MapObjectives.iterator() (MapObjectives.java:170-172):
# iteration order is the sequential all order;
# element identity is preserved in the returned copy.
static func source_map_objectives_iterator_state(all: Array) -> Dictionary:
	return {"objectives": all.duplicate(), "count": all.size()}


# MapObjectives.each (MapObjectives.java:175-177):
# every objective in all order, no qualified filter;
# the consumer is not invoked, visited names return.
static func source_map_objectives_each_state(all: Array) -> Dictionary:
	var visited: Array = []
	for objective in all:
		visited.append(objective.get("name"))
	return {"visited": visited, "visited_count": visited.size()}


# MapObjectives.MapObjective.reset() (N2817,
# MapObjectives.java:205): empty base reset;
# subclasses override to clear internal state.
# The base does not clear the completed flag.
static func source_map_objective_reset_state() -> Dictionary:
	return {"ops": []}


# MapObjectives.MapObjective.done()
# (MapObjectives.java:208-214): objectiveFlags set
# mutation in Java order -- flagsRemoved removed
# first, then flagsAdded added with set semantics --
# completed set, then the completion logic script
# call descriptor (code may be null, call still made).
# Frame flags are an ordered Array; input not mutated.
static func source_map_objectives_map_objective_done_state(flags: Array, flags_removed: Array, flags_added: Array, completion_logic_code: Variant) -> Dictionary:
	var result: Array = flags.duplicate()
	for flag in flags_removed:
		while result.has(flag):
			result.erase(flag)
	for flag in flags_added:
		if not result.has(flag):
			result.append(flag)
	return {"flags": result, "completed": true, "calls": [["run_logic_script", completion_logic_code]]}


# MapObjectives.MapObjective.dependencyFinished() (MapObjectives.java:217-225):
#     public final boolean dependencyFinished(){
#         if(depFinished) return true;
#
#         for(var parent : parents){
#             if(!parent.isCompleted()) return false;
#         }
#
#         return depFinished = true;
#     }
# Frame: The frame hands the memo flag plus the per-parent completion flags;
# the memo write (depFinished = true) is NOT modeled -- GD is stateless.
static func source_map_objectives_map_objective_dependency_finished_state(dep_finished: bool, parents_completed: Array) -> Dictionary:
	if dep_finished:
		return {"finished": true}
	return {"finished": not parents_completed.has(false)}


# MapObjectives.MapObjective.isCompleted() (MapObjectives.java:228-230):
#     public final boolean isCompleted(){
#         return completed;
# Frame: The frame hands the precomputed completed flag.
static func source_map_objectives_map_objective_is_completed_state(completed: bool) -> Dictionary:
	return {"is_completed": completed}


# MapObjectives.MapObjective.qualified() (MapObjectives.java:233-235):
#     public boolean qualified(){
#         return !completed && dependencyFinished();
# Frame: dependencyFinished() (with memoize-mutation) is NOT ported alongside; the frame hands its precomputed result.
static func source_map_objectives_map_objective_qualified_state(completed: bool, dependency_finished: bool) -> Dictionary:
	return {"qualified": not completed and dependency_finished}


# MapObjective builders (N2680, batch C8-40, C8-32
# SLOT-B10 -- Tier B). Six builder methods of
# mindustry.game.MapObjectives.MapObjective
# (MapObjectives.java:238-272), inserted in Java
# order between qualified() and text(). Each
# returns this in Java for chaining; GD returns
# the receiver descriptor as objective.

# MapObjectives.MapObjective.child(MapObjective) (MapObjectives.java:238-242):
#     public MapObjective child(MapObjective child){
#         child.parents.add(this);
#         children.add(child);
#         return this;
# Frame: Descriptor Arrays are duplicated before appending; inputs never mutate.
static func source_map_objectives_map_objective_child_state(child_parents: Array, children: Array, self_descriptor: Variant, child_descriptor: Variant) -> Dictionary:
	var new_child_parents: Array = child_parents.duplicate()
	new_child_parents.append(self_descriptor)
	var new_children: Array = children.duplicate()
	new_children.append(child_descriptor)
	return {"child_parents": new_child_parents, "children": new_children, "objective": self_descriptor}


# MapObjectives.MapObjective.parent(MapObjective) (MapObjectives.java:245-248):
#     public MapObjective parent(MapObjective parent){
#         parents.add(parent);
#         return this;
# Frame: One-direction link only; the parents Array is duplicated before appending.
static func source_map_objectives_map_objective_parent_state(parents: Array, parent_descriptor: Variant, self_descriptor: Variant) -> Dictionary:
	var new_parents: Array = parents.duplicate()
	new_parents.append(parent_descriptor)
	return {"parents": new_parents, "objective": self_descriptor}


# MapObjectives.MapObjective.details(String) (MapObjectives.java:251-254):
#     public MapObjective details(String details){
#         this.details = details;
#         return this;
# Frame: The builder (arity 1); the details field is nullable, null is assignable.
static func source_map_objectives_map_objective_details_builder_state(details_text: Variant, self_descriptor: Variant) -> Dictionary:
	return {"details": details_text, "objective": self_descriptor}


# MapObjectives.MapObjective.flagsAdded(String...) (MapObjectives.java:257-260):
#     public MapObjective flagsAdded(String... flagsAdded){
#         this.flagsAdded = flagsAdded;
#         return this;
# Frame: The varargs array is assigned by reference, not copied.
static func source_map_objectives_map_objective_flags_added_state(flags_added: Array, self_descriptor: Variant) -> Dictionary:
	return {"flags_added": flags_added, "objective": self_descriptor}


# MapObjectives.MapObjective.flagsRemoved(String...) (MapObjectives.java:263-266):
#     public MapObjective flagsRemoved(String... flagsRemoved){
#         this.flagsRemoved = flagsRemoved;
#         return this;
# Frame: The varargs array is assigned by reference, not copied.
static func source_map_objectives_map_objective_flags_removed_state(flags_removed: Array, self_descriptor: Variant) -> Dictionary:
	return {"flags_removed": flags_removed, "objective": self_descriptor}


# MapObjectives.MapObjective.markers(ObjectiveMarker...) (MapObjectives.java:269-272):
#     public MapObjective markers(ObjectiveMarker... markers){
#         this.markers = markers;
#         return this;
# Frame: Marker descriptors; the varargs array is assigned by reference.
static func source_map_objectives_map_objective_markers_state(markers: Array, self_descriptor: Variant) -> Dictionary:
	return {"markers": markers, "objective": self_descriptor}


# MapObjectives.MapObjective.text() (MapObjectives.java:275-277):
#     public @Nullable String text(){
#         return null;
# Frame: The base text() is a constant null; subclasses override it (their text() is not in this slot).
static func source_map_objectives_map_objective_text_state() -> Dictionary:
	return {"text": null}


# MapObjectives.MapObjective.details() (MapObjectives.java:280-282):
#     public @Nullable String details(){
#         return details;
# Frame: The details field is nullable; the frame hands the precomputed string or null.
static func source_map_objectives_map_objective_details_state(details_text: Variant) -> Dictionary:
	return {"details": details_text}


# MapObjectives.MapObjective.typeName() (MapObjectives.java:285-288):
#     public String typeName(){
#         String className = getClass().getSimpleName().replace("Objective", "");
#         return Core.bundle == null ? className : Core.bundle.get("objective." + className.toLowerCase() + ".name", className);
# Frame: Core.bundle == null is the headless no-bundle branch; the frame hands localized-or-null.
static func source_map_objectives_map_objective_type_name_state(class_simple_name: String, localized: Variant) -> Dictionary:
	return {"type_name": localized if localized != null else class_simple_name.replace("Objective", "")}


# MapObjective.validate() (N2794,
# MapObjectives.java:291-293): empty
# base-class hook; subclass bodies live
# in N2681/N2682. Zero-param, ops fresh
# empty. After typeName (285), before
# ResearchObjective.toString (322).
static func source_map_objective_validate_state() -> Dictionary:
	return {"ops": []}


# MapObjectives.ResearchObjective.toString() (MapObjectives.java:322-324):
#     public String toString(){
#         return "research: " + content;
# Frame: content is the researched content; the frame hands its precomputed name.
static func source_map_objectives_research_objective_to_string_state(content_name: String) -> Dictionary:
	return {"to_string": "research: " + content_name}


# MapObjectives.ProduceObjective.toString() (MapObjectives.java:353-355):
#     public String toString(){
#         return "produce: " + content;
# Frame: content is the produced content; the frame hands its precomputed name.
static func source_map_objectives_produce_objective_to_string_state(content_name: String) -> Dictionary:
	return {"to_string": "produce: " + content_name}


# MapObjectives.ItemObjective.toString() (MapObjectives.java:386-388):
#     public String toString(){
#         return "item: " + item + " x"  + amount;
# Frame: Java concat is " x" + amount with NO space after x -- the proof pins "item: copper x5".
static func source_map_objectives_item_objective_to_string_state(item_name: String, amount: int) -> Dictionary:
	return {"to_string": "item: " + item_name + " x" + str(amount)}


# MapObjectives.CoreItemObjective.toString() (MapObjectives.java:419-421):
#     public String toString(){
#         return "coreItem: " + item + " x"  + amount;
# Frame: Java concat is " x" + amount with NO space after x -- the proof pins "coreItem: copper x5".
static func source_map_objectives_core_item_objective_to_string_state(item_name: String, amount: int) -> Dictionary:
	return {"to_string": "coreItem: " + item_name + " x" + str(amount)}


# MapObjectives.BuildCountObjective.toString() (MapObjectives.java:452-454):
#     public String toString(){
#         return "buildCount: " + block + " x"  + count;
# Frame: Java concat is " x" + count with NO space after x -- the proof pins "buildCount: conveyor x3".
static func source_map_objectives_build_count_objective_to_string_state(block_name: String, count: int) -> Dictionary:
	return {"to_string": "buildCount: " + block_name + " x" + str(count)}


# MapObjectives.UnitCountObjective.toString() (MapObjectives.java:485-487):
#     public String toString(){
#         return "unitCount: " + unit + " x"  + count;
# Frame: Java concat is " x" + count with NO space after x -- the proof pins "unitCount: dagger x10".
static func source_map_objectives_unit_count_objective_to_string_state(unit_name: String, count: int) -> Dictionary:
	return {"to_string": "unitCount: " + unit_name + " x" + str(count)}


# MapObjectives.DestroyUnitsObjective.toString() (MapObjectives.java:511-513):
#     public String toString(){
#         return "destroyUnits: " + count;
# Frame: count is the target number of enemy units destroyed; the frame hands the precomputed count.
static func source_map_objectives_destroy_units_objective_to_string_state(count: int) -> Dictionary:
	return {"to_string": "destroyUnits: " + str(count)}


# MapObjectives.TimerObjective.toString() (MapObjectives.java:583-585):
#     public String toString(){
#         return "timer: " + duration;
# Frame: duration is a float; GD str(2.0) is "2" while Java Float.toString gives "2.0" -- the frame hands the precomputed Java string, GD never formats the float.
static func source_map_objectives_timer_objective_to_string_state(duration_text: String) -> Dictionary:
	return {"to_string": "timer: " + duration_text}


# MapObjectives.DestroyBlockObjective.toString() (MapObjectives.java:618-620):
#     public String toString(){
#         return "destroyBlock: " + block  + ":" + team + " " + pos;
# Frame: Java Point2.toString is "(x, y)"; the frame hands the precomputed tile coordinates.
static func source_map_objectives_destroy_block_objective_to_string_state(block_name: String, team_name: String, pos_x: int, pos_y: int) -> Dictionary:
	return {"to_string": "destroyBlock: " + block_name + ":" + team_name + " (" + str(pos_x) + ", " + str(pos_y) + ")"}


# MapObjectives.DestroyBlocksObjective.toString() (MapObjectives.java:663-665):
#     public String toString(){
#         return "destroyBlocks: " + block + ":" + team + " " + Arrays.toString(positions);
# Frame: Java Arrays.toString(positions) is "[(x1, y1), (x2, y2)]"; the frame hands the precomputed string.
static func source_map_objectives_destroy_blocks_objective_to_string_state(block_name: String, team_name: String, positions_text: String) -> Dictionary:
	return {"to_string": "destroyBlocks: " + block_name + ":" + team_name + " " + positions_text}


# MapObjective toString x3 + update x12 (N2637, batch C8-32
# SLOT-A19 -- Tier A). Three toString methods and twelve
# update() methods of mindustry.game.MapObjectives subclasses
# (MapObjectives.java:307-737), appended after the A18
# toString functions in Java order. update() frames hand
# precomputed live predicates; GD evaluates one boolean
# expression.

# MapObjectives.ResearchObjective.update() (MapObjectives.java:307-309):
#     public boolean update(){
#         return content.unlocked();
# Frame: content.unlocked() is live (reads net.client() + researched + unlocked field); the frame hands the precomputed bool.
static func source_map_objectives_research_objective_update_state(content_unlocked: bool) -> Dictionary:
	return {"update": content_unlocked}

# MapObjectives.ProduceObjective.update() (MapObjectives.java:338-340):
#     public boolean update(){
#         return content.unlocked();
# Frame: content.unlocked() is live (reads net.client() + researched + unlocked field); the frame hands the precomputed bool.
static func source_map_objectives_produce_objective_update_state(content_unlocked: bool) -> Dictionary:
	return {"update": content_unlocked}

# MapObjectives.ItemObjective.update() (MapObjectives.java:371-373):
#     public boolean update(){
#         return state.rules.defaultTeam.items().has(item, amount);
# Frame: state.rules.defaultTeam.items().has(item, amount) is live; the frame hands the precomputed bool.
static func source_map_objectives_item_objective_update_state(has_item: bool) -> Dictionary:
	return {"update": has_item}

# MapObjectives.CoreItemObjective.update() (MapObjectives.java:404-406):
#     public boolean update(){
#         return state.stats.coreItemCount.get(item) >= amount;
# Frame: state.stats.coreItemCount.get(item) is live; the frame hands the precomputed count and target amount.
static func source_map_objectives_core_item_objective_update_state(current_count: int, amount: int) -> Dictionary:
	return {"update": current_count >= amount}

# MapObjectives.BuildCountObjective.update() (MapObjectives.java:437-439):
#     public boolean update(){
#         return state.stats.placedBlockCount.get(block, 0) >= count;
# Frame: state.stats.placedBlockCount.get(block, 0) is live; the frame hands the precomputed placed count.
static func source_map_objectives_build_count_objective_update_state(placed_count: int, count: int) -> Dictionary:
	return {"update": placed_count >= count}

# MapObjectives.UnitCountObjective.update() (MapObjectives.java:470-472):
#     public boolean update(){
#         return state.rules.defaultTeam.data().countType(unit) >= count;
# Frame: state.rules.defaultTeam.data().countType(unit) is live; the frame hands the precomputed unit count.
static func source_map_objectives_unit_count_objective_update_state(unit_count: int, count: int) -> Dictionary:
	return {"update": unit_count >= count}

# MapObjectives.DestroyUnitsObjective.update() (MapObjectives.java:501-503):
#     public boolean update(){
#         return state.stats.enemyUnitsDestroyed >= count;
# Frame: state.stats.enemyUnitsDestroyed is live; the frame hands the precomputed destroyed count.
static func source_map_objectives_destroy_units_objective_update_state(destroyed: int, count: int) -> Dictionary:
	return {"update": destroyed >= count}

# MapObjectives.DestroyBlockObjective.update() (MapObjectives.java:602-605):
#     public boolean update(){
#         var build = world.build(pos.x, pos.y);
#         return build == null || build.team != team || build.block != block;
# Frame: world.build(pos.x, pos.y) is live; the frame hands the precomputed build presence/team/block.
static func source_map_objectives_destroy_block_objective_update_state(build_present: bool, build_team: String, build_block: String, team: String, block: String) -> Dictionary:
	return {"update": (not build_present) or build_team != team or build_block != block}

# MapObjectives.DestroyBlocksObjective.progress() (MapObjectives.java:636-645):
#         public int progress(){
#             int count = 0;
#             for(var pos : positions){
#                 var build = world.build(pos.x, pos.y);
#                 if(build == null || build.team != team || build.block != block){
#                     count ++;
#                 }
#             }
#             return count;
#         }
# Frame: world.build(pos.x, pos.y) is live; the frame
# hands one precomputed bool per position (true when
# the build is null, on the wrong team or the wrong
# block); GD only counts the trues. (N2647, batch C8-34
# SLOT-B14 -- Tier B.)
static func source_map_objectives_destroy_blocks_objective_progress_state(destroyed: Array) -> Dictionary:
	var count := 0
	for flag in destroyed:
		if flag:
			count += 1
	return {"progress": count}


# MapObjectives.DestroyBlocksObjective.update() (MapObjectives.java:648-650):
#     public boolean update(){
#         return progress() >= positions.length;
# Frame: progress() is B14.4 and is NOT a dependency blocking this slot; the frame hands the precomputed progress and total.
static func source_map_objectives_destroy_blocks_objective_update_state(progress: int, total: int) -> Dictionary:
	return {"update": progress >= total}

# MapObjectives.CommandModeObjective.update() (MapObjectives.java:671-673):
#     public boolean update(){
#         return headless || control.input.selectedUnits.contains(u -> u.isCommandable() && u.command().hasCommand());
# Frame: control.input.selectedUnits.contains(...) is live input selection; the frame hands the precomputed bool.
static func source_map_objectives_command_mode_objective_update_state(headless: bool, any_commandable_selected: bool) -> Dictionary:
	return {"update": headless or any_commandable_selected}

# MapObjectives.CommandModeObjective.toString() (MapObjectives.java:681-683):
#     public String toString(){
#         return "commandMode";
# Frame: The toString is a constant; no inputs.
static func source_map_objectives_command_mode_objective_to_string_state() -> Dictionary:
	return {"to_string": "commandMode"}

# MapObjectives.FlagObjective.update() (MapObjectives.java:699-701):
#     public boolean update(){
#         return state.rules.objectiveFlags.contains(flag);
# Frame: state.rules.objectiveFlags.contains(flag) is live; the frame hands the precomputed bool.
static func source_map_objectives_flag_objective_update_state(flag_set: bool) -> Dictionary:
	return {"update": flag_set}

# MapObjectives.FlagObjective.toString() (MapObjectives.java:717-719):
#     public String toString(){
#         return "flag: " + flag;
# Frame: flag is the objective flag name (MapObjectives.java:688); the frame hands the precomputed name.
static func source_map_objectives_flag_objective_to_string_state(flag: String) -> Dictionary:
	return {"to_string": "flag: " + flag}

# MapObjectives.DestroyCoreObjective.update() (MapObjectives.java:725-727):
#     public boolean update(){
#         return state.rules.waveTeam.cores().size == 0;
# Frame: state.rules.waveTeam.cores().size is live; the frame hands the precomputed core count.
static func source_map_objectives_destroy_core_objective_update_state(core_count: int) -> Dictionary:
	return {"update": core_count == 0}

# MapObjectives.DestroyCoreObjective.toString() (MapObjectives.java:735-737):
#     public String toString(){
#         return "destroyCore";
# Frame: The toString is a constant; no inputs.
static func source_map_objectives_destroy_core_objective_to_string_state() -> Dictionary:
	return {"to_string": "destroyCore"}

# MapObjective text x12 (N2638, batch C8-32
# SLOT-A20 -- Tier A). Twelve text() methods of
# mindustry.game.MapObjectives subclasses
# (MapObjectives.java:312-732), appended after the A19
# functions in Java order. text() frames hand
# preformatted bundle strings; GD echoes them verbatim.


# MapObjectives.ResearchObjective.text() (MapObjectives.java:312-314):
#     public String text(){
# return Core.bundle.format("objective.research", content.emoji(), content.localizedName);
# Frame: Core.bundle.format is live bundle formatting; the frame hands the preformatted string.
static func source_map_objectives_research_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.ProduceObjective.text() (MapObjectives.java:343-345):
#     public String text(){
# return Core.bundle.format("objective.produce", content.emoji(), content.localizedName);
# Frame: Core.bundle.format is live bundle formatting; the frame hands the preformatted string.
static func source_map_objectives_produce_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.ItemObjective.text() (MapObjectives.java:376-378):
#     public String text(){
# return Core.bundle.format("objective.item", state.rules.defaultTeam.items().get(item), amount, item.emoji(), item.localizedName);
# Frame: The current item count sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_item_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.CoreItemObjective.text() (MapObjectives.java:409-411):
#     public String text(){
# return Core.bundle.format("objective.coreitem", state.stats.coreItemCount.get(item), amount, item.emoji(), item.localizedName);
# Frame: The current core item count sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_core_item_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.BuildCountObjective.text() (MapObjectives.java:442-444):
#     public String text(){
# return Core.bundle.format("objective.build", count - state.stats.placedBlockCount.get(block, 0), block.emoji(), block.localizedName);
# Frame: The remaining build count sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_build_count_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.UnitCountObjective.text() (MapObjectives.java:475-477):
#     public String text(){
# return Core.bundle.format("objective.buildunit", count - state.rules.defaultTeam.data().countType(unit), unit.emoji(), unit.localizedName);
# Frame: The remaining unit count sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_unit_count_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.DestroyUnitsObjective.text() (MapObjectives.java:506-508):
#     public String text(){
# return Core.bundle.format("objective.destroyunits", count - state.stats.enemyUnitsDestroyed);
# Frame: The remaining enemy count sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_destroy_units_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.TimerObjective.text() (MapObjectives.java:542-580):
#     public String text(){
#         if(text != null){
#             int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);
#             StringBuilder timeString = new StringBuilder();
#             int m = i / 60;
#             int s = i % 60;
#             if(m > 0){
#                 timeString.append(m);
#                 timeString.append(":");
#                 if(s < 10){
#                     timeString.append("0");
#                 }
#             }
#             timeString.append(s);
#             if(text.startsWith("@")){
#                 if(state.mapLocales.containsProperty(text.substring(1))){
#                     try{
#                         return state.mapLocales.getFormatted(text.substring(1), timeString.toString());
#                     }catch(IllegalArgumentException e){
#                         text = "";
#                     }
#                 }
#                 return Core.bundle.format(text.substring(1), timeString.toString());
#             }else{
#                 try{
#                     return Core.bundle.formatString(text, timeString.toString());
#                 }catch(IllegalArgumentException e){
#                     text = "";
#                 }
#             }
#         }
#         return null;
#     }
# Frame: duration / multiplier / countup arrive
# precomputed; GD builds the m:ss time string itself
# (int cast truncates, Java % keeps the dividend sign,
# same in GD). The three formatted results (locale
# getFormatted, bundle format, bundle formatString)
# arrive precomputed for the same time string; GD only
# picks the branch. The catch-mutation `text = ""` is
# NOT modeled -- proof only uses valid format strings.
# A null text returns null (GD returns null directly,
# never str(null) which would be "<null>"). (N2647,
# batch C8-34 SLOT-B14 -- Tier B.)
static func source_map_objectives_timer_objective_text_state(text: Variant, duration: float, multiplier: float, countup: float, is_bundle_key: bool, has_locale: bool, locale_formatted: String, bundle_formatted: String, bundle_format_string: String) -> Dictionary:
	if text == null:
		return {"text": null}
	var i: int = int((duration * multiplier - countup) / 60.0)
	var m: int = i / 60
	var s: int = i % 60
	var time_string := ""
	if m > 0:
		time_string += str(m)
		time_string += ":"
		if s < 10:
			time_string += "0"
	time_string += str(s)
	if is_bundle_key:
		if has_locale:
			return {"text": locale_formatted}
		return {"text": bundle_formatted}
	return {"text": bundle_format_string}


# MapObjectives.DestroyBlockObjective.text() (MapObjectives.java:608-610):
#     public String text(){
# return Core.bundle.format("objective.destroyblock", block.emoji(), block.localizedName);
# Frame: Core.bundle.format is live bundle formatting; the frame hands the preformatted string.
static func source_map_objectives_destroy_block_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.DestroyBlocksObjective.text() (MapObjectives.java:653-655):
#     public String text(){
# return Core.bundle.format("objective.destroyblocks", progress(), positions.length, block.emoji(), block.localizedName);
# Frame: progress() sits inside the preformatted string; the frame hands the formatted string.
static func source_map_objectives_destroy_blocks_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.CommandModeObjective.text() (MapObjectives.java:676-678):
#     public String text(){
# return Core.bundle.get("objective.command");
# Frame: Core.bundle.get is live bundle lookup; the frame hands the resolved string.
static func source_map_objectives_command_mode_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.FlagObjective.text() (MapObjectives.java:705-714):
#     public String text(){
#         if(text == null) return null;
#
#         if(text.startsWith("@")){
#             if(state.mapLocales.containsProperty(text.substring(1))) return state.mapLocales.getProperty(text.substring(1));
#             return Core.bundle.get(text.substring(1));
#         }else{
#             return text;
#         }
# Frame: The null / "@"-locale / raw branches resolve before the frame; the frame hands the resolved string (nullable).
static func source_map_objectives_flag_objective_text_state(formatted_text: Variant) -> Dictionary:
	return {"text": formatted_text}

# MapObjectives.DestroyCoreObjective.text() (MapObjectives.java:730-732):
#     public String text(){
# return Core.bundle.get("objective.destroycore");
# Frame: Core.bundle.get is live bundle lookup; the frame hands the resolved string.
static func source_map_objectives_destroy_core_objective_text_state(formatted_text: String) -> Dictionary:
	return {"text": formatted_text}


# Objective validate null-guards (N2681, batch C8-41,
# C8-32 SLOT-B11 -- Tier B). Four validate() overrides
# of MapObjectives subclasses (MapObjectives.java:317-415)
# defaulting a null field to Items.copper after reading.
# Java mutates the field in place and returns void; GD
# returns the validated field in a single-key envelope.
# The empty base MapObjective.validate() is not ported.

# MapObjectives.ResearchObjective.validate() (MapObjectives.java:317-319):
#     public void validate(){
#         if(content == null) content = Items.copper;
# Frame: content is the nullable descriptor; copper is the frame default.
static func source_map_objectives_research_objective_validate_state(content: Variant, copper: Variant) -> Dictionary:
	return {"content": copper if content == null else content}


# MapObjectives.ProduceObjective.validate() (MapObjectives.java:348-350):
#     public void validate(){
#         if(content == null) content = Items.copper;
# Frame: content is the nullable descriptor; copper is the frame default.
static func source_map_objectives_produce_objective_validate_state(content: Variant, copper: Variant) -> Dictionary:
	return {"content": copper if content == null else content}


# MapObjectives.ItemObjective.validate() (MapObjectives.java:381-383):
#     public void validate(){
#         if(item == null) item = Items.copper;
# Frame: item is the nullable descriptor; copper is the frame default.
static func source_map_objectives_item_objective_validate_state(item: Variant, copper: Variant) -> Dictionary:
	return {"item": copper if item == null else item}


# MapObjectives.CoreItemObjective.validate() (MapObjectives.java:414-416):
#     public void validate(){
#         if(item == null) item = Items.copper;
# Frame: item is the nullable descriptor; copper is the frame default.
static func source_map_objectives_core_item_objective_validate_state(item: Variant, copper: Variant) -> Dictionary:
	return {"item": copper if item == null else item}


# MapObjectives.BuildCountObjective.validate() (MapObjectives.java:447-449):
#     public void validate(){
#         if(block == null) block = Blocks.conveyor;
# Frame: block is the nullable descriptor; conveyor is the frame default.
static func source_map_objectives_build_count_objective_validate_state(block: Variant, conveyor: Variant) -> Dictionary:
	return {"block": conveyor if block == null else block}


# MapObjectives.UnitCountObjective.validate() (MapObjectives.java:480-482):
#     public void validate(){
#         if(unit == null) unit = UnitTypes.dagger;
# Frame: unit is the nullable descriptor; dagger is the frame default.
static func source_map_objectives_unit_count_objective_validate_state(unit: Variant, dagger: Variant) -> Dictionary:
	return {"unit": dagger if unit == null else unit}


# TimerObjective.update() (N2794,
# MapObjectives.java:531-533): countup
# accumulates Time.delta, done at
# duration * objectiveTimerMultiplier
# inclusive; float32 arithmetic.
# Before reset (536) in Java order.
static func source_timer_objective_update_state(countup: float, delta: float, duration: float, multiplier: float) -> Dictionary:
	var new_countup: float = PackedFloat32Array([countup + delta])[0]
	var threshold: float = PackedFloat32Array([duration * multiplier])[0]
	return {"countup": new_countup, "threshold": threshold, "done": new_countup >= threshold}


# MapObjectives.TimerObjective.reset() (MapObjectives.java:536-538):
#     public void reset(){
#         countup = 0f;
# Frame: countup is the precomputed elapsed-seconds value; reset always
# returns positive zero regardless of the input.
static func source_map_objectives_timer_objective_reset_state(countup: float) -> Dictionary:
	return {"countup": 0.0}


# MapObjectives.DestroyBlockObjective.validate() (MapObjectives.java:613-615):
#     public void validate(){
#         if(block == null) block = Blocks.router;
# Frame: block is the nullable descriptor; router is the frame default.
static func source_map_objectives_destroy_block_objective_validate_state(block: Variant, router: Variant) -> Dictionary:
	return {"block": router if block == null else block}


# MapObjectives.DestroyBlocksObjective.validate() (MapObjectives.java:658-660):
#     public void validate(){
#         if(block == null) block = Blocks.router;
# Frame: block is the nullable descriptor; router is the frame default.
static func source_map_objectives_destroy_blocks_objective_validate_state(block: Variant, router: Variant) -> Dictionary:
	return {"block": router if block == null else block}


# Marker control family (N2707, batch C8-46 SLOT-B9):
# ObjectiveMarker.control (757-765) and the PosMarker /
# ShapeTextMarker / PointMarker / ShapeMarker /
# TextMarker overrides (822-833, 914-935, 986-994,
# 1045-1070, 1113-1129). Frame: marker descriptor
# Dictionary with the class fields, LMarkerControl name,
# p1/p2/p3 doubles (NaN = absent, Double.isNaN checks).
# Super chain runs first in every override; the base
# early-return on NaN p1 does not stop subclass p2/p3
# handling. GD returns a mutated copy, input untouched.
static func _marker_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


static func _marker_equal_zero(value: float) -> bool:
	# arc Mathf.equal((float)p, 0f): abs <= 0.000001f.
	return absf(_marker_f32(value)) <= _marker_f32(0.000001)


static func _marker_bitmask(flags: int, mask: int, enabled: bool) -> int:
	# arc Pack.bitmask + Java (byte) cast wrap.
	var result := (flags | mask) if enabled else (flags & ~mask)
	return int(posmod(result + 128, 256)) - 128


static func _marker_color_from_double(value: float) -> Dictionary:
	# arc Color.fromDouble: rgba8888 of the low 32 bits
	# of the double bits, RRGGBBAA, each / 255f.
	var bytes := PackedByteArray()
	bytes.resize(8)
	bytes.encode_double(0, value)
	var bits := bytes.decode_u32(0)
	return {
		"r": _marker_f32(float((bits >> 24) & 0xFF) / 255.0),
		"g": _marker_f32(float((bits >> 16) & 0xFF) / 255.0),
		"b": _marker_f32(float((bits >> 8) & 0xFF) / 255.0),
		"a": _marker_f32(float(bits & 0xFF) / 255.0),
	}


static func _objective_marker_control(marker: Dictionary, type: String, p1: float) -> void:
	if is_nan(p1):
		return
	match type:
		"world":
			marker["world"] = not _marker_equal_zero(p1)
		"minimap":
			marker["minimap"] = not _marker_equal_zero(p1)
		"autoscale":
			marker["autoscale"] = not _marker_equal_zero(p1)
		"drawLayer":
			marker["draw_layer"] = _marker_f32(p1)


static func _pos_marker_control(marker: Dictionary, type: String, p1: float, p2: float) -> void:
	_objective_marker_control(marker, type, p1)
	if not is_nan(p1) and type == "pos":
		marker["pos_x"] = _marker_f32(_marker_f32(p1) * 8.0)
	if not is_nan(p2) and type == "pos":
		marker["pos_y"] = _marker_f32(_marker_f32(p2) * 8.0)


# MapObjectives.ObjectiveMarker.control (MapObjectives.java:757-765):
# NaN p1 returns at once; world/minimap/autoscale toggle
# by Mathf.equal epsilon, drawLayer takes the float cast.
static func source_map_objectives_objective_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_objective_marker_control(result, type, p1)
	return {"marker": result}


# MapObjectives.ObjectiveMarker.setText(String, boolean)
# (MapObjectives.java:768, N2850): base body is empty;
# the same marker identity returns untouched, text and
# fetch are ignored (subclass overrides are separate).
static func source_map_objectives_objective_marker_set_text_state(marker: Dictionary, text: Variant, fetch: bool) -> Dictionary:
	return {"marker": marker, "calls": [], "changed": false}


# MapObjectives.ObjectiveMarker.setTexture(Object)
# (MapObjectives.java:770, N2850): base body is empty;
# the same marker identity returns untouched, texture
# is ignored (subclass overrides are separate).
static func source_map_objectives_objective_marker_set_texture_state(marker: Dictionary, texture: Variant) -> Dictionary:
	return {"marker": marker, "calls": [], "changed": false}


# MapObjectives.ObjectiveMarker.typeName() (MapObjectives.java:773-776):
#     public String typeName(){
#         String className = getClass().getSimpleName().replace("Marker", "");
#         return Core.bundle == null ? className : Core.bundle.get("marker." + className.toLowerCase() + ".name", className);
#     }
# Frame: The frame hands the class simple name plus the localized-or-null
# bundle value (the "marker." key is resolved by the frame). Decl-share
# only with the Objective variant (N2636), NOT a twin: the return line
# with the "marker." prefix is 0-hit in ledger exact_exprs.
static func source_map_objectives_objective_marker_type_name_state(class_simple_name: String, localized: Variant) -> Dictionary:
	return {"type_name": localized if localized != null else class_simple_name.replace("Marker", "")}


# MapObjectives.ObjectiveMarker.fetchText(String) (MapObjectives.java:778-802):
#     public static String fetchText(String text){
#         if(text == null) return "";
#
#         if(text.startsWith("@")){
#             String key = text.substring(1);
#             ...
#             return UI.formatIcons(out);
#         }else{
#             return UI.formatIcons(text);
#         }
#     }
# Frame: The frame hands the locale/bundle resolution precomputed
# (mobile_variant / base_variant / bundle_mobile / bundle_base); GD picks
# per the chain and applies formatIcons via SourceUIState (N2641).
static func source_map_objectives_objective_marker_fetch_text_state(text: Variant, mobile: bool, mobile_variant: Variant, base_variant: Variant, bundle_mobile: String, bundle_base: String, icon_codes: Dictionary, unicode_strs: Dictionary) -> Dictionary:
	if text == null:
		return {"text": ""}
	var s: String = text
	if not s.begins_with("@"):
		return {"text": SourceUIState.source_ui_format_icons_state(s, icon_codes, unicode_strs).get("formatted")}
	var out: String
	if mobile:
		if mobile_variant != null:
			out = mobile_variant
		elif base_variant != null:
			out = base_variant
		else:
			out = bundle_mobile
	else:
		out = base_variant if base_variant != null else bundle_base
	return {"text": SourceUIState.source_ui_format_icons_state(out, icon_codes, unicode_strs).get("formatted")}


# MapObjectives.ObjectiveMarker.write
# (MapObjectives.java:805-807): all marker fields are
# written by the Json writer; GD returns the call
# descriptor plus field keys in descriptor order,
# marker identity preserved.
static func source_map_objectives_objective_marker_write_state(marker: Dictionary) -> Dictionary:
	var fields: Array = marker.keys()
	return {"calls": [["json_write_fields"]], "marker": marker, "fields": fields, "field_count": fields.size()}


# MapObjectives.ObjectiveMarker.read (MapObjectives.java:810-813):
# readFields descriptor first, then the textureName
# has/getString branch verbatim -- set_texture op only
# when the key is present, marker identity preserved.
static func source_map_objectives_objective_marker_read_state(marker: Variant, has_texture_name: bool, texture_name: Variant) -> Dictionary:
	var calls: Array = [["json_read_fields"]]
	if has_texture_name:
		calls.append(["set_texture", texture_name])
	return {"calls": calls, "marker": marker, "has_texture_name": has_texture_name, "texture_name": texture_name if has_texture_name else null}


# MapObjectives.PosMarker.control (MapObjectives.java:822-833):
# super first, then pos.x/pos.y from p1/p2 times tilesize
# (8), each NaN-skipped on its own.
static func source_map_objectives_pos_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	return {"marker": result}


# MapObjectives.ShapeTextMarker.control (MapObjectives.java:914-935):
# super chain, p1 switch over font/text/align/flags/
# radius/rotation/color/shape, p2 labelFlags outline.
# flagBackground = 1, flagOutline = 2 (WorldLabelComp).
static func source_map_objectives_shape_text_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"fontSize":
				result["font_size"] = _marker_f32(p1)
			"textHeight":
				result["text_height"] = _marker_f32(p1)
			"textAlign":
				result["text_align"] = int(p1)
			"lineAlign":
				result["line_align"] = int(p1)
			"outline":
				result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 2, not _marker_equal_zero(p1))
			"labelFlags":
				result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 1, not _marker_equal_zero(p1))
			"radius":
				result["radius"] = _marker_f32(p1)
			"rotation":
				result["rotation"] = _marker_f32(p1)
			"color":
				result["color"] = _marker_color_from_double(p1)
			"shape":
				result["sides"] = int(p1)
	if not is_nan(p2) and type == "labelFlags":
		result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 2, not _marker_equal_zero(p2))
	return {"marker": result}


# MapObjectives.ShapeTextMarker.setText (MapObjectives.java:940-946):
# text is stored as-is; fetched_text is the frame-precomputed
# fetchText(text) result, taken only when fetch is true,
# otherwise the raw text itself (null stays null).
static func source_map_objectives_shape_text_marker_set_text_state(marker: Dictionary, text: Variant, fetch: bool, fetched_text: Variant) -> Dictionary:
	var result := marker.duplicate(true)
	result["text"] = text
	result["fetched_text"] = fetched_text if fetch else text
	return {"marker": result}


# MapObjectives.PointMarker.control (MapObjectives.java:986-994):
# super chain, p1 radius/stroke/color only.
static func source_map_objectives_point_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"radius":
				result["radius"] = _marker_f32(p1)
			"stroke":
				result["stroke"] = _marker_f32(p1)
			"color":
				result["color"] = _marker_color_from_double(p1)
	return {"marker": result}


# MapObjectives.ShapeMarker.control (MapObjectives.java:1045-1070):
# super chain, p1 switch, p2 shape fill / arc endAngle,
# p3 shape outline; p1/p2/p3 NaN-skipped independently.
static func source_map_objectives_shape_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"radius":
				result["radius"] = _marker_f32(p1)
			"stroke":
				result["stroke"] = _marker_f32(p1)
			"outline":
				result["outline"] = not _marker_equal_zero(p1)
			"rotation":
				result["rotation"] = _marker_f32(p1)
			"color":
				result["color"] = _marker_color_from_double(p1)
			"shape":
				result["sides"] = int(p1)
			"arc":
				result["start_angle"] = _marker_f32(p1)
	if not is_nan(p2):
		match type:
			"shape":
				result["fill"] = not _marker_equal_zero(p2)
			"arc":
				result["end_angle"] = _marker_f32(p2)
	if not is_nan(p3) and type == "shape":
		result["outline"] = not _marker_equal_zero(p3)
	return {"marker": result}


# MapObjectives.TextMarker.control (MapObjectives.java:1113-1129):
# super chain, p1 font/align/flags switch, p2 labelFlags
# outline; a NaN p1 still lets p2 apply.
static func source_map_objectives_text_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"fontSize":
				result["font_size"] = _marker_f32(p1)
			"textAlign":
				result["text_align"] = int(p1)
			"lineAlign":
				result["line_align"] = int(p1)
			"outline":
				result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 2, not _marker_equal_zero(p1))
			"labelFlags":
				result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 1, not _marker_equal_zero(p1))
	if not is_nan(p2) and type == "labelFlags":
		result["flags"] = _marker_bitmask(int(result.get("flags", 0)), 2, not _marker_equal_zero(p2))
	return {"marker": result}


# MapObjectives.TextMarker.setText (MapObjectives.java:1134-1140):
# same body as the ShapeText variant; fetched_text is the
# frame-precomputed fetchText(text), taken only when fetch.
static func source_map_objectives_text_marker_set_text_state(marker: Dictionary, text: Variant, fetch: bool, fetched_text: Variant) -> Dictionary:
	var result := marker.duplicate(true)
	result["text"] = text
	result["fetched_text"] = fetched_text if fetch else text
	return {"marker": result}


# MapObjectives.LineMarker.control (MapObjectives.java:1178-1206):
# super chain, endPos/stroke/color/outline from p1, endPos.y
# from p2, posi/colori indexed legs; an index other than
# 0/1 writes the Tmp scratch and leaves the marker alone.
# The color case sets BOTH color1 and color2 (color2 is
# mutated by fromDouble, color1 copies it).
static func source_map_objectives_line_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"endPos":
				result["end_pos_x"] = _marker_f32(_marker_f32(p1) * 8.0)
			"stroke":
				result["stroke"] = _marker_f32(p1)
			"color":
				var col := _marker_color_from_double(p1)
				result["color2"] = col
				result["color1"] = col.duplicate()
			"outline":
				result["outline"] = not _marker_equal_zero(p1)
	if not is_nan(p2) and type == "endPos":
		result["end_pos_y"] = _marker_f32(_marker_f32(p2) * 8.0)
	if not is_nan(p1) and not is_nan(p2):
		match type:
			"posi":
				if int(p1) == 0:
					result["pos_x"] = _marker_f32(_marker_f32(p2) * 8.0)
				elif int(p1) == 1:
					result["end_pos_x"] = _marker_f32(_marker_f32(p2) * 8.0)
			"colori":
				if int(p1) == 0:
					result["color1"] = _marker_color_from_double(p2)
				elif int(p1) == 1:
					result["color2"] = _marker_color_from_double(p2)
	if not is_nan(p1) and not is_nan(p3) and type == "posi":
		if int(p1) == 0:
			result["pos_y"] = _marker_f32(_marker_f32(p3) * 8.0)
		elif int(p1) == 1:
			result["end_pos_y"] = _marker_f32(_marker_f32(p3) * 8.0)
	return {"marker": result}


# MapObjectives.TextureMarker.control (MapObjectives.java:1234-1247):
# super chain, rotation/textureSize width/color from p1,
# textureSize height from p2; each NaN-skipped on its own.
static func source_map_objectives_texture_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float) -> Dictionary:
	var result := marker.duplicate(true)
	_pos_marker_control(result, type, p1, p2)
	if not is_nan(p1):
		match type:
			"rotation":
				result["rotation"] = _marker_f32(p1)
			"textureSize":
				result["width"] = _marker_f32(_marker_f32(p1) * 8.0)
			"color":
				result["color"] = _marker_color_from_double(p1)
	if not is_nan(p2) and type == "textureSize":
		result["height"] = _marker_f32(_marker_f32(p2) * 8.0)
	return {"marker": result}


# MapObjectives.TextureMarker.setTexture
# (MapObjectives.java:1269-1275): texture.value assigned
# first, headless guard returns before region work,
# fetchedRegion created only when null, lookupRegion
# descriptor with the precomputed lookup result.
static func source_map_objectives_texture_marker_set_texture_state(marker: Dictionary, texture: Variant, headless: bool, fetched_region: Variant, lookup_result: Variant) -> Dictionary:
	var result := marker.duplicate(true)
	result["texture_value"] = texture
	if headless:
		return {"marker": result, "texture": texture, "headless": true, "fetched_region": fetched_region, "created_fetched_region": false, "calls": []}
	return {"marker": result, "texture": texture, "headless": false, "fetched_region": lookup_result, "created_fetched_region": fetched_region == null, "calls": [["lookup_region", texture]]}


static func _marker_color_float_bits(value: float) -> float:
	# arc Color.fromDouble then toFloatBits: components are
	# byte/255f, packed ABGR via (int)(255 * component)
	# truncation, alpha compressed by the 0xfeffffff mask,
	# reinterpreted as float bits.
	var col := _marker_color_from_double(value)
	var r := int(_marker_f32(255.0 * float(col["r"])))
	var g := int(_marker_f32(255.0 * float(col["g"])))
	var b := int(_marker_f32(255.0 * float(col["b"])))
	var a := int(_marker_f32(255.0 * float(col["a"])))
	var packed := ((a << 24) | (b << 16) | (g << 8) | r) & 0xFEFFFFFF
	var bytes := PackedByteArray()
	bytes.resize(4)
	bytes.encode_u32(0, packed)
	return bytes.decode_float(0)


static func _quad_marker_set_pos(vertices: Array, i: int, x: float, y: float) -> void:
	if i >= 0 and i < 4:
		if not is_nan(x):
			vertices[i * 6] = _marker_f32(_marker_f32(x) * 8.0)
		if not is_nan(y):
			vertices[i * 6 + 1] = _marker_f32(_marker_f32(y) * 8.0)


static func _quad_marker_set_uv(vertices: Array, i: int, u: float, v: float, headless: bool, region: Dictionary) -> void:
	# setUv: headless returns at once; the fetched region
	# (u/u2/v/v2 plus wrap-clamp flags) is frame-precomputed,
	# including the setTexture resolution Java would do first.
	if headless:
		return
	if i >= 0 and i < 4:
		if not is_nan(u):
			var cu := _marker_f32(u)
			if bool(region.get("clamp_u", true)):
				cu = clampf(cu, 0.0, 1.0)
			var ru := _marker_f32(float(region.get("u", 0.0)))
			var ru2 := _marker_f32(float(region.get("u2", 1.0)))
			vertices[i * 6 + 3] = _marker_f32(ru + _marker_f32(cu * _marker_f32(ru2 - ru)))
		if not is_nan(v):
			var cv := _marker_f32(v)
			if bool(region.get("clamp_v", true)):
				cv = clampf(cv, 0.0, 1.0)
			var flipped := _marker_f32(1.0 - cv)
			var rv := _marker_f32(float(region.get("v", 0.0)))
			var rv2 := _marker_f32(float(region.get("v2", 1.0)))
			vertices[i * 6 + 4] = _marker_f32(rv + _marker_f32(flipped * _marker_f32(rv2 - rv)))


# MapObjectives.QuadMarker.control (MapObjectives.java:1302-1326):
# ObjectiveMarker super only (no pos legs); color writes
# the packed float bits into all four vertices, posi/uvi
# delegate to the setPos/setUv models, colori to setColor.
# Bug-faithful: the p2 pos leg writes vertices[1] from p1,
# not p2 -- a NaN p1 with a set p2 writes NaN there.
static func source_map_objectives_quad_marker_control_state(marker: Dictionary, type: String, p1: float, p2: float, p3: float, headless: bool, region: Dictionary) -> Dictionary:
	var result := marker.duplicate(true)
	_objective_marker_control(result, type, p1)
	var vertices: Array = result.get("vertices", [])
	if not is_nan(p1):
		match type:
			"color":
				var col := _marker_color_float_bits(p1)
				for i in 4:
					vertices[i * 6 + 2] = col
			"pos":
				vertices[0] = _marker_f32(_marker_f32(p1) * 8.0)
			"posi":
				_quad_marker_set_pos(vertices, int(p1), p2, p3)
			"uvi":
				_quad_marker_set_uv(vertices, int(p1), p2, p3, headless, region)
	if not is_nan(p2) and type == "pos":
		vertices[1] = _marker_f32(_marker_f32(p1) * 8.0)
	if not is_nan(p1) and not is_nan(p2) and type == "colori":
		var i := int(p1)
		if i >= 0 and i < 4:
			vertices[i * 6 + 2] = _marker_color_float_bits(p2)
	result["vertices"] = vertices
	return {"marker": result}


static func _quad_marker_unmap(x: float, from: float, to: float) -> float:
	# Mathf.equal(from, to): abs diff <= 0.000001f, float32.
	if absf(_marker_f32(_marker_f32(from) - _marker_f32(to))) <= _marker_f32(0.000001):
		return _marker_f32(x)
	return _marker_f32(_marker_f32(_marker_f32(x) - _marker_f32(from)) / _marker_f32(_marker_f32(to) - _marker_f32(from)))


# MapObjectives.QuadMarker.setTexture
# (MapObjectives.java:1331-1354): texture.value first,
# headless guard, firstUpdate from fetchedRegion null,
# lookupRegion descriptor; first update with mapRegion
# clears it and re-maps vertex uvs through setUv,
# otherwise unmaps against the pre-lookup region copy
# (Tmp.tr1) before setUv. The setUv region is the
# post-lookup region in both branches.
static func source_map_objectives_quad_marker_set_texture_state(marker: Dictionary, texture: Variant, headless: bool, fetched_region: Variant, map_region: bool, lookup_result: Dictionary, old_region: Dictionary) -> Dictionary:
	var result := marker.duplicate(true)
	result["texture_value"] = texture
	result["map_region"] = map_region
	if headless:
		return {"marker": result, "texture": texture, "headless": true, "first_update": false, "map_region": map_region, "fetched_region": fetched_region, "calls": []}
	var first_update: bool = fetched_region == null
	var vertices: Array = result.get("vertices", [])
	if first_update:
		if map_region:
			map_region = false
			for i in 4:
				_quad_marker_set_uv(vertices, i, float(vertices[i * 6 + 3]), float(vertices[i * 6 + 4]), false, lookup_result)
	else:
		for i in 4:
			var u := _quad_marker_unmap(float(vertices[i * 6 + 3]), float(old_region.get("u", 0.0)), float(old_region.get("u2", 1.0)))
			var v := _marker_f32(1.0 - _quad_marker_unmap(float(vertices[i * 6 + 4]), float(old_region.get("v", 0.0)), float(old_region.get("v2", 1.0))))
			_quad_marker_set_uv(vertices, i, u, v, false, lookup_result)
	result["vertices"] = vertices
	result["map_region"] = map_region
	return {"marker": result, "texture": texture, "headless": false, "first_update": first_update, "map_region": map_region, "fetched_region": lookup_result, "calls": [["lookup_region", texture]]}


# MapObjectives.QuadMarker.unmap (MapObjectives.java:
# 1356-1359): private in Java; epsilon-equal range
# returns x unchanged, otherwise float32 unmap
# arithmetic, NaN propagates.
static func source_map_objectives_quad_marker_unmap_state(x: float, from: float, to: float) -> Dictionary:
	var equal: bool = absf(_marker_f32(_marker_f32(from) - _marker_f32(to))) <= _marker_f32(0.000001)
	return {"value": _quad_marker_unmap(x, from, to), "equal": equal}


# MapObjectives.QuadMarker.setPos (MapObjectives.java:1361-1366):
# private in Java; index guarded 0..3, x/y NaN-skipped
# independently, both scaled by tilesize (8).
static func source_map_objectives_quad_marker_set_pos_state(marker: Dictionary, i: int, x: float, y: float) -> Dictionary:
	var result := marker.duplicate(true)
	var vertices: Array = result.get("vertices", [])
	_quad_marker_set_pos(vertices, i, x, y)
	result["vertices"] = vertices
	return {"marker": result}

# MapObjectives.QuadMarker.setColor (MapObjectives.java:
# 1368-1372): private in Java; index guarded 0..3, packed
# color float bits into the vertex color slot, no NaN
# guard on the color value itself.
static func source_map_objectives_quad_marker_set_color_state(marker: Dictionary, i: int, c: float) -> Dictionary:
	var result := marker.duplicate(true)
	var vertices: Array = result.get("vertices", [])
	if i >= 0 and i < 4:
		vertices[i * 6 + 2] = _marker_color_float_bits(c)
	result["vertices"] = vertices
	return {"marker": result}


# MapObjectives.QuadMarker.setUv (MapObjectives.java:
# 1374-1388): private in Java; headless returns at once,
# index guarded 0..3, region descriptor precomputed
# (setTexture resolution included), map/clamp faithful.
static func source_map_objectives_quad_marker_set_uv_state(marker: Dictionary, i: int, u: float, v: float, headless: bool, region: Dictionary) -> Dictionary:
	var result := marker.duplicate(true)
	var vertices: Array = result.get("vertices", [])
	_quad_marker_set_uv(vertices, i, u, v, headless, region)
	result["vertices"] = vertices
	return {"marker": result}


# MapObjectives.lookupRegion(Object, TextureRegion)
# (MapObjectives.java:1392-1413, N2828): kind-tagged
# presentation descriptor in Java branch order. String
# looks up the atlas first, then loaded assets, else the
# error region; assets check short-circuits when found.
# Unlockable sets fullIcon as-is. Logic display and canvas
# only take their branch when added -- not added falls
# through to the error region; canvas with a null texture
# updates but sets nothing.
static func source_map_objectives_lookup_region_state(kind: String, name: String, atlas_region: Variant, region_found: bool, assets_loaded: bool, asset_texture: Variant, error_region: Variant, full_icon: Variant, is_added: bool, canvas_texture: Variant) -> Dictionary:
	var ops: Array = []
	var assets_evaluated: bool = false
	var added_evaluated: bool = kind == "logic_display" or kind == "canvas"
	if kind == "string":
		ops.append(["atlas_find", name])
		if region_found:
			ops.append(["out_set", atlas_region])
			return {"ops": ops, "out_value": atlas_region, "out_set": true, "branch": "string_found", "assets_loaded_evaluated": false, "is_added_evaluated": false}
		assets_evaluated = true
		ops.append(["assets_is_loaded", name])
		if assets_loaded:
			ops.append(["assets_get", name])
			ops.append(["out_set", asset_texture])
			return {"ops": ops, "out_value": asset_texture, "out_set": true, "branch": "string_asset", "assets_loaded_evaluated": assets_evaluated, "is_added_evaluated": false}
		ops.append(["atlas_find", "error"])
		ops.append(["out_set", error_region])
		return {"ops": ops, "out_value": error_region, "out_set": true, "branch": "string_error", "assets_loaded_evaluated": assets_evaluated, "is_added_evaluated": false}
	if kind == "unlockable":
		ops.append(["out_set", full_icon])
		return {"ops": ops, "out_value": full_icon, "out_set": true, "branch": "unlockable", "assets_loaded_evaluated": false, "is_added_evaluated": false}
	if kind == "logic_display" and is_added:
		ops.append(["ensure_buffer"])
		ops.append(["get_buffer_region"])
		return {"ops": ops, "out_value": null, "out_set": false, "branch": "logic_display", "assets_loaded_evaluated": false, "is_added_evaluated": true}
	if kind == "canvas" and is_added:
		ops.append(["update_texture"])
		if canvas_texture != null:
			ops.append(["out_set", canvas_texture])
			return {"ops": ops, "out_value": canvas_texture, "out_set": true, "branch": "canvas", "assets_loaded_evaluated": false, "is_added_evaluated": true}
		return {"ops": ops, "out_value": null, "out_set": false, "branch": "canvas_null", "assets_loaded_evaluated": false, "is_added_evaluated": true}
	ops.append(["atlas_find", "error"])
	ops.append(["out_set", error_region])
	return {"ops": ops, "out_value": error_region, "out_set": true, "branch": "error", "assets_loaded_evaluated": false, "is_added_evaluated": added_evaluated}


# MapObjectives.prepareTexture (MapObjectives.java:
# 1415-1429): display/canvas kind plus isAdded guard in
# Java order; null-or-disposed resource resets the
# marker texture to error, otherwise the
# processCommands/updateTexture descriptor. Short
# circuit pinned: disposed not evaluated when the
# resource is null, isAdded not evaluated for other
# kinds.
static func source_map_objectives_prepare_texture_state(marker: Variant, kind: String, is_added: bool, resource_present: bool, resource_disposed: bool) -> Dictionary:
	var added_evaluated: bool = kind == "logic_display" or kind == "canvas"
	if kind == "logic_display" and is_added:
		if not resource_present or resource_disposed:
			return {"calls": [["set_texture", "error"]], "marker": marker, "branch": "display_error", "added_evaluated": true, "disposed_evaluated": resource_present}
		return {"calls": [["process_commands"]], "marker": marker, "branch": "display_process", "added_evaluated": true, "disposed_evaluated": true}
	if kind == "canvas" and is_added:
		if not resource_present or resource_disposed:
			return {"calls": [["set_texture", "error"]], "marker": marker, "branch": "canvas_error", "added_evaluated": true, "disposed_evaluated": resource_present}
		return {"calls": [["update_texture"]], "marker": marker, "branch": "canvas_update", "added_evaluated": true, "disposed_evaluated": true}
	return {"calls": [], "marker": marker, "branch": "none", "added_evaluated": added_evaluated, "disposed_evaluated": false}


# MapObjectives.TextureHolder.write
# (MapObjectives.java:1435-1443): instanceof branch
# in Java order -- string text, content name, building
# packed pos; any other value writes nothing. Frame
# value is a kind-tagged descriptor; GD returns the
# json writeValue call descriptor.
static func source_map_objectives_texture_holder_write_state(value: Dictionary) -> Dictionary:
	var kind: String = value.get("kind", "other")
	if kind == "string":
		var text: Variant = value.get("text")
		return {"calls": [["json_write_value", "string", text]], "written": true, "key": "string", "value": text}
	elif kind == "content":
		var content_name: Variant = value.get("name")
		return {"calls": [["json_write_value", "content", content_name]], "written": true, "key": "content", "value": content_name}
	elif kind == "building":
		var pos: Variant = value.get("pos")
		return {"calls": [["json_write_value", "building", pos]], "written": true, "key": "building", "value": pos}
	return {"calls": [], "written": false, "key": "", "value": null}

# MapObjectives.TextureHolder.read(Json, JsonValue)
# (N2842, MapObjectives.java:1445-1456): Json
# descriptor frame confirmed by main thread at
# numbering (precedents N2817, N2822, N2831).
# jsonData is a descriptor of present keys; the
# byName/world.build results are descriptor values
# (either may be null, value then null with no
# fallback). Branch order string, content,
# building, else the white string; has() checks
# short-circuit. The Json parameter is unused.
static func source_map_objectives_texture_holder_read_state(json_data: Dictionary, content_result: Variant, building_result: Variant) -> Dictionary:
	if json_data.has("string"):
		return {"value": {"kind": "string", "text": json_data.get("string")}, "branch": "string", "content_checked": false, "building_checked": false, "content_name": null, "building_pos": null}
	elif json_data.has("content"):
		return {"value": content_result, "branch": "content", "content_checked": true, "building_checked": false, "content_name": json_data.get("content"), "building_pos": null}
	elif json_data.has("building"):
		return {"value": building_result, "branch": "building", "content_checked": true, "building_checked": true, "content_name": null, "building_pos": json_data.get("building")}
	return {"value": {"kind": "string", "text": "white"}, "branch": "default", "content_checked": true, "building_checked": true, "content_name": null, "building_pos": null}
