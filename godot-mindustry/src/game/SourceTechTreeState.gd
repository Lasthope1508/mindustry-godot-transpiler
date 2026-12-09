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
