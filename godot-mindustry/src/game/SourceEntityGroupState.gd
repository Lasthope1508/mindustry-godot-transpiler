# EntityGroup.java:19,35-44: frame is REQUIRED shared class-static lastId state,
# not a group instance. Transport local id exposes Java's postincrement result.
static func source_entity_group_next_id_state(frame: Dictionary) -> Dictionary:
	if frame["lastId"] >= 2147483645:
		frame["lastId"] = 0
	var id: int = frame["lastId"]
	frame["lastId"] = id + 1
	return {"id": id}


# Java void mutation. Wrap id+1 to int32 BEFORE integer max, including MAX_INT.
static func source_entity_group_check_next_id_state(frame: Dictionary, id: int) -> void:
	frame["lastId"] = maxi(frame["lastId"], _entity_group_java_int32(id + 1))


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


# Local Java-int semantic adapter, not a Java method or new gameplay state.
# value/low_bits are adapter temporaries; preserve low32 bits and signed bit.
static func _entity_group_java_int32(value: int) -> int:
	var low_bits: int = value & 0xFFFFFFFF
	return low_bits - 0x100000000 if low_bits >= 0x80000000 else low_bits
