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
