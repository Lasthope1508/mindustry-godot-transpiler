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
