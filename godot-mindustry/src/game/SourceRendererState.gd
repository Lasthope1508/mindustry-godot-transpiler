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

# Renderer.getDisplayScale() (Renderer.java:517-518):
#    public float getDisplayScale(){
#        return camerascale;
#     }
# The raw camerascale field (the displayed scale) -- not
# targetscale; getScale() below reads the other field.
static func source_renderer_get_display_scale_state(camera_scale: float) -> Dictionary:
	return {"display_scale": camera_scale}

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
