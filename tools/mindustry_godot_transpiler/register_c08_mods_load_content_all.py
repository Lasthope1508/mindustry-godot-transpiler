"""Mods.loadContent() register (N2856).

Mods.loadContent (core/src/mindustry/mod/Mods.java:883-978) is C8-41 SLOT-C4 part 2 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/class-map, precedent N2855 Mods.load): descriptor/callee-result only, no F1-F6 body, no twin-register.
Ordered mods, content folders/files and parser outcomes arrive as descriptors; class-mod, scan, ordering and parse legs are emitted as ops in Java order, not executed against live files. Stem mods_load_content_all avoids the plain loadContent symbol.

NOT a twin-register: CLEAN verified at HEAD 47c9b548: java_method prefix Mods.loadContent( 0-hit (Mod.loadContent owned by N2816 is a different class; its generic decl line is not re-claimed), distinctive body literals 0-hit in ledger exact_exprs (LoadRun.compareTo lines owned by N2671 and generic brace/else/try/catch lines are not re-claimed), registry stem and GD symbol 0-hit, N2856 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsLoadContentAllProof'
OWNER = 'SourceModsState.source_mods_load_content_all_state'
TESTS = ['test_c08_mods_load_content_all_registration', 'test_all_c08_mods_load_content_all_input_evidence_is_exact', 'test_mods_load_content_all_state', 'test_reference_graph_and_actual_c08_mods_load_content_all']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['        //load class mod content first', '        for(LoadedMod mod : orderedMods()){', "            //hidden mods can't load content", '            if(mod.main != null && !mod.meta.hidden){', '                content.setCurrentMod(mod);', '                mod.main.loadContent();', '        content.setCurrentMod(null);', '            final ContentType type;', '            final Fi file;', '            final LoadedMod mod;', '            public LoadRun(ContentType type, Fi file, LoadedMod mod){', '                this.type = type;', '                this.file = file;', '                this.mod = mod;', '            @Override', '        Seq<LoadRun> runs = new Seq<>();', '        for(LoadedMod mod : orderedMods()){', '            Seq<LoadRun> unorderedContent = new Seq<>();', '            ObjectMap<String, LoadRun> orderedContent = new ObjectMap<>();', '            String[] contentOrder = mod.meta.contentOrder;', '            ObjectSet<String> orderSet = contentOrder == null ? null : ObjectSet.with(contentOrder);', '            if(mod.root.child("content").exists()){', '                Fi contentRoot = mod.root.child("content");', '                for(ContentType type : ContentType.all){', '                    String lower = type.name().toLowerCase(Locale.ROOT);', '                    Fi folder = contentRoot.child(lower + (lower.endsWith("s") ? "" : "s"));', '                    if(folder.exists()){', '                        for(Fi file : folder.findAll(f -> f.extension().equals("json") || f.extension().equals("hjson"))){', '                            //if this is part of the ordered content, put it aside to be dealt with later', '                            if(orderSet != null && orderSet.contains(file.nameWithoutExtension())){', '                                orderedContent.put(file.nameWithoutExtension(), new LoadRun(type, file, mod));', '                                unorderedContent.add(new LoadRun(type, file, mod));', '            //ordered content will be loaded first, if it exists', '            if(contentOrder != null){', '                for(String contentName : contentOrder){', '                    LoadRun run = orderedContent.get(contentName);', '                    if(run != null){', '                        runs.add(run);', '                        Log.warn("Cannot find content defined in contentOrder: @", contentName);', '            //unordered content is sorted alphabetically per mod', '            runs.addAll(unorderedContent.sort());', '        for(LoadRun l : runs){', '            Content current = content.getLastAdded();', '                //this binds the content but does not load it entirely', '                Content loaded = parser.parse(l.mod, l.file.nameWithoutExtension(), l.file.readString("UTF-8"), l.file, l.type);', '                Log.debug("[@] Loaded \'@\'.", l.mod.meta.name, (loaded instanceof UnlockableContent u ? u.localizedName : loaded));', '                if(current != content.getLastAdded() && content.getLastAdded() != null){', '                    parser.markError(content.getLastAdded(), l.mod, l.file, e);', '                    ErrorContent error = new ErrorContent();', '                    parser.markError(error, l.mod, l.file, e);', '        //this finishes parsing content fields', '        parser.finishParsing();', '        Events.fire(new ModContentLoadEvent());']
JAVA_METHOD = 'Mods.loadContent()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.loadContent() Windows Godot proof -- debt in GOAL.md section 5: the N2856 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.loadContent is CLEAN, verified at HEAD 47c9b548: java_method prefix Mods.loadContent( 0-hit (Mod.loadContent owned by N2816 is a different class), distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2856 free. No twin-register needed; generic decl (N2816), LoadRun.compareTo lines (N2671) and generic brace/else/try/catch lines owned by other slices are not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/class-map, precedent N2855 Mods.load): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Ordered mods, content folders/files and parser outcomes are descriptors; class-mod, scan, ordering and parse legs are ops in Java order. Stem mods_load_content_all avoids the plain loadContent symbol.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2856.']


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



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'ordered_mods': a('Array', '        for(LoadedMod mod : orderedMods()){', 'orderedMods() descriptors {name, meta_name, has_main, hidden, main_throws, content_order, content_root_exists, folders}.'),
        'content_types': a('Array', '                for(ContentType type : ContentType.all){', 'ContentType.all enum names in declaration order; folder is lowercased name plus s unless it already ends with s.'),
        'initial_last_added': a('Variant', '            Content current = content.getLastAdded();', 'content.getLastAdded() identity descriptor before the parse loop, null when none.'),
    }
    method_outputs = {
        'ops': a('Array', '        //load class mod content first', 'Class-mod, scan, ordering, parse, log and event ops in Java evaluation order.'),
        'runs': a('Array', '        Seq<LoadRun> runs = new Seq<>();', 'Final LoadRun list as [mod name, type, file name], ordered content before per-mod sorted unordered.'),
        'thrown': a('Variant', '                mod.main.loadContent();', 'Uncaught main.loadContent() throw descriptor, null otherwise; aborts before setCurrentMod(null).'),
        'current_mod': a('Variant', '        content.setCurrentMod(null);', 'Current mod name after the call, null on success, the throwing mod on abort.'),
    }
    return method_inputs, method_outputs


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
        ('N2856', OWNER, 'source_mods_load_content_all_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.loadContent() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.loadContent() state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2856', {})
    source_symbols.upsert_source_slice(GODOT, 'N2856', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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
