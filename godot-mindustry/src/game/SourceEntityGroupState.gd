# EntityGroup.java:177-179,227-229,235-237 at pinned upstream.
# Pure source queries only; generated dispatch and live group lifecycle deferred.
# map is an opaque nullable IntMap reference. array contains logical Seq entries,
# not backing capacity; neither collection nor its entity identities are changed.
# EntityGroup.useTree(), Java173-175: nullable opaque QuadTree presence only.
static func source_entity_group_use_tree_state(tree: Variant) -> Dictionary:
	return {"use_tree": tree != null}


static func source_entity_group_mapping_enabled_state(map: Variant) -> Dictionary:
	return {"mapping_enabled": map != null}


static func source_entity_group_is_empty_state(array: Array) -> Dictionary:
	return {"is_empty": array.size() == 0}


static func source_entity_group_size_state(array: Array) -> Dictionary:
	return {"size": array.size()}
