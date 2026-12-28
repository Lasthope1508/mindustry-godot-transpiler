"""UI.loadSync() register (N2943, C8-56 SLOT-C1, canonical-only). Descriptor font/scene/cursor frame (main-thread confirmed precedent): font markup flags, texture ownership, integer positions, the fresh scene and its processor registration, the margins callee, the texture/icon/style/content-icon loads, dialog show/hide actions, tooltip settings, the settings error handler, the click sound and the four cursors are descriptor ops in exact Java order. Outline markup runs before default markup and the ownership drop; every loaded font switches to integer positions; the scene is assigned before it is added as processor and before updateMargins (the real N2913 callee) runs, so a margins throw keeps the scene assigned and registered with partial margins. Loads run Tex, Icon, Styles, Tex styles, content icons, a throw stopping the later loads. The dialog show action is alpha 0 then fadeIn 0.1, the hide action fadeOut 0.1. Tooltips animations go false, the text provider builds a black8 margin-4 tooltip, and on mobile offsetY grows by Scl.scl(60) accumulating on a repeat run. The settings error handler lambda logs then posts the parked error-message callee as a descriptor op only, its body not ported here; the click lambda plays the ui button sound. Cursors drill, unload, target, repair are created in order, each asking Fonts.cursorScale() again, which returns the constant 1. Registered lambdas can still fire after a later stage throws; unregistered ones never fire. The function sits between load_colors (98) and get_dependencies (152) by Java order. FREE-check at HEAD 1a17a743: java_method exact, prefix and bare 0-hit (other loadSync owners distinguished), twenty-three characteristic body literals 0-hit in exact_exprs and claimed here, the declaration literal owned by N2774, the updateMargins call literal owned by N2941, the mobile guard owned by N2912 and the Log.err line generic-owned, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2943 free in ledger/GOAL/registry/git log, ledger 2406 / registry 25581 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UILoadSyncProof'
OWNER = 'SourceUIState.source_ui_load_sync_state'
PREFIX = 'source_ui_load_sync_state'
TESTS = ['test_c08_ui_load_sync_registration', 'test_all_c08_ui_load_sync_input_evidence_is_exact', 'test_ui_load_sync_state', 'test_reference_graph_and_actual_c08_ui_load_sync']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['        Fonts.outline.getData().markupEnabled = true;', '        Fonts.def.getData().markupEnabled = true;', '        Fonts.def.setOwnsTexture(false);', '        Core.assets.getAll(Font.class, new Seq<>()).each(font -> font.setUseIntegerPositions(true));', '        Core.scene = new Scene();', '        Core.input.addProcessor(Core.scene);', '        Tex.load();', '        Icon.load();', '        Styles.load();', '        Tex.loadStyles();', '        Fonts.loadContentIcons();', '        Dialog.setShowAction(() -> sequence(alpha(0f), fadeIn(0.1f)));', '        Dialog.setHideAction(() -> sequence(fadeOut(0.1f)));', '        Tooltips.getInstance().animations = false;', '        Tooltips.getInstance().textProvider = text -> new Tooltip(t -> t.background(Styles.black8).margin(4f).add(text));', '            Tooltips.getInstance().offsetY += Scl.scl(60f);', '        Core.settings.setErrorHandler(e -> {', '            Core.app.post(() -> showErrorMessage("Failed to access local storage.\\nSettings will not be saved."));', '        ClickListener.clicked = () -> Sounds.uiButton.play();', '        drillCursor = Core.graphics.newCursor("drill", Fonts.cursorScale());', '        unloadCursor = Core.graphics.newCursor("unload", Fonts.cursorScale());', '        targetCursor = Core.graphics.newCursor("target", Fonts.cursorScale());', '        repairCursor = Core.graphics.newCursor("repair", Fonts.cursorScale());']
JAVA_METHOD = 'UI.loadSync()'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.loadSync() Windows Godot proof -- debt in GOAL.md section 5: the N2943 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor font/scene/cursor frame (main-thread confirmed precedent): font flags, scene creation and processor registration, the margins callee result, the five loads, dialog actions, tooltip settings, error-handler and click lambdas and the four cursors are descriptor ops. This slice claims the twenty-three characteristic body literals; the declaration literal is owned by N2774, the updateMargins call literal by N2941, the mobile guard by N2912 and the Log.err line by generic earlier owners, all deferred without re-claim. The settings error handler posts the parked error-message callee as a descriptor op only; its body is not ported in this slice. The function sits between load_colors (98) and get_dependencies (152) by Java order.', 'Arc and Java callee facts pinned: Scl.scl(amount) is amount times the cached scale times debugScale in float32, so the mobile offset adds 60 times the scale factor and accumulates on a repeat run. Fonts.cursorScale() returns the constant 1, asked again for each of the four cursors. Tooltips defaults are animations true in the field comment but the pinned arc field initializes false, offsetY 19; loadSync assigns animations false and replaces the text provider with a black8 margin-4 tooltip. Settings.setErrorHandler only stores the handler. Dialog show and hide action providers are stored statics, invoked per dialog later.', 'FREE-check at HEAD 1a17a743: java_method exact, prefix and bare 0-hit, twenty-three characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2774, N2941, N2912 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2943 free in ledger/GOAL/registry/git log, ledger 2406 / registry 25581 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void loadSync(){'
    outline = '        Fonts.outline.getData().markupEnabled = true;'
    def_markup = '        Fonts.def.getData().markupEnabled = true;'
    def_owns = '        Fonts.def.setOwnsTexture(false);'
    get_all = '        Core.assets.getAll(Font.class, new Seq<>()).each(font -> font.setUseIntegerPositions(true));'
    scene = '        Core.scene = new Scene();'
    processor = '        Core.input.addProcessor(Core.scene);'
    margins_call = '        updateMargins();'
    tex = '        Tex.load();'
    icon = '        Icon.load();'
    styles = '        Styles.load();'
    tex_styles = '        Tex.loadStyles();'
    content_icons = '        Fonts.loadContentIcons();'
    show_action = '        Dialog.setShowAction(() -> sequence(alpha(0f), fadeIn(0.1f)));'
    hide_action = '        Dialog.setHideAction(() -> sequence(fadeOut(0.1f)));'
    animations = '        Tooltips.getInstance().animations = false;'
    provider = '        Tooltips.getInstance().textProvider = text -> new Tooltip(t -> t.background(Styles.black8).margin(4f).add(text));'
    mobile_guard = '        if(mobile){'
    offset = '            Tooltips.getInstance().offsetY += Scl.scl(60f);'
    handler = '        Core.settings.setErrorHandler(e -> {'
    post = '            Core.app.post(() -> showErrorMessage("Failed to access local storage.\nSettings will not be saved."));'
    clicked = '        ClickListener.clicked = () -> Sounds.uiButton.play();'
    drill = '        drillCursor = Core.graphics.newCursor("drill", Fonts.cursorScale());'
    unload = '        unloadCursor = Core.graphics.newCursor("unload", Fonts.cursorScale());'
    target = '        targetCursor = Core.graphics.newCursor("target", Fonts.cursorScale());'
    repair = '        repairCursor = Core.graphics.newCursor("repair", Fonts.cursorScale());'
    method_inputs = {
        'mobile': a('bool', mobile_guard, 'The mobile flag; only mobile grows the tooltip offset.'),
        'font_count': a('int', get_all, 'How many loaded fonts getAll returns for integer positions.'),
        'outline_throws': a('bool', outline, 'Whether the outline markup assignment throws first.'),
        'def_throws': a('bool', def_markup, 'Whether the default markup assignment throws after outline.'),
        'get_all_fonts_throws': a('bool', get_all, 'Whether getAll throws before any font is switched.'),
        'add_processor_throws': a('bool', processor, 'Whether addProcessor throws after the scene is assigned.'),
        'insets': a('Variant', margins_call, 'Safe insets handed to the margins callee, or null.'),
        'insets_throws': a('bool', margins_call, 'Whether reading safe insets throws in the callee.'),
        'edge_padding': a('int', margins_call, 'The uiEdgePadding setting handed to the callee.'),
        'scl_factor': a('float', offset, 'The Scl scale factor for padding and the mobile offset.'),
        'settings_throws': a('bool', margins_call, 'Whether the padding setting read throws in the callee.'),
        'graphics_width': a('int', margins_call, 'Graphics width handed to the margins callee.'),
        'graphics_height': a('int', margins_call, 'Graphics height handed to the margins callee.'),
        'margins': a('Dictionary', margins_call, 'Scene margins before the callee overwrites them.'),
        'load_throws_stage': a('Variant', tex, 'Which of the five loads throws, or null for none.'),
        'tooltips_throws': a('bool', animations, 'Whether the tooltip animations assignment throws.'),
        'initial_offset_y': a('float', offset, 'Tooltip offsetY before the mobile addition.'),
        'cursor_throws_at': a('Variant', drill, 'Which cursor creation throws, or null for none.'),
        'invoke_text_provider': a('bool', provider, 'Whether the registered text provider fires afterwards.'),
        'tooltip_text': a('Variant', provider, 'Text handed to the provider when it fires.'),
        'invoke_error_handler': a('bool', handler, 'Whether the registered error handler fires afterwards.'),
        'invoke_clicked': a('bool', clicked, 'Whether the registered click lambda fires afterwards.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops from font markup through cursors and lambda events.'),
        'mobile': a('bool', mobile_guard, 'The mobile flag as given.'),
        'outline_markup_enabled': a('bool', outline, 'True once outline markup is set.'),
        'def_markup_enabled': a('bool', def_markup, 'True once default markup is set.'),
        'def_owns_texture': a('Variant', def_owns, 'False once ownership drops, else null.'),
        'fonts_integer_positions': a('int', get_all, 'Fonts switched to integer positions.'),
        'scene_assigned': a('bool', scene, 'True once the fresh scene is assigned.'),
        'processor_added': a('bool', processor, 'True once the scene is added as processor.'),
        'update_margins_called': a('bool', margins_call, 'True once the margins callee is entered.'),
        'margins': a('Dictionary', margins_call, 'Margins after the callee, partial on its throw.'),
        'custom_padding': a('Variant', margins_call, 'Callee custom padding, or null before it computes.'),
        'portrait': a('Variant', margins_call, 'Callee portrait flag, or null before it computes.'),
        'loads_completed': a('Array', tex, 'Loads that completed, in Java order.'),
        'show_action': a('Variant', show_action, 'Dialog show action descriptor, or null before registration.'),
        'hide_action': a('Variant', hide_action, 'Dialog hide action descriptor, or null before registration.'),
        'tooltips_animations': a('Variant', animations, 'False once assigned, else null.'),
        'text_provider_registered': a('bool', provider, 'True once the text provider is replaced.'),
        'offset_y': a('float', offset, 'Tooltip offsetY after the mobile addition.'),
        'error_handler_registered': a('bool', handler, 'True once the settings error handler is stored.'),
        'clicked_registered': a('bool', clicked, 'True once the click lambda is stored.'),
        'cursors': a('Dictionary', drill, 'Created cursors by name with their scale.'),
        'thrown_error': a('Variant', decl, 'callee_throw or the callee error kind, else null.'),
        'thrown_stage': a('Variant', decl, 'Stage that threw, else null.'),
        'callee_thrown_stage': a('Variant', margins_call, 'Margins callee stage when it threw, else null.'),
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
        ('N2943', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2943', {})
    source_symbols.upsert_source_slice(GODOT, 'N2943', dict(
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
