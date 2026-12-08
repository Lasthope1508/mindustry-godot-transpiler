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
