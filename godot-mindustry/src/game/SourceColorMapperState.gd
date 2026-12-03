# Source: mindustry.world.ColorMapper, ColorMapper.java:9-23.
# Pure source-method state helpers. Callers supply the existing static map,
# Blocks.air identity and ordered content block/packed mapColor.rgba() rows.
# Generated dispatch, live bootstrap and Arc bucket/color internals are deferred.

# Color.rgba8888(0, 0, 0, 1) from Arc Color.java:211-213:
# ((int)(r*255)<<24)|((int)(g*255)<<16)|((int)(b*255)<<8)|(int)(a*255)
# evaluates to 0x000000ff, exactly255; this is a source constant, not a default.
const OPAQUE_BLACK_RGBA := 255


# ColorMapper.get(int color), Java11-13. Arc IntMap.get(key, defaultValue)
# returns a stored null unchanged, including the zero-key slot (Java330-350).
static func source_color_mapper_get_state(color2block: Dictionary, color: int, air: Variant) -> Dictionary:
	return {"block": color2block.get(color, air)}


# ColorMapper.load(), Java15-23. Mutate the same map, preserve source block
# order (last duplicate wins), then force opaque-black -> exact Blocks.air.
# Java returns void; the returned envelope exposes the mutated state only.
static func source_color_mapper_load_state(color2block: Dictionary, blocks: Array, air: Variant) -> Dictionary:
	color2block.clear()
	for row in blocks:
		color2block[row["rgba"]] = row["block"]
	color2block[OPAQUE_BLACK_RGBA] = air
	return {"color2block": color2block}
