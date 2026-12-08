"""Register LoadedMod.isOutdated() (N2615, bundled).

LoadedMod.isOutdated() (Mods.java:1338-1339) is
one of the four bundled methods of N2615 (batch
C8-27 SLOT-B1, Tier B -- the C8-26 Mods spares):
    public boolean isOutdated(){
        return getMinMajor() < (isJava() ? minJavaModGameVersion : minModGameVersion) && !meta.legacyCompatible;
    }
on `public static class LoadedMod` (Mods.java:1255),
an inner class of Mods. Frame: getMinMajor()
(meta.getMinMajor()), isJava() and the
meta.legacyCompatible field arrive precomputed;
the two thresholds are the Vars constants
minModGameVersion = 136 (Vars.java:53) and
minJavaModGameVersion = 154 (Vars.java:55),
read through the static import of
mindustry.Vars.* (Mods.java:31) and pinned as
GD consts in SourceModsState.gd.
GD home: SourceModsState.gd (NEW -- home of the
Mods family) (canonical-only -- the java_source
has no "/type/" segment, nothing mirrors into
the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 8a9a593c (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
LoadedMod.isOutdated(). The other three methods
of the bundle have their own register scripts
and merge into the SAME N2615 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
VARS_FILE = 'core/src/mindustry/Vars.java'
PROOF = '/root/C08LoadedModIsOutdatedProof'
OWNER = 'SourceModsState.source_loaded_mod_is_outdated_state'
TESTS = [
    'test_c08_loaded_mod_is_outdated_registration',
    'test_all_c08_loaded_mod_is_outdated_input_evidence_is_exact',
    'test_loaded_mod_is_outdated_state',
    'test_reference_graph_and_actual_c08_loaded_mod_is_outdated'
]
# The slice sources the N2615 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
    'core/src/mindustry/Vars.java',
]
DECL = '        public boolean isOutdated(){'
FORMULA = '            return getMinMajor() < (isJava() ? minJavaModGameVersion : minModGameVersion) && !meta.legacyCompatible;'
EXACT_EXPRS = [
    DECL,
    FORMULA,
    '        }',
    '    public static class LoadedMod implements Publishable, Disposable{',
    '    public static final int minModGameVersion = 136;',
    '    public static final int minJavaModGameVersion = 154;',
]
JAVA_METHOD = 'LoadedMod.isOutdated()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'LoadedMod.isOutdated() Windows Godot proof -- debt in GOAL.md section 5: the N2615 proof runs headless on Linux here and waits for a Windows Godot run.',
    'LoadedMod.isOutdated() is CLEAN, verified by the main thread (2026-12-08, HEAD 8a9a593c): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `        }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-B1): getMinMajor() delegates to ModMeta.getMinMajor() and isJava() reads meta fields -- both belong to the C8-26 A10 spare pool (unnumbered) and are NOT ported here; the frame supplies the min major int, the isJava bool and the meta.legacyCompatible field already read. The GD function performs only the threshold comparison and the legacyCompatible veto.',
    'The thresholds are the Vars constants minModGameVersion = 136 (Vars.java:53) and minJavaModGameVersion = 154 (Vars.java:55), read in Mods.java through the static import of mindustry.Vars.* (Mods.java:31). They are pinned as the GD consts MIN_MOD_GAME_VERSION / MIN_JAVA_MOD_GAME_VERSION in SourceModsState.gd and the proof checks the const values directly.',
    'Bundled-slice note: this script registers ONLY LoadedMod.isOutdated(). The other three methods of the N2615 bundle have their own register scripts and merge into the SAME N2615 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.'
]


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
        'min_major': a('int', FORMULA, 'The getMinMajor() result the frame computed (Mods.java:1339): the major component of meta.minGameVersion, via ModMeta.getMinMajor().'),
        'is_java': a('bool', FORMULA, 'The isJava() result the frame computed (Mods.java:1339): whether the mod is a Java mod, selecting the higher 154 threshold.'),
        'legacy_compatible': a('bool', FORMULA, 'The meta.legacyCompatible field the frame read (Mods.java:1339): a legacy-compatible mod is never outdated.'),
    }
    method_outputs = {
        'is_outdated': a('bool', FORMULA, 'Whether the mod is outdated (Mods.java:1338-1339) -- a real bool (TYPE_BOOL).'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2615', OWNER, 'source_loaded_mod_is_outdated_state', JAVA_FILE, 'mindustry.mod.Mods.LoadedMod', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LoadedMod.isOutdated() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LoadedMod.isOutdated() state from Mods.java.'))
        all_names.extend(names)

    # The N2615 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2615', {})
    source_symbols.upsert_source_slice(GODOT, 'N2615', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods.LoadedMod'),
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
