"""Renderer.init() register (N2945, C8-56 SLOT-C3, canonical-only). Descriptor atlas/event-listener frame (main-thread confirmed precedent): planet renderer construction, the bloom setting read with its true default, conditional bloom setup, environment renderer init, sixteen bubble and twelve splash atlas finds, fluid frame loading, the client load listener, the clouds asset loaded callback and the world load listener are descriptor ops in exact Java order. Planets constructs first and overwrites the old token; an absent bloom setting resolves true, a stored false skips setup keeping the old bloom. Atlas finds run bubbles then splashes, a missing region taking the error region when defined and throwing the arc message otherwise with earlier slots kept and later slots untouched; a present null region throws even with an error region. Listeners accumulate across runs, and the clouds loaded callback assigns only after the asset load returns a fresh descriptor. A throw at construction, settings, setup, env init, atlas find, fluid load, listener registration or asset load keeps earlier ops and stops later stages. Lambdas registered this run can still fire after a later throw: the client lambda reloads fluid frames, the clouds lambda sets repeat wrap then linear filter, and the world lambda disposes and nulls a present background buffer or no-ops on null; unregistered lambdas never fire. The function sits between addCustomBackground (95) and loadFluidFrames (131) by Java order. FREE-check at HEAD c2f3584d: java_method exact, prefix and bare 0-hit, sixteen characteristic body literals 0-hit in exact_exprs and claimed here, the override literal owned by N2723, the declaration literal owned by N2688, N2739, N2800 and N2816 (the draft named N1156, which does not hold this literal), the indented fluid reload owned by N2765, and generic closing lines owned earlier, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2945 free in ledger/GOAL/registry/git log, ledger 2408 / registry 25655 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererInitProof'
OWNER = 'SourceRendererState.source_renderer_init_state'
PREFIX = 'source_renderer_init_state'
TESTS = ['test_c08_renderer_init_registration', 'test_all_c08_renderer_init_input_evidence_is_exact', 'test_renderer_init_state', 'test_reference_graph_and_actual_c08_renderer_init']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['        planets = new PlanetRenderer();', '        if(settings.getBool("bloom", true)){', '            setupBloom();', '        EnvRenderers.init();', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', '        for(int i = 0; i < splashes.length; i++) splashes[i] = atlas.find("splash-" + i);', '        loadFluidFrames();', '        Events.on(ClientLoadEvent.class, e -> {', '        assets.load("sprites/clouds.png", Texture.class).loaded = t -> {', '            t.setWrap(TextureWrap.repeat);', '            t.setFilter(TextureFilter.linear);', '        Events.on(WorldLoadEvent.class, e -> {', '            //reset background buffer on every world load, so it can be re-cached first render', '            if(backgroundBuffer != null){', '                backgroundBuffer.dispose();', '                backgroundBuffer = null;']
JAVA_METHOD = 'Renderer.init()'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.init() Windows Godot proof -- debt in GOAL.md section 5: the N2945 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor atlas/event-listener frame (main-thread confirmed precedent): construction, settings, bloom setup, env init, atlas finds, fluid loading, listener registration and the clouds callback are descriptor ops; invoke_events fires only lambdas registered this run. This slice claims the sixteen characteristic body literals; the override literal is owned by N2723, the declaration literal by N2688, N2739, N2800 and N2816, the indented fluid reload by N2765, and generic closing lines by earlier owners, all deferred without re-claim. The draft named N1156 as declaration owner; that slice does not hold this literal, recorded as a draft deviation. The function sits between addCustomBackground (95) and loadFluidFrames (131) by Java order.', 'Arc and Java callee facts pinned: Settings.getBool(name, def) casts get(name, def), so an absent bloom setting resolves the true default. TextureAtlas.find(name) returns regionmap.get(name, error) and throws IllegalArgumentException with the region name when that is null and the name is not error, so a missing region takes the error region and a present null still throws. Events.on appends the listener to the per-type Seq, accumulating across runs. AssetManager.load creates a fresh AssetDescriptor per call and loaded defaults to a no-op consumer, so the assignment replaces only that descriptor callback. TextureWrap.repeat and TextureFilter.linear are the enum values the clouds lambda sets, wrap before filter.', 'FREE-check at HEAD c2f3584d: java_method exact, prefix and bare 0-hit, sixteen characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2723, N2688, N2739, N2800, N2816, N2765 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2945 free in ledger/GOAL/registry/git log, ledger 2408 / registry 25655 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'prior_planets': a('Variant', '        planets = new PlanetRenderer();', 'Planet renderer token before construction overwrites it.'),
        'new_planets': a('Variant', '        planets = new PlanetRenderer();', 'Fresh planet renderer token assigned on success.'),
        'planets_throws': a('bool', '        planets = new PlanetRenderer();', 'Whether planet renderer construction throws.'),
        'bloom_setting': a('Variant', '        if(settings.getBool("bloom", true)){', 'Stored bloom setting, or null when absent so the true default applies.'),
        'settings_throws': a('bool', '        if(settings.getBool("bloom", true)){', 'Whether reading the bloom setting throws.'),
        'prior_bloom': a('Variant', '            setupBloom();', 'Bloom token before setup.'),
        'bloom_after_setup': a('Variant', '            setupBloom();', 'Bloom token after successful setup.'),
        'bloom_after_setup_throw': a('Variant', '            setupBloom();', 'Bloom token left when setup propagates a throw.'),
        'setup_bloom_throws': a('bool', '            setupBloom();', 'Whether setupBloom propagates a throw.'),
        'env_renderers_throws': a('bool', '        EnvRenderers.init();', 'Whether environment renderer init throws.'),
        'atlas_regions': a('Dictionary', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', 'Atlas regions by name for bubble and splash finds.'),
        'error_region': a('Variant', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', 'Atlas error region token, or null when undefined.'),
        'prior_bubbles': a('Array', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', 'Bubble slots before the find loop.'),
        'prior_splashes': a('Array', '        for(int i = 0; i < splashes.length; i++) splashes[i] = atlas.find("splash-" + i);', 'Splash slots before the find loop.'),
        'prior_fluid_frames': a('Variant', '        loadFluidFrames();', 'Fluid frames token before loading.'),
        'fluid_frames_after_load': a('Variant', '        loadFluidFrames();', 'Fluid frames token after successful loading.'),
        'fluid_frames_after_load_throw': a('Variant', '        loadFluidFrames();', 'Partial fluid frames token left on a load throw.'),
        'load_fluid_frames_throws': a('bool', '        loadFluidFrames();', 'Whether loading fluid frames throws.'),
        'prior_client_listeners': a('int', '        Events.on(ClientLoadEvent.class, e -> {', 'Client load listeners already registered.'),
        'client_listener_throws': a('bool', '        Events.on(ClientLoadEvent.class, e -> {', 'Whether registering the client listener throws.'),
        'assets_load_throws': a('bool', '        assets.load("sprites/clouds.png", Texture.class).loaded = t -> {', 'Whether loading the clouds asset throws.'),
        'prior_world_listeners': a('int', '        Events.on(WorldLoadEvent.class, e -> {', 'World load listeners already registered.'),
        'world_listener_throws': a('bool', '        Events.on(WorldLoadEvent.class, e -> {', 'Whether registering the world listener throws.'),
        'invoke_events': a('bool', '        Events.on(ClientLoadEvent.class, e -> {', 'Whether lambdas registered this run fire afterwards.'),
        'fluid_frames_after_reload': a('Variant', '            loadFluidFrames();', 'Fluid frames token after the client lambda reloads.'),
        'reload_fluid_frames_throws': a('bool', '            loadFluidFrames();', 'Whether the client lambda reload throws.'),
        'texture_wrap_throws': a('bool', '            t.setWrap(TextureWrap.repeat);', 'Whether setting repeat wrap throws.'),
        'texture_filter_throws': a('bool', '            t.setFilter(TextureFilter.linear);', 'Whether setting linear filter throws.'),
        'background_buffer': a('Variant', '            if(backgroundBuffer != null){', 'Background buffer token for the world lambda.'),
        'background_dispose_throws': a('bool', '                backgroundBuffer.dispose();', 'Whether disposing the background buffer throws.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void init(){', 'Ordered descriptor ops from construction through lambda events.'),
        'planets': a('Variant', '        planets = new PlanetRenderer();', 'Planet renderer token after init.'),
        'bloom_setting_resolved': a('Variant', '        if(settings.getBool("bloom", true)){', 'Resolved bloom setting with the true default, or null before the read.'),
        'bloom': a('Variant', '            setupBloom();', 'Bloom token after init.'),
        'env_renderers_initialized': a('bool', '        EnvRenderers.init();', 'True once environment renderers initialized.'),
        'bubbles': a('Array', '        for(int i = 0; i < bubbles.length; i++) bubbles[i] = atlas.find("bubble-" + i);', 'Bubble region slots after the find loop.'),
        'splashes': a('Array', '        for(int i = 0; i < splashes.length; i++) splashes[i] = atlas.find("splash-" + i);', 'Splash region slots after the find loop.'),
        'fluid_frames': a('Variant', '        loadFluidFrames();', 'Fluid frames token after init and any client lambda.'),
        'client_load_listeners': a('int', '        Events.on(ClientLoadEvent.class, e -> {', 'Client load listener count after registration.'),
        'clouds_loaded_assigned': a('bool', '        assets.load("sprites/clouds.png", Texture.class).loaded = t -> {', 'True once the clouds loaded callback is assigned.'),
        'world_load_listeners': a('int', '        Events.on(WorldLoadEvent.class, e -> {', 'World load listener count after registration.'),
        'background_buffer': a('Variant', '                backgroundBuffer = null;', 'Background buffer token after any world lambda.'),
        'client_lambda_result': a('Variant', '        Events.on(ClientLoadEvent.class, e -> {', 'Client lambda outcome when fired, else null.'),
        'clouds_lambda_result': a('Variant', '            t.setWrap(TextureWrap.repeat);', 'Clouds lambda outcome when fired, else null.'),
        'world_lambda_result': a('Variant', '            if(backgroundBuffer != null){', 'World lambda outcome when fired, else null.'),
        'thrown_error': a('Variant', '    public void init(){', 'callee_throw or the arc atlas message, else null.'),
        'thrown_stage': a('Variant', '    public void init(){', 'Stage that threw, else null.'),
    }
    return method_inputs, method_outputs



def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def verify():
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()
    entries = [
        ('N2945', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2945', {})
    source_symbols.upsert_source_slice(GODOT, 'N2945', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
