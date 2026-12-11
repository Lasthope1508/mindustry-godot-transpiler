extends RefCounted
class_name SourceRendererState

# Renderer field reads (N2612, batch C8-27
# SLOT-A2 -- Tier A). Six pure accessors of
# Renderer.java. Renderer is a live object,
# but these six methods only read fields
# (landTime/camerascale/targetscale/
# launching) -- the frame supplies the field
# values already read, and the GD functions
# are pure. Function order follows the Java
# order (257 -> 545).

# Renderer.isCutscene() (Renderer.java:257-258):
#    public boolean isCutscene(){
#        return landTime > 0;
#     }
# A launch/land cutscene is playing exactly while
# landTime is positive; the comparison is strict, so 0.0
# is not a cutscene.
static func source_renderer_is_cutscene_state(land_time: float) -> Dictionary:
	return {"is_cutscene": land_time > 0.0}

# Renderer.landScale() (Renderer.java:261-262):
#    public float landScale(){
#        return landTime > 0 ? camerascale : 1f;
#     }
# While a cutscene plays the land scale is camerascale;
# outside one it is exactly 1f. The Java ternary becomes
# the lazy GD ternary.
static func source_renderer_land_scale_state(land_time: float, camera_scale: float) -> Dictionary:
	return {"land_scale": camera_scale if land_time > 0.0 else 1.0}

# Renderer.clampScale() (N2679,
# Renderer.java:513-515):
#     public void clampScale(){
#         targetscale = Mathf.clamp(targetscale, minScale(), maxScale());
#     }
# Frame: the targetscale field plus the N2671
# minScale/maxScale frame inputs, passed through
# to those already-ported functions, called
# directly. arc Mathf.clamp tests below-min first,
# then above-max; GD mirrors that order. Between
# landScale (261) and getDisplayScale (517) in
# Java order.
static func source_renderer_clamp_scale_state(target_scale: float, logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var min_scale: float = source_renderer_min_scale_state(logic_cutscene, min_zoom, min_zoom_in_game, scl, debug_scale).get("min_scale")
	var max_scale: float = source_renderer_max_scale_state(logic_cutscene, max_zoom, max_zoom_in_game, scl, debug_scale).get("max_scale")
	var clamped := target_scale
	if clamped < min_scale:
		clamped = min_scale
	elif clamped > max_scale:
		clamped = max_scale
	return {"target_scale": clamped}

# Renderer.getDisplayScale() (Renderer.java:517-518):
#    public float getDisplayScale(){
#        return camerascale;
#     }
# The raw camerascale field (the displayed scale) -- not
# targetscale; getScale() below reads the other field.
static func source_renderer_get_display_scale_state(camera_scale: float) -> Dictionary:
	return {"display_scale": camera_scale}

# Renderer.minScale() (N2671, Renderer.java:521-524):
#     public float minScale(){
#         if(control.input.logicCutscene) return Scl.scl(minZoom);
#         return Scl.scl(minZoomInGame);
#     }
# Frame: the logicCutscene bool, both zoom fields and the
# arc Scl factors precomputed -- Scl.scl(amount) returns
# amount * scl * debugScale (arc Scl.java:37). GD does the
# branch and the multiply itself. Between getDisplayScale
# (517) and maxScale (526) in Java order.
static func source_renderer_min_scale_state(logic_cutscene: bool, min_zoom: float, min_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var amount: float = min_zoom if logic_cutscene else min_zoom_in_game
	return {"min_scale": amount * scl * debug_scale}

# Renderer.maxScale() (N2671, Renderer.java:526-529):
#     public float maxScale(){
#         if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));
#         return Mathf.round(Scl.scl(maxZoomInGame));
#     }
# Frame as minScale above. arc Mathf.round(float) is
# round-half-up ((int)(value + BIG_ENOUGH_ROUND) -
# BIG_ENOUGH_INT, arc Mathf.java:500-502), modeled as
# floor(value + 0.5) for these positive scales and returned
# as float like Java. Between minScale (521) and getScale
# (531) in Java order.
static func source_renderer_max_scale_state(logic_cutscene: bool, max_zoom: float, max_zoom_in_game: float, scl: float, debug_scale: float) -> Dictionary:
	var amount: float = max_zoom if logic_cutscene else max_zoom_in_game
	return {"max_scale": floor(amount * scl * debug_scale + 0.5)}

# Renderer.getScale() (Renderer.java:531-532):
#    public float getScale(){
#        return targetscale;
#     }
# The targetscale field itself -- the target the camera
# scale eases toward, as written by setScale before
# clamping. No clamping is copied here.
static func source_renderer_get_scale_state(target_scale: float) -> Dictionary:
	return {"scale": target_scale}

# Renderer.isLaunching() (Renderer.java:540-541):
#    public boolean isLaunching(){
#        return launching;
#     }
# The launching flag, set by the launch sequence --
# independent of landTime (isCutscene above is the
# landTime test).
static func source_renderer_is_launching_state(launching: bool) -> Dictionary:
	return {"is_launching": launching}

# Renderer.getLandTime() (Renderer.java:544-545):
#    public float getLandTime(){
#        return landTime;
#     }
# The raw landTime field behind isCutscene() and
# landScale() above. getLandTimeIn() is a different
# method and is not ported here.
static func source_renderer_get_land_time_state(land_time: float) -> Dictionary:
	return {"land_time": land_time}
