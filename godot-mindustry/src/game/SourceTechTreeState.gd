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
