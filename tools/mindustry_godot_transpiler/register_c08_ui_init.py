"""UI.init() register (N2944, C8-56 SLOT-C2, canonical-only). Construction-descriptor frame (main-thread confirmed precedent): the three bundle unit strings, the two groups, eight fragments, picker, twenty-seven dialogs and the follow-up menu map replacement are construction descriptor ops in exact Java order, then the scene root read, group configuration, scene adds and fragment builds. Bundle billions, millions, thousands resolve before any construction, a missing key keeping the arc question-mark form. Menu and hud groups construct before the fragments; hints constructs between hud and chat but is never built in this method. The picker and dialogs run effects through campaignRules in Java order, and the fresh IntMap overwrites the old follow-up menus, discarding their ids. Only after all thirty-nine constructions is the scene root read, so a missing scene throws with everything constructed and the map already replaced. Both groups set fill-parent true, children-only touch and a visibility lambda, menu on isMenu and hud on isGame; the scene adds menu before hud. Builds run hud, menu, chat, minimap, list, console into the hud group, then loading and a fresh fade-in fragment into the root. A throw at bundle, construction, group config, scene add or build keeps the earlier ops and stops the later ones; registered visibility lambdas can still fire after a later throw, unregistered ones never fire. The function sits between update (157) and updateMargins (250) by Java order. FREE-check at HEAD 186fb029: java_method exact, prefix and bare 0-hit, fifty-nine characteristic body literals 0-hit in exact_exprs and claimed here, the override literal owned by N2723, the declaration literal owned by N2688, N2739, N2800 and N2816 (the draft named N1156, which does not hold this literal), and the closing brace generic-owned, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2944 free in ledger/GOAL/registry/git log, ledger 2407 / registry 25627 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIInitProof'
OWNER = 'SourceUIState.source_ui_init_state'
PREFIX = 'source_ui_init_state'
TESTS = ['test_c08_ui_init_registration', 'test_all_c08_ui_init_input_evidence_is_exact', 'test_ui_init_state', 'test_reference_graph_and_actual_c08_ui_init']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['        billions = Core.bundle.get("unit.billions");', '        millions = Core.bundle.get("unit.millions");', '        thousands = Core.bundle.get("unit.thousands");', '        menuGroup = new WidgetGroup();', '        hudGroup = new WidgetGroup();', '        menufrag = new MenuFragment();', '        hudfrag = new HudFragment();', '        hints = new HintsFragment();', '        chatfrag = new ChatFragment();', '        minimapfrag = new MinimapFragment();', '        listfrag = new PlayerListFragment();', '        loadfrag = new LoadingFragment();', '        consolefrag = new ConsoleFragment();', '        picker = new ColorPicker();', '        effects = new EffectsDialog();', '        editor = new MapEditorDialog();', '        controls = new KeybindDialog();', '        restart = new GameOverDialog();', '        join = new JoinDialog();', '        discord = new DiscordDialog();', '        load = new LoadDialog();', '        custom = new CustomGameDialog();', '        language = new LanguageDialog();', '        database = new DatabaseDialog();', '        settings = new SettingsMenuDialog();', '        host = new HostDialog();', '        paused = new PausedDialog();', '        about = new AboutDialog();', '        bans = new BansDialog();', '        admins = new AdminsDialog();', '        traces = new TraceDialog();', '        maps = new EditorMapsDialog();', '        content = new ContentInfoDialog();', '        planet = new PlanetDialog();', '        research = new ResearchDialog();', '        mods = new ModsDialog();', '        schematics = new SchematicsDialog();', '        logic = new LogicDialog();', '        fullText = new FullTextDialog();', '        campaignComplete = new CampaignCompleteDialog();', '        campaignRules = new CampaignRulesDialog();', '        followUpMenus = new IntMap<>();', '        Group group = Core.scene.root;', '        menuGroup.setFillParent(true);', '        menuGroup.touchable = Touchable.childrenOnly;', '        menuGroup.visible(() -> state.isMenu());', '        hudGroup.setFillParent(true);', '        hudGroup.touchable = Touchable.childrenOnly;', '        hudGroup.visible(() -> state.isGame());', '        Core.scene.add(menuGroup);', '        Core.scene.add(hudGroup);', '        hudfrag.build(hudGroup);', '        menufrag.build(menuGroup);', '        chatfrag.build(hudGroup);', '        minimapfrag.build(hudGroup);', '        listfrag.build(hudGroup);', '        consolefrag.build(hudGroup);', '        loadfrag.build(group);', '        new FadeInFragment().build(group);']
JAVA_METHOD = 'UI.init()'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.init() Windows Godot proof -- debt in GOAL.md section 5: the N2944 proof runs headless on Linux here and waits for a Windows Godot run.', 'Construction-descriptor frame (main-thread confirmed precedent): bundle strings, groups, fragments, picker, dialogs, the follow-up map replacement, scene root, group configuration, scene adds and fragment builds are descriptor ops. This slice claims the fifty-nine characteristic body literals; the override literal is owned by N2723, the declaration literal by N2688, N2739, N2800 and N2816, and the closing brace by generic earlier owners, all deferred without re-claim. The draft named N1156 as declaration owner; that slice does not hold this literal, recorded as a draft deviation. Hints constructs but is not built in this method. The function sits between update (157) and updateMargins (250) by Java order.', 'Arc and Java callee facts pinned: I18NBundle.get returns the key surrounded by question marks when the key cannot be found. Element.visible(Boolp) only stores the visibility predicate; touchable is a plain field and childrenOnly is the third Touchable enum value. Scene.root is a final Group created in the Scene constructor and Scene.add delegates to root.addChild, so a null scene throws at the root read after all construction. The fresh IntMap assignment discards every prior follow-up menu entry.', 'FREE-check at HEAD 186fb029: java_method exact, prefix and bare 0-hit, fifty-nine characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2723, N2688, N2739, N2800, N2816 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2944 free in ledger/GOAL/registry/git log, ledger 2407 / registry 25627 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'bundle_values': a('Dictionary', '        billions = Core.bundle.get("unit.billions");', 'Bundle strings by key; a missing key keeps the question-mark form.'),
        'bundle_throws_at': a('Variant', '        billions = Core.bundle.get("unit.billions");', 'Which bundle key get throws, or null for none.'),
        'construction_throws_at': a('Variant', '        menuGroup = new WidgetGroup();', 'Which construction throws, or null for none.'),
        'prior_follow_up_menu_ids': a('Array', '        followUpMenus = new IntMap<>();', 'Follow-up menu ids in the map before replacement.'),
        'scene_present': a('bool', '        Group group = Core.scene.root;', 'Whether the scene exists when its root is read.'),
        'group_config_throws_at': a('Variant', '        menuGroup.setFillParent(true);', 'Which group config step throws, or null for none.'),
        'scene_add_throws_at': a('Variant', '        Core.scene.add(menuGroup);', 'Which scene add throws, or null for none.'),
        'build_throws_at': a('Variant', '        hudfrag.build(hudGroup);', 'Which fragment build throws, or null for none.'),
        'invoke_visible': a('bool', '        menuGroup.visible(() -> state.isMenu());', 'Whether the registered visibility lambdas fire afterwards.'),
        'is_menu': a('bool', '        menuGroup.visible(() -> state.isMenu());', 'State isMenu value for the menu visibility lambda.'),
        'is_game': a('bool', '        hudGroup.visible(() -> state.isGame());', 'State isGame value for the hud visibility lambda.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void init(){', 'Ordered descriptor ops from bundle gets through builds and lambda events.'),
        'billions': a('Variant', '        billions = Core.bundle.get("unit.billions");', 'Resolved billions string, or null before assignment.'),
        'millions': a('Variant', '        millions = Core.bundle.get("unit.millions");', 'Resolved millions string, or null before assignment.'),
        'thousands': a('Variant', '        thousands = Core.bundle.get("unit.thousands");', 'Resolved thousands string, or null before assignment.'),
        'constructed': a('Array', '        menuGroup = new WidgetGroup();', 'Constructed field names in Java order.'),
        'follow_up_menus_overwritten': a('bool', '        followUpMenus = new IntMap<>();', 'True once the fresh IntMap replaces the old map.'),
        'follow_up_menu_ids': a('Array', '        followUpMenus = new IntMap<>();', 'Menu ids after replacement; prior ids kept on an earlier throw.'),
        'scene_root_read': a('bool', '        Group group = Core.scene.root;', 'True once the scene root read is reached.'),
        'menu_group': a('Dictionary', '        menuGroup.setFillParent(true);', 'Menu group fill-parent, touchable and visibility lambda.'),
        'hud_group': a('Dictionary', '        hudGroup.setFillParent(true);', 'Hud group fill-parent, touchable and visibility lambda.'),
        'scene_added': a('Array', '        Core.scene.add(menuGroup);', 'Groups added to the scene, menu before hud.'),
        'builds': a('Array', '        hudfrag.build(hudGroup);', 'Completed fragment builds with their target group.'),
        'hints_built': a('bool', '        hints = new HintsFragment();', 'Always false: hints constructs but never builds here.'),
        'menu_visible': a('Variant', '        menuGroup.visible(() -> state.isMenu());', 'Menu lambda result when fired, else null.'),
        'hud_visible': a('Variant', '        hudGroup.visible(() -> state.isGame());', 'Hud lambda result when fired, else null.'),
        'thrown_error': a('Variant', '    public void init(){', 'callee_throw or NullPointerException, else null.'),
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
        ('N2944', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2944', {})
    source_symbols.upsert_source_slice(GODOT, 'N2944', dict(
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
