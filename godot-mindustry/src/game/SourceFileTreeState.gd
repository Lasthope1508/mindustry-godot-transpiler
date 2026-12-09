extends RefCounted
class_name SourceFileTreeState

# FileTree family (N2628, batch C8-30 SLOT-A10 -- Tier A).
# Two delegates of mindustry.core.FileTree: get/1
# delegates into get/2 (real-work, not ported)
# and resolve/1 delegates into get/1. The frame
# carries the already-resolved file as a path
# String, or null when get/2 found nothing --
# the live Fi object is never carried into the
# frame. Function order follows the Java order
# within the family.

# FileTree.get(String) (FileTree.java:25-26):
#     public Fi get(String path){
#         return get(path, false);
#     }
# Delegates into get(String, boolean) with
# the search flag false (real-work, not
# ported here). The frame carries the
# resolved file as a path String, or null
# when nothing was found -- Variant
# because it may be null.
static func source_file_tree_get_state(resolved_path) -> Dictionary:
	return {"file": resolved_path}

# FileTree.resolve(String) (FileTree.java:48-49):
#     public Fi resolve(String fileName){
#         return get(fileName);
#     }
# Delegates into get/1 above: resolve is
# get with the file name. Same frame --
# the resolved file as a path String, or
# null when nothing was found. After
# get (25) in Java order.
static func source_file_tree_resolve_state(resolved_path) -> Dictionary:
	return {"file": resolved_path}
