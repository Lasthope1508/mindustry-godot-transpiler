extends RefCounted
class_name SourceTechTreeState

# TechTree.context() (N2613, TechTree.java:74-75):
#     public static @Nullable TechNode context(){
#         return context;
#     }
# A static field getter: the frame carries the
# field presence and the node dict already
# read. The absent branch returns null
# (TYPE_NIL) -- the @Nullable contract, never
# an empty dict or a sentinel node. TechTree
# lives in content/, not type/. This is the
# first function in this file.
static func source_tech_tree_context_state(context_present: bool, context_node: Dictionary) -> Dictionary:
	return {"context": context_node if context_present else null}

# TechTree.TechNode.localizedName() (N2628, TechTree.java:163-164):
#     public static class TechNode{
#         public String localizedName(){
#             return Core.bundle.get("techtree." + name, name);
#         }
# A bundle lookup: the localized name of the
# tech node, falling back to the node name
# when the bundle has no entry. The lookup
# is precomputed -- the frame carries the
# node name and the resolved localized
# string. Different from TechTree.context()
# (74) above, the static context getter.
# After context (74) in Java order.
static func source_tech_node_localized_name_state(name: String, localized: String) -> Dictionary:
	return {"localized_name": localized}

# TechTree.nodeRoot(String, UnlockableContent, Runnable) (N2701, TechTree.java:19-21):
#     public static TechNode nodeRoot(String name, UnlockableContent content, Runnable children){
#         return nodeRoot(name, content, false, children);
#     }
# A delegate descriptor: requireUnlock hard-coded
# false; research requirements precomputed (the
# twin callee body is not quoted). Children run in
# the core builder, pinned by children_run.
static func source_tech_tree_node_root_state(name: String, content: Variant, children: Variant, research_requirements: Array) -> Dictionary:
	return {"name": name, "content": content, "require_unlock": false, "requirements": research_requirements, "children": children, "children_run": true}

# TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) (N2705, TechTree.java:23-29):
# The core root builder: node() runs children first,
# then name and requiresUnlock are assigned and the
# root is appended to roots. Flattened frame: the
# roots list is copied, never mutated in place.
static func source_tech_tree_node_root_require_unlock_state(name: String, content: Variant, require_unlock: bool, children: Variant, research_requirements: Array, roots: Array) -> Dictionary:
	var root: Dictionary = {"name": name, "content": content, "require_unlock": require_unlock, "requirements": research_requirements, "children": children, "children_run": true}
	var out_roots: Array = roots.duplicate()
	out_roots.append(root)
	return {"name": name, "content": content, "require_unlock": require_unlock, "requirements": research_requirements, "children": children, "children_run": true, "roots": out_roots}

# TechTree.node(UnlockableContent, Runnable) (N2701, TechTree.java:31-33):
#     public static TechNode node(UnlockableContent content, Runnable children){
#         return node(content, content.researchRequirements(), children);
#     }
# Resolves through the requirements overload, so
# objectives end up null downstream.
static func source_tech_tree_node_children_state(content: Variant, children: Variant, research_requirements: Array) -> Dictionary:
	return {"content": content, "requirements": research_requirements, "objectives": null, "children": children, "children_run": true}

# TechTree.node(UnlockableContent, ItemStack[], Runnable) (N2701, TechTree.java:35-37):
#     public static TechNode node(UnlockableContent content, ItemStack[] requirements, Runnable children){
#         return node(content, requirements, null, children);
#     }
# Explicit requirements replace researchRequirements
# entirely; objectives hard-coded null.
static func source_tech_tree_node_requirements_state(content: Variant, requirements: Array, children: Variant) -> Dictionary:
	return {"content": content, "requirements": requirements, "objectives": null, "children": children, "children_run": true}

# TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) (N2705, TechTree.java:39-56):
# The core builder. Constructor objectives are
# precomputed in the frame; the argument objectives
# append after them. A SectorPreset context inserts
# SectorComplete at index 0 unless already present
# for that preset. Children run with this node as
# context, then the previous context is restored.
static func source_tech_tree_node_full_state(content: Variant, requirements: Array, objectives: Variant, children: Variant, ctor_objectives: Array, context: Dictionary) -> Dictionary:
	var out_objectives: Array = ctor_objectives.duplicate()
	if objectives != null:
		out_objectives.append_array(objectives)
	var inserted: bool = false
	if context.get("present", false) and context.get("is_sector_preset", false):
		var preset: Variant = context.get("content")
		var already: bool = false
		for objective in out_objectives:
			if objective is Dictionary and objective.get("type") == "SectorComplete" and objective.get("preset") == preset:
				already = true
				break
		if not already:
			out_objectives.insert(0, {"type": "SectorComplete", "preset": preset})
			inserted = true
	return {"content": content, "requirements": requirements, "objectives": out_objectives, "children": children, "children_run": true, "sector_complete_inserted": inserted, "context_restored": true}

# TechTree.node(UnlockableContent, Seq<Objective>, Runnable) (N2701, TechTree.java:58-60):
#     public static TechNode node(UnlockableContent content, Seq<Objective> objectives, Runnable children){
#         return node(content, content.researchRequirements(), objectives, children);
#     }
# Objectives pass through untouched; the sector
# parent insertion lives in the core builder.
static func source_tech_tree_node_objectives_state(content: Variant, objectives: Array, children: Variant, research_requirements: Array) -> Dictionary:
	return {"content": content, "requirements": research_requirements, "objectives": objectives, "children": children, "children_run": true}

# TechTree.node(UnlockableContent) (N2701, TechTree.java:62-64):
#     public static TechNode node(UnlockableContent block){
#         return node(block, () -> {});
#     }
# The single-arg form supplies an empty runnable:
# no children are ever declared under this node.
static func source_tech_tree_node_state(content: Variant, research_requirements: Array) -> Dictionary:
	return {"content": content, "requirements": research_requirements, "objectives": null, "children": "empty", "children_run": true}

# TechTree.nodeProduce(UnlockableContent, Seq<Objective>, Runnable) (N2701, TechTree.java:66-68):
#     public static TechNode nodeProduce(UnlockableContent content, Seq<Objective> objectives, Runnable children){
#         return node(content, content.researchRequirements(), objectives.add(new Produce(content)), children);
#     }
# Produce(content) is appended LAST. Java mutates
# the caller Seq; GD appends to a copy so the
# frame input stays untouched.
static func source_tech_tree_node_produce_objectives_state(content: Variant, objectives: Array, children: Variant, research_requirements: Array) -> Dictionary:
	var out: Array = objectives.duplicate()
	out.append({"type": "Produce", "content": content})
	return {"content": content, "requirements": research_requirements, "objectives": out, "children": children, "children_run": true}

# TechTree.nodeProduce(UnlockableContent, Runnable) (N2701, TechTree.java:70-72):
#     public static TechNode nodeProduce(UnlockableContent content, Runnable children){
#         return nodeProduce(content, new Seq<>(), children);
#     }
# Objectives start EMPTY here; the Produce append
# happens in the downstream overload.
static func source_tech_tree_node_produce_state(content: Variant, children: Variant, research_requirements: Array) -> Dictionary:
	return {"content": content, "requirements": research_requirements, "objectives": [], "children": children, "children_run": true}

# Flattened-traversal helper for TechNode.each: preorder
# indices over the flattened node list, self first.
static func _tech_node_preorder(nodes: Array, index: int, visited: Array) -> void:
	visited.append(index)
	for child in nodes[index].get("children", []):
		_tech_node_preorder(nodes, int(child), visited)

# TechTree.TechNode.each(Cons<TechNode>) (N2705, TechTree.java:142-147):
# Preorder including itself; the frame returns the
# visit list instead of invoking a consumer.
static func source_tech_node_each_state(nodes: Array, root_index: int) -> Dictionary:
	var visited: Array = []
	_tech_node_preorder(nodes, root_index, visited)
	var contents: Array = []
	for index in visited:
		contents.append(nodes[index].get("content"))
	return {"visited": visited, "visited_contents": contents}

# TechTree.TechNode.addDatabaseTab(UnlockableContent) (N2705, TechTree.java:150-152):
# Appends the tab to every node in the subtree,
# self included, duplicates kept. Input untouched.
static func source_tech_node_add_database_tab_state(nodes: Array, root_index: int, tab: Variant) -> Dictionary:
	var visited: Array = []
	_tech_node_preorder(nodes, root_index, visited)
	var out: Array = nodes.duplicate(true)
	for index in visited:
		var tabs: Array = out[index].get("database_tabs", [])
		tabs.append(tab)
		out[index]["database_tabs"] = tabs
	return {"nodes": out, "visited": visited}

# TechTree.TechNode.addPlanet(Planet) (N2705, TechTree.java:155-157):
# Appends the planet to shown_planets of every node
# in the subtree, self included, duplicates kept.
static func source_tech_node_add_planet_state(nodes: Array, root_index: int, planet: Variant) -> Dictionary:
	var visited: Array = []
	_tech_node_preorder(nodes, root_index, visited)
	var out: Array = nodes.duplicate(true)
	for index in visited:
		var planets: Array = out[index].get("shown_planets", [])
		planets.append(planet)
		out[index]["shown_planets"] = planets
	return {"nodes": out, "visited": visited}

# TechTree.TechNode.icon() (N2802,
# TechTree.java:159-161): the explicit icon when
# set, otherwise a fresh TextureRegionDrawable
# wrapping content.uiIcon. Frame: entity
# descriptor; the created wrapper is a descriptor
# dict carrying the ui icon by identity, and
# every null-icon call creates a NEW wrapper
# (never cached on the node).
static func source_tech_node_icon_state(icon: Variant, content_ui_icon: Variant) -> Dictionary:
	if icon == null:
		return {"icon": {"texture_region_drawable": content_ui_icon}, "created": true}
	return {"icon": icon, "created": false}

# TechTree.TechNode.setupRequirements (TechTree.java:167-174):
# finished amounts arrive precomputed (settings read not
# ported); settings absent zeroes every finished amount.
# Null requirements throw like the Java length read.
static func source_tech_node_setup_requirements_state(requirements: Variant, content_name: String, settings_present: bool, finished_amounts: Array) -> Dictionary:
	if requirements == null:
		return {"requirements": null, "finished_requirements": null, "settings_keys": [], "throws": true}
	var req: Array = requirements.duplicate(true)
	var finished: Array = []
	var keys: Array = []
	for i in req.size():
		var item: String = str(req[i].get("item", ""))
		keys.append("req-" + content_name + "-" + item)
		var amount: int = int(finished_amounts[i]) if settings_present and i < finished_amounts.size() else 0
		finished.append({"item": item, "amount": amount})
	return {"requirements": req, "finished_requirements": finished, "settings_keys": keys, "throws": false}

# TechTree.TechNode.reset (TechTree.java:178-183): zeroes
# every finished amount, then save() as a descriptor flag
# plus its req- keys; the settings write is not ported.
# Null finished throws before save is reached.
static func source_tech_node_reset_state(finished_requirements: Variant, content_name: String) -> Dictionary:
	if finished_requirements == null:
		return {"finished_requirements": null, "save_called": false, "settings_keys": [], "throws": true}
	var out: Array = finished_requirements.duplicate(true)
	var keys: Array = []
	for stack in out:
		stack["amount"] = 0
		keys.append("req-" + content_name + "-" + str(stack.get("item", "")))
	return {"finished_requirements": out, "save_called": true, "settings_keys": keys, "throws": false}

# TechTree.TechNode.remove() (N2705, TechTree.java:186-191):
# Removes only from all and from the parent children
# list; own children and parent pointer stay. A root
# has no parent step. Inputs untouched.
static func source_tech_node_remove_state(nodes: Array, all: Array, node_index: int) -> Dictionary:
	var out_all: Array = all.duplicate()
	var removed_from_all: bool = out_all.has(node_index)
	if removed_from_all:
		out_all.erase(node_index)
	var out: Array = nodes.duplicate(true)
	var parent: int = int(nodes[node_index].get("parent", -1))
	var removed_from_parent: bool = false
	if parent >= 0:
		var siblings: Array = out[parent].get("children", [])
		removed_from_parent = siblings.has(node_index)
		if removed_from_parent:
			siblings.erase(node_index)
			out[parent]["children"] = siblings
	return {"all": out_all, "nodes": out, "removed_from_all": removed_from_all, "removed_from_parent": removed_from_parent}

# TechTree.TechNode.save() (N2747, TechTree.java:194-202):
# puts req-<content>-<item> only when the finished amount
# differs from the current settings value; the settings copy
# is updated on each put, so a duplicate item later in the
# list reads the just-written amount like Java.
static func source_tech_node_save_state(content_name: String, finished_requirements: Array, settings_current: Array) -> Dictionary:
	var current: Dictionary = {}
	var ops: Array = []
	for i in range(finished_requirements.size()):
		var stack: Dictionary = finished_requirements[i]
		var key: String = "req-" + content_name + "-" + str(stack.get("item", ""))
		var existing: int = int(current.get(key, settings_current[i] if i < settings_current.size() else 0))
		if existing != int(stack.get("amount", 0)):
			ops.append({"op": "put", "key": key, "value": int(stack.get("amount", 0))})
			current[key] = int(stack.get("amount", 0))
	return {"settings_ops": ops}

# ErekirTechTree.rebalanceBullet(BulletType) (N2724,
# ErekirTechTree.java:19-23): first sighting of a
# bullet id joins the balanced set and scales damage
# by 0.75 in float32; repeats leave damage untouched.
# TRAP (once per id): the scaling never compounds.
static func source_erekir_tech_tree_rebalance_bullet_state(balanced: Array, bullet_id: int, damage: float) -> Dictionary:
	var out: Array = balanced.duplicate()
	var added: bool = not out.has(bullet_id)
	var new_damage: float = damage
	if added:
		out.append(bullet_id)
		var packed := PackedFloat32Array([damage])
		packed[0] = packed[0] * 0.75
		new_damage = packed[0]
	return {"balanced": out, "damage": new_damage, "added": added}

# Loadouts.load() (N2802, Loadouts.java:12-17):
# the four stock core schematics decoded from
# embedded base64 in field order. Frame: base64
# callee-result descriptor confirmed by the main
# thread at numbering 2026-12-16 (research C8-39
# SLOT-B7, precedent N2762): Schematics.
# readBase64 results arrive precomputed and GD
# only sequences the read ops and assignments;
# fail_at models a readBase64 throw at that
# index, leaving earlier assignments in place
# and later fields untouched.
static func source_loadouts_load_state(basic_shard: Variant, basic_foundation: Variant, basic_nucleus: Variant, basic_bastion: Variant, fail_at: int) -> Dictionary:
	var fields: Array = ["basicShard", "basicFoundation", "basicNucleus", "basicBastion"]
	var encoded: Array = ["bXNjaAF4nGNgZmBmZmDJS8xNZZDJKCkpKLbS16/MLy0p1UtK1XcNi/Q3cKwwyqkyYOBOSS1OLsosKMnMz2NgYGDLSUxKzSlmYIqOZWTgSs4vStUtzkgsSgFKMYIQkAAAhSEXTA==", "bXNjaAF4nGNgYWBhZmDJS8xNZWBNSk3MK2bgTkktTi7KLCjJzM9jYGBgy0lMSs0pZmCKjmVk4E/OL0rVTcsvzUtJhMozghCQAACx6RHB", "bXNjaAF4nA3CwQ2AIBAEwAXFjxRBA1ZkfCDcgwh3BiTG7iUzMDATZvaFYGOK7pPuLpYXa6QWarqfJAxVsGR/Um7Q+6Fgg1TauIdMvQFQgB7wAza8E4M=", "bXNjaAF4nGNgYWBhZmDJS8xNZWBNzMsEUtwpqcXJRZkFJZn5eQyClfmlCin5Cnn5JQqpFZnFJVwMbDmJSak5xQxM0bGMDDzJ+UWpukmJxWDVDAyMIAQkACMdFqE="]
	var results: Array = [basic_shard, basic_foundation, basic_nucleus, basic_bastion]
	var ops: Array = []
	var assignments: Dictionary = {}
	for i in fields.size():
		ops.append({"op": "read_base64", "field": fields[i], "base64": encoded[i]})
		if i == fail_at:
			return {"ops": ops, "assignments": assignments, "throws": true}
		assignments[fields[i]] = results[i]
	return {"ops": ops, "assignments": assignments, "throws": false}


# ErekirTechTree.rebalance() (N2802,
# ErekirTechTree.java:26-48): one 0.75 damage
# scaling per bullet id across Erekir unit
# weapons and non-serpulo-requirement turrets.
# Frame: entity descriptor; instanceof legs and
# the serpulo-requirement scan arrive precomputed
# per unit/block, and each rebalanceBullet call
# is an op carrying the once-per-id result (the
# balanced set threads through units first, then
# blocks, in Java order). TRAP (requirement
# gate): a turret whose requirements are all
# serpulo items is skipped entirely, whatever
# its kind. TRAP (kind chain): ItemTurret and
# ContinuousLiquidTurret iterate ammoTypes
# values; only the plain ContinuousTurret leg
# reads shootType.
static func source_erekir_tech_tree_rebalance_state(units: Array, blocks: Array, balanced: Array) -> Dictionary:
	var ops: Array = []
	var balanced_out: Array = balanced.duplicate()
	var bullet_damages: Dictionary = {}
	for unit in units:
		var u: Dictionary = unit if unit is Dictionary else {}
		if u.get("is_erekir", false):
			for weapon in u.get("weapons", []):
				var w: Dictionary = weapon if weapon is Dictionary else {}
				var res: Dictionary = source_erekir_tech_tree_rebalance_bullet_state(balanced_out, int(w.get("bullet_id", 0)), float(w.get("damage", 0.0)))
				balanced_out = res.get("balanced")
				bullet_damages[int(w.get("bullet_id", 0))] = res.get("damage")
				ops.append({"op": "rebalance_bullet", "bullet_id": int(w.get("bullet_id", 0)), "added": res.get("added"), "damage": res.get("damage")})
	for block in blocks:
		var b: Dictionary = block if block is Dictionary else {}
		var kind: String = str(b.get("kind", ""))
		if (kind == "item_turret" or kind == "continuous_liquid_turret" or kind == "continuous_turret") and b.get("has_non_serpulo_requirement", false):
			var bullets: Array = []
			if kind == "continuous_turret":
				if b.get("shoot_bullet") != null:
					bullets = [b.get("shoot_bullet")]
			else:
				bullets = b.get("ammo_bullets", [])
			for bullet in bullets:
				var bt: Dictionary = bullet if bullet is Dictionary else {}
				var res2: Dictionary = source_erekir_tech_tree_rebalance_bullet_state(balanced_out, int(bt.get("bullet_id", 0)), float(bt.get("damage", 0.0)))
				balanced_out = res2.get("balanced")
				bullet_damages[int(bt.get("bullet_id", 0))] = res2.get("damage")
				ops.append({"op": "rebalance_bullet", "bullet_id": int(bt.get("bullet_id", 0)), "added": res2.get("added"), "damage": res2.get("damage")})
	return {"ops": ops, "balanced": balanced_out, "bullet_damages": bullet_damages}


# ErekirTechTree.load() (content/ErekirTechTree.java:50-470, N2845):
# assign-list descriptor in exact Java preorder (152 nodes: root,
# 133 node, 18 nodeProduce); objectives are descriptor pairs only.
# A throw at one node leg skips every later leg and the techTree
# assignment; rebalance and cost multipliers run before the root.
static func source_erekir_tech_tree_load_state(throw_at: int, error: Variant) -> Dictionary:
	var contents: Array = ["coreBastion", "duct", "ductRouter", "ductBridge", "armoredDuct", "surgeConveyor", "surgeRouter", "unitCargoLoader", "unitCargoUnloadPoint", "overflowDuct", "underflowDuct", "reinforcedContainer", "ductUnloader", "reinforcedVault", "reinforcedMessage", "canvas", "largeCanvas", "reinforcedPayloadConveyor", "payloadMassDriver", "payloadLoader", "payloadUnloader", "largePayloadMassDriver", "constructor", "smallDeconstructor", "largeConstructor", "deconstructor", "reinforcedPayloadRouter", "plasmaBore", "impactDrill", "largePlasmaBore", "eruptionDrill", "largeCliffCrusher", "turbineCondenser", "beamNode", "ventCondenser", "chemicalCombustionChamber", "pyrolysisGenerator", "fluxReactor", "neoplasiaReactor", "beamTower", "beamLink", "regenProjector", "buildTower", "shockwaveTower", "reinforcedConduit", "reinforcedPump", "reinforcedLiquidJunction", "reinforcedBridgeConduit", "reinforcedLiquidRouter", "reinforcedLiquidContainer", "reinforcedLiquidTank", "cliffCrusher", "siliconArcFurnace", "electrolyzer", "oxidationChamber", "surgeCrucible", "heatRedirector", "electricHeater", "slagHeater", "atmosphericConcentrator", "cyanogenSynthesizer", "carbideCrucible", "phaseSynthesizer", "phaseHeater", "heatRouter", "smallHeatRedirector", "slagIncinerator", "breach", "berylliumWall", "berylliumWallLarge", "tungstenWall", "tungstenWallLarge", "blastDoor", "reinforcedSurgeWall", "reinforcedSurgeWallLarge", "shieldedWall", "carbideWall", "carbideWallLarge", "diffuse", "sublimate", "afflict", "titan", "lustre", "smite", "disperse", "scathe", "malign", "radar", "coreCitadel", "coreAcropolis", "tankFabricator", "UnitTypes.stell", "unitRepairTower", "shipFabricator", "UnitTypes.elude", "mechFabricator", "UnitTypes.merui", "tankRefabricator", "UnitTypes.locus", "mechRefabricator", "UnitTypes.cleroi", "shipRefabricator", "UnitTypes.avert", "primeRefabricator", "UnitTypes.precept", "UnitTypes.anthicus", "UnitTypes.obviate", "tankAssembler", "UnitTypes.vanquish", "UnitTypes.conquer", "shipAssembler", "UnitTypes.quell", "UnitTypes.disrupt", "mechAssembler", "UnitTypes.tecta", "UnitTypes.collaris", "basicAssemblerModule", "onset", "aegis", "lake", "intersect", "atlas", "split", "basin", "marsh", "ravine", "caldera", "stronghold", "crevice", "siege", "crossroads", "karst", "origin", "peaks", "Items.beryllium", "Items.sand", "Items.silicon", "Items.oxide", "Liquids.water", "Liquids.ozone", "Liquids.hydrogen", "Liquids.nitrogen", "Liquids.cyanogen", "Liquids.neoplasm", "Items.graphite", "Items.tungsten", "Liquids.slag", "Liquids.arkycite", "Items.thorium", "Items.carbide", "Items.surgeAlloy", "Items.phaseFabric"]
	var kinds: Array = ["nodeRoot", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "node", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce", "nodeProduce"]
	var parents: Array = [-1, 0, 1, 2, 3, 4, 5, 3, 7, 2, 9, 9, 11, 11, 2, 14, 15, 1, 17, 18, 19, 20, 18, 22, 23, 23, 17, 0, 27, 28, 29, 29, 0, 32, 33, 34, 35, 36, 37, 33, 39, 33, 41, 42, 32, 44, 44, 46, 46, 48, 49, 32, 51, 52, 53, 54, 54, 56, 57, 57, 59, 57, 61, 62, 57, 64, 53, 0, 67, 68, 68, 70, 71, 70, 73, 74, 70, 76, 67, 78, 79, 80, 81, 82, 78, 84, 85, 67, 0, 88, 0, 90, 90, 90, 93, 93, 95, 95, 97, 97, 99, 99, 101, 101, 103, 103, 103, 101, 107, 108, 107, 110, 111, 107, 113, 114, 107, 0, 117, 118, 118, 120, 121, 121, 123, 124, 125, 126, 127, 128, 129, 130, 131, 124, 0, 134, 135, 136, 134, 138, 139, 140, 140, 142, 134, 144, 145, 145, 145, 148, 145, 150]
	var objectives: Array = [[], [["OnPlanet", "Planets.erekir"]], [], [], [], [], [], [], [], [["OnSector", "aegis"]], [], [], [], [], [["OnSector", "aegis"]], [], [], [["OnSector", "atlas"]], [["Research", "siliconArcFurnace"], ["OnSector", "split"]], [], [], [], [["OnSector", "split"]], [["OnSector", "peaks"]], [["OnSector", "siege"]], [["OnSector", "siege"]], [], [], [["OnSector", "aegis"]], [["OnSector", "caldera"]], [["OnSector", "stronghold"]], [["OnSector", "stronghold"]], [], [], [["OnSector", "aegis"]], [["OnSector", "basin"]], [["OnSector", "crevice"]], [["OnSector", "crossroads"], ["Research", "cyanogenSynthesizer"]], [["OnSector", "karst"]], [["OnSector", "peaks"]], [["OnSector", "crossroads"]], [["OnSector", "peaks"]], [["OnSector", "stronghold"]], [["OnSector", "siege"]], [["OnSector", "aegis"]], [["OnSector", "basin"]], [], [], [], [], [["SectorComplete", "intersect"]], [], [], [["OnSector", "atlas"]], [["Research", "tankRefabricator"], ["OnSector", "marsh"]], [["OnSector", "ravine"]], [["OnSector", "ravine"]], [["OnSector", "ravine"], ["Research", "afflict"]], [["OnSector", "caldera"]], [["OnSector", "caldera"]], [["OnSector", "siege"]], [["OnSector", "crevice"]], [["OnSector", "karst"]], [["Research", "phaseSynthesizer"]], [], [], [["OnSector", "basin"]], [["Research", "siliconArcFurnace"], ["Research", "tankFabricator"]], [], [], [], [], [], [], [], [], [], [], [["OnSector", "lake"]], [["OnSector", "marsh"]], [["OnSector", "ravine"]], [["OnSector", "stronghold"]], [["OnSector", "crevice"]], [["OnSector", "karst"]], [["OnSector", "stronghold"]], [["OnSector", "siege"]], [["SectorComplete", "karst"]], [["Research", "beamNode"], ["Research", "turbineCondenser"], ["Research", "tankFabricator"], ["OnSector", "SectorPresets.aegis"]], [["SectorComplete", "peaks"]], [["SectorComplete", "siege"]], [["Research", "siliconArcFurnace"], ["Research", "plasmaBore"], ["Research", "turbineCondenser"]], [], [["OnSector", "ravine"], ["Research", "mechRefabricator"]], [["OnSector", "lake"]], [], [["OnSector", "intersect"]], [], [["OnSector", "atlas"]], [], [["OnSector", "basin"]], [], [["OnSector", "peaks"]], [], [["OnSector", "stronghold"]], [], [], [], [["OnSector", "siege"], ["Research", "constructor"], ["Research", "atmosphericConcentrator"]], [], [["OnSector", "karst"]], [["OnSector", "crossroads"]], [], [["OnSector", "karst"]], [["OnSector", "crossroads"]], [], [["OnSector", "karst"]], [["SectorComplete", "karst"]], [], [["SectorComplete", "onset"], ["Research", "ductRouter"], ["Research", "ductBridge"]], [["SectorComplete", "aegis"]], [["SectorComplete", "aegis"], ["SectorComplete", "lake"], ["Research", "ventCondenser"], ["Research", "shipFabricator"]], [["SectorComplete", "intersect"], ["Research", "mechFabricator"]], [["SectorComplete", "atlas"], ["Research", "reinforcedPayloadConveyor"], ["Research", "reinforcedContainer"]], [["SectorComplete", "atlas"]], [["SectorComplete", "basin"]], [["SectorComplete", "marsh"], ["Research", "Liquids.slag"]], [["SectorComplete", "peaks"], ["SectorComplete", "ravine"], ["Research", "heatRedirector"]], [["SectorComplete", "caldera"], ["Research", "coreCitadel"]], [["SectorComplete", "stronghold"]], [["SectorComplete", "crevice"]], [["SectorComplete", "siege"]], [["SectorComplete", "crossroads"], ["Research", "coreAcropolis"]], [["SectorComplete", "karst"], ["Research", "coreAcropolis"], ["Research", "UnitTypes.vanquish"], ["Research", "UnitTypes.disrupt"], ["Research", "UnitTypes.collaris"], ["Research", "malign"], ["Research", "basicAssemblerModule"], ["Research", "neoplasiaReactor"]], [["SectorComplete", "marsh"], ["SectorComplete", "split"]], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
	var done: Array = []
	var done_kinds: Array = []
	var done_parents: Array = []
	var done_objectives: Array = []
	for i in range(contents.size()):
		done.append(contents[i])
		done_kinds.append(kinds[i])
		done_parents.append(parents[i])
		done_objectives.append(objectives[i])
		if i == throw_at:
			return {"assignments": done, "kinds": done_kinds, "parents": done_parents, "objectives": done_objectives, "root_name": "erekir", "root_content": "coreBastion", "root_flag": true, "rebalance_called": true, "cost_default": 0.9, "cost_overrides": [["oxide", 0.5], ["surgeAlloy", 0.7], ["carbide", 0.3], ["phaseFabric", 0.2]], "context_cost_assigned": i > 0, "tech_tree_assigned": false, "throws": true, "error": error, "completed": i}
	return {"assignments": done, "kinds": done_kinds, "parents": done_parents, "objectives": done_objectives, "root_name": "erekir", "root_content": "coreBastion", "root_flag": true, "rebalance_called": true, "cost_default": 0.9, "cost_overrides": [["oxide", 0.5], ["surgeAlloy", 0.7], ["carbide", 0.3], ["phaseFabric", 0.2]], "context_cost_assigned": true, "tech_tree_assigned": true, "throws": false, "error": null, "completed": contents.size()}
