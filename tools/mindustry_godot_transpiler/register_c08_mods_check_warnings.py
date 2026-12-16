"""Mods.checkWarnings register (N2824, bundled).

Mods.checkWarnings() (core/src/mindustry/mod/Mods.java) is one of the four bundled methods of N2824 (batch C8-69, research C8-40 SLOT-B7, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Dialog tree is a descriptor op list; the details button lambda dialog is recorded as a button descriptor, not shown. ui.loadfrag.hide() line is exact_expr evidence of N2764 and is not re-claimed.

NOT a twin-register: CLEAN verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.

Bundled-slice note: this script registers ONLY Mods.checkWarnings(). The other three methods of N2824 have their own register scripts and merge into the SAME N2824 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsCheckWarningsProof'
OWNER = 'SourceModsState.source_mods_check_warnings_state'
TESTS = ['test_c08_mods_check_warnings_registration', 'test_all_c08_mods_check_warnings_input_evidence_is_exact', 'test_mods_check_warnings_state', 'test_reference_graph_and_actual_c08_mods_check_warnings']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    private void checkWarnings(){', '        if(scripts != null && scripts.hasErrored()){', '           ui.showErrorMessage("@mod.scripts.disable");', '        if(mods.contains(LoadedMod::hasContentErrors)){', '            new Dialog(""){{', '                setFillParent(true);', '                cont.margin(15);', '                cont.add("@error.title");', '                cont.image().width(300f).pad(2).colspan(2).height(4f).color(Color.scarlet);', '                cont.add("@mod.errors").wrap().growX().center().labelAlign(Align.center);', '                cont.pane(p -> {', '                    mods.each(m -> m.enabled() && m.hasContentErrors(), m -> {', '                        p.add(m.name).color(Pal.accent).left();', '                        p.image().fillX().pad(4).color(Pal.accent);', '                        p.table(d -> {', '                            d.left().marginLeft(15f);', '                            for(Content c : m.erroredContent){', '                                d.add(c.minfo.sourceFile.nameWithoutExtension()).left().padRight(10);', '                                d.button("@details", Icon.downOpen, Styles.cleart, () -> {', '                                        cont.pane(e -> e.add(c.minfo.error).wrap().grow().labelAlign(Align.center, Align.left)).grow();', '                                        cont.button("@ok", Icon.left, this::hide).size(240f, 60f);', '                                }).size(190f, 50f).left().marginLeft(6);', '                        }).left();', '                cont.button("@ok", this::hide).size(300, 50);', '            }}.show();', '        Seq<LoadedMod> toCheck = mods.select(mod -> mod.shouldBeEnabled() && mod.hasUnmetDependencies());', '        if(!toCheck.isEmpty()){', '            checkDependencies(toCheck, false);']
JAVA_METHOD = 'Mods.checkWarnings()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.checkWarnings() Windows Godot proof -- debt in GOAL.md section 5: the N2824 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.checkWarnings() is CLEAN, verified at HEAD 4d3493e4: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2824 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/atlas/dialog, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2824 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Mods.checkWarnings().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2824.', 'Dialog tree is a descriptor op list; the details button lambda dialog is recorded as a button descriptor, not shown. ui.loadfrag.hide() line is exact_expr evidence of N2764 and is not re-claimed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'scripts_present': a('bool', '        if(scripts != null && scripts.hasErrored()){', 'scripts != null.'),
        'scripts_errored': a('bool', '        if(scripts != null && scripts.hasErrored()){', 'scripts.hasErrored() result.'),
        'mods': a('Array', '        if(mods.contains(LoadedMod::hasContentErrors)){', 'Mod descriptors {name, enabled, has_content_errors, errored_content, should_be_enabled, has_unmet_dependencies}.')
    }
    method_outputs = {
        'ops': a('Array', '           ui.showErrorMessage("@mod.scripts.disable");', 'Dialog descriptor ops in Java order.'),
        'to_check': a('Array', '        Seq<LoadedMod> toCheck = mods.select(mod -> mod.shouldBeEnabled() && mod.hasUnmetDependencies());', 'shouldBeEnabled && hasUnmetDependencies mod names.'),
        'scripts_errored_checked': a('bool', '        if(scripts != null && scripts.hasErrored()){', 'hasErrored evaluated only when scripts present.'),
        'error_dialog_shown': a('bool', '            }}.show();', 'Errored-content dialog shown.')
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
        ('N2824', OWNER, 'source_mods_check_warnings_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.checkWarnings state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.checkWarnings state from Mods.java.'))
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
