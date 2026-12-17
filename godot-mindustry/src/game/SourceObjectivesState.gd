extends RefCounted
class_name SourceObjectivesState


# Objectives family (N2635, batch C8-31
# SLOT-A17 -- Tier A). Fifteen accessors of
# mindustry.game.Objectives (Objectives.java):
# Research (21-36), Produce (49-62),
# SectorComplete (75-87), OnSector (100-112),
# OnPlanet (125-137). Each class contributes
# complete, display and toString.
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the draft order within the family.


# Objectives.Research.complete() (Objectives.java:21-36):
#         public boolean complete(){
#             return content.unlockedHost();
# Frame: The unlockedHost() predicate is live (reads net.client and researched); the frame hands the resolved bool.
static func source_objectives_research_complete_state(complete: bool) -> Dictionary:
	return {"complete": complete}


# Objectives.Research.display() (Objectives.java:21-36):
#         public String display(){
#             return Core.bundle.format("requirement.research",
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string. TODO from Java: broken for multi tech nodes.
static func source_objectives_research_display_state(display_text: String) -> Dictionary:
	return {"display": display_text}


# Objectives.Research.toString() (Objectives.java:21-36):
#         public String toString(){
#             return "research: " + content;
# Frame: The content is passed as its display string; UnlockableContent.toString is NOT ported here (MappableContent.toString twin, N1784).
static func source_objectives_research_to_string_state(content_name: String) -> Dictionary:
	return {"to_string": "research: " + content_name}


# Objectives.Produce.complete() (Objectives.java:49-62):
#         public boolean complete(){
#             return content.unlockedHost();
# Frame: The unlockedHost() predicate is live (reads net.client and researched); the frame hands the resolved bool.
static func source_objectives_produce_complete_state(complete: bool) -> Dictionary:
	return {"complete": complete}


# Objectives.Produce.display() (Objectives.java:49-62):
#         public String display(){
#             return Core.bundle.format("requirement.produce",
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string.
static func source_objectives_produce_display_state(display_text: String) -> Dictionary:
	return {"display": display_text}


# Objectives.Produce.toString() (Objectives.java:49-62):
#         public String toString(){
#             return "produce: " + content;
# Frame: The content is passed as its display string; UnlockableContent.toString is NOT ported here (MappableContent.toString twin, N1784).
static func source_objectives_produce_to_string_state(content_name: String) -> Dictionary:
	return {"to_string": "produce: " + content_name}


# Objectives.SectorComplete.complete() (Objectives.java:75-87):
#         public boolean complete(){
#             return preset.sector.save != null && preset.sector.isCaptured() && preset.sector.hasBase();
# Frame: All three conditions (save present, isCaptured, hasBase) are live; the frame folds them into one precomputed bool.
static func source_objectives_sectorcomplete_complete_state(complete: bool) -> Dictionary:
	return {"complete": complete}


# Objectives.SectorComplete.display() (Objectives.java:75-87):
#         public String display(){
#             return Core.bundle.format("requirement.capture", preset.localizedName);
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string.
static func source_objectives_sectorcomplete_display_state(display_text: String) -> Dictionary:
	return {"display": display_text}


# Objectives.SectorComplete.toString() (Objectives.java:75-87):
#         public String toString(){
#             return "sectorComplete: " + preset;
# Frame: The preset is passed as its display string; SectorPreset.toString is NOT ported here.
static func source_objectives_sectorcomplete_to_string_state(preset_name: String) -> Dictionary:
	return {"to_string": "sectorComplete: " + preset_name}


# Objectives.OnSector.complete() (Objectives.java:100-112):
#         public boolean complete(){
#             return preset.sector.hasBase();
# Frame: The hasBase() predicate is live; the frame hands the resolved bool.
static func source_objectives_onsector_complete_state(complete: bool) -> Dictionary:
	return {"complete": complete}


# Objectives.OnSector.display() (Objectives.java:100-112):
#         public String display(){
#             return Core.bundle.format("requirement.onsector", preset.localizedName);
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string.
static func source_objectives_onsector_display_state(display_text: String) -> Dictionary:
	return {"display": display_text}


# Objectives.OnSector.toString() (Objectives.java:100-112):
#         public String toString(){
#             return "onSector: " + preset;
# Frame: The preset is passed as its display string; SectorPreset.toString is NOT ported here.
static func source_objectives_onsector_to_string_state(preset_name: String) -> Dictionary:
	return {"to_string": "onSector: " + preset_name}


# Objectives.OnPlanet.complete() (Objectives.java:125-137):
#         public boolean complete(){
#             return planet.sectors.contains(Sector::hasBase);
# Frame: The any-sector-has-base scan is live; the frame hands the resolved bool.
static func source_objectives_onplanet_complete_state(complete: bool) -> Dictionary:
	return {"complete": complete}


# Objectives.OnPlanet.display() (Objectives.java:125-137):
#         public String display(){
#             return Core.bundle.format("requirement.onplanet", planet.localizedName);
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string.
static func source_objectives_onplanet_display_state(display_text: String) -> Dictionary:
	return {"display": display_text}


# Objectives.OnPlanet.toString() (Objectives.java:125-137):
#         public String toString(){
#             return "onPlanet: " + planet;
# Frame: The planet is passed as its display string; Planet.toString is NOT ported here.
static func source_objectives_onplanet_to_string_state(planet_name: String) -> Dictionary:
	return {"to_string": "onPlanet: " + planet_name}



# Objectives.Objective.build(Table) (Objectives.java:151-153, N2828):
# the interface default body is empty; the table is untouched and no
# ops are recorded. Concrete objective overrides are not ported here.
static func source_objective_build_state(table: Variant) -> Dictionary:
	return {"table": table, "ops": []}
