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
