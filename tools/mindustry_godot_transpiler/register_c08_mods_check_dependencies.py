"""Mods.checkDependencies register (N2824, bundled).

Mods.checkDependencies(Seq<LoadedMod>, boolean) (core/src/mindustry/mod/Mods.java) is one of the four bundled methods of N2824 (batch C8-69, research C8-40 SLOT-B7, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Dialog tree and button actions are descriptors; downloadDependencies is a callee op with the addUnique list computed exactly.

NOT a twin-register: CLEAN verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.

Bundled-slice note: this script registers ONLY Mods.checkDependencies(Seq<LoadedMod>, boolean). The other three methods of N2824 have their own register scripts and merge into the SAME N2824 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsCheckDependenciesProof'
OWNER = 'SourceModsState.source_mods_check_dependencies_state'
TESTS = ['test_c08_mods_check_dependencies_registration', 'test_all_c08_mods_check_dependencies_input_evidence_is_exact', 'test_mods_check_dependencies_state', 'test_reference_graph_and_actual_c08_mods_check_dependencies']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    private void checkDependencies(Seq<LoadedMod> toCheck, boolean soft){', '        new Dialog(""){{', '            setFillParent(true);', '            cont.margin(15);', '            int span = soft ? 3 : 2;', '            cont.add("@mod.dependencies.error").colspan(span);', '            cont.image().width(300f).colspan(span).pad(2).height(4f).color(Color.scarlet);', '            cont.pane(p -> {', '                toCheck.each(mod -> {', '                    p.add(Core.bundle.get("mods.name") + " [accent]" + mod.meta.displayName).wrap().growX().left().labelAlign(Align.left);', '                    p.table(d -> {', '                        mod.missingDependencies.each(dep -> {', '                            d.add("[lightgray] > []" + dep).wrap().growX().left().labelAlign(Align.left);', '                        if(soft){', '                            mod.missingSoftDependencies.each(dep -> {', '                                d.add("[lightgray] > []" + dep + " [lightgray]" + Core.bundle.get("mod.dependencies.soft")).wrap().growX().left().labelAlign(Align.left);', '                    }).growX().padBottom(8f).padLeft(8f);', '            }).fillX().colspan(span);', '            cont.button("@cancel", Icon.cancel, this::hide).size(160, 50);', '            cont.button(soft ? "@mod.dependencies.downloadreq" : "@mod.dependencies.download", Icon.download, () -> {', '                Seq<String> toImport = new Seq<>();', '                toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', '                downloadDependencies(toImport);', '            if(soft){', '                if(Core.graphics.isPortrait()){', '                cont.button("@mod.dependencies.downloadall", Icon.download, () -> {', '                    toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', '                    toCheck.each(mod -> mod.missingSoftDependencies.each(toImport::addUnique));', '                    downloadDependencies(toImport);', '        }}.show();']
JAVA_METHOD = 'Mods.checkDependencies(Seq<LoadedMod>, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.checkDependencies(Seq<LoadedMod>, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2824 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.checkDependencies(Seq<LoadedMod>, boolean) is CLEAN, verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2824 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.checkDependencies(Seq<LoadedMod>, boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2824.', 'Dialog tree and button actions are descriptors; downloadDependencies is a callee op with the addUnique list computed exactly.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'mods': a('Array', '                toCheck.each(mod -> {', 'toCheck descriptors {display_name, missing_dependencies, missing_soft_dependencies}.'),
        'soft': a('bool', '    private void checkDependencies(Seq<LoadedMod> toCheck, boolean soft){', 'Soft flag.'),
        'portrait': a('bool', '                if(Core.graphics.isPortrait()){', 'Core.graphics.isPortrait() result.'),
        'mods_name_text': a('String', '                    p.add(Core.bundle.get("mods.name") + " [accent]" + mod.meta.displayName).wrap().growX().left().labelAlign(Align.left);', 'Core.bundle.get mods.name result.'),
        'soft_text': a('String', '                                d.add("[lightgray] > []" + dep + " [lightgray]" + Core.bundle.get("mod.dependencies.soft")).wrap().growX().left().labelAlign(Align.left);', 'Core.bundle.get mod.dependencies.soft result.')
    }
    method_outputs = {
        'ops': a('Array', '            cont.add("@mod.dependencies.error").colspan(span);', 'Dialog descriptor ops in Java order.'),
        'span': a('int', '            int span = soft ? 3 : 2;', 'soft ? 3 : 2.'),
        'download': a('Array', '                toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', 'addUnique missing dependencies in order.'),
        'download_all': a('Variant', '                    toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', 'addUnique missing then soft, null when not soft.'),
        'portrait_checked': a('bool', '                if(Core.graphics.isPortrait()){', 'isPortrait evaluated only when soft.'),
        'soft_text_evaluated': a('int', '                                d.add("[lightgray] > []" + dep + " [lightgray]" + Core.bundle.get("mod.dependencies.soft")).wrap().growX().left().labelAlign(Align.left);', 'Soft bundle text evaluations, one per soft dep.')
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
        ('N2824', OWNER, 'source_mods_check_dependencies_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.checkDependencies state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.checkDependencies state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2824', {})
    source_symbols.upsert_source_slice(GODOT, 'N2824', dict(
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
