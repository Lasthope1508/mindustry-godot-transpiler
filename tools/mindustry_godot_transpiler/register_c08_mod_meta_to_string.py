"""Mods.ModMeta.toString() (N2644, bundled).

Mods.ModMeta.toString() (core/src/mindustry/mod/Mods.java) is one of the five
bundled methods of N2644 (batch C8-33,
C8-29 SLOT-B11, Tier B, the
toString x5 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2644 ports TypeIO.BuildingBox.toString(), TypeIO.UnitBox.toString(), DataPatcher.FieldData.toString(), Mods.LoadedMod.toString(), Mods.ModMeta.toString()):
        public String toString(){
            return "ModMeta{" +
            "name='" + name + '\'' +
            ", minGameVersion='" + minGameVersion + '\'' +
            ", displayName='" + displayName + '\'' +
            ", author='" + author + '\'' +
            ", description='" + description + '\'' +
            ", subtitle='" + subtitle + '\'' +
            ", version='" + version + '\'' +
            ", main='" + main + '\'' +
            ", repo='" + repo + '\'' +
            ", dependencies=" + dependencies +
            ", softDependencies=" + softDependencies +
            ", hidden=" + hidden +
            ", java=" + java +
            ", texturescale=" + texturescale +
            ", pregenerated=" + pregenerated +
            '}';

Bundled-slice note: this script registers ONLY
the Mods.ModMeta.toString(). The other four methods have
their own register scripts and merge into the
SAME N2644 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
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
PROOF = '/root/C08ModMetaToStringProof'
OWNER = 'SourceModsState.source_mod_meta_to_string_state'
TESTS = ['test_c08_mod_meta_to_string_registration', 'test_all_c08_mod_meta_to_string_input_evidence_is_exact', 'test_mod_meta_to_string_state', 'test_reference_graph_and_actual_c08_mod_meta_to_string']
# The slice sources the N2644 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
EXACT_EXPRS = ['        public String toString(){', '            return "ModMeta{" +', '    public static class ModMeta{']
JAVA_METHOD = 'Mods.ModMeta.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Mods.ModMeta.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2644 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.ModMeta.toString() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `Mods.ModMeta.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_mod_meta_to_string_state` symbols before this slice. No GD function computes this yet.', 'The other four N2644 methods (TypeIO.BuildingBox.toString(), TypeIO.UnitBox.toString(), DataPatcher.FieldData.toString(), Mods.LoadedMod.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Mods.ModMeta.toString().', 'The decl `        public String toString(){` is shared by many toString slices (decl-share only, not a twin: the ModMeta decl+return pair is 0-hit in ledger exact_exprs, precedent N2493/N2583/N2636/N2638).', 'The nine String fields are @Nullable (Mods.java:1428) and arrive as-is (Variant); Java concat prints a null String as "null" but GD str(null) is "<null>" (verified headless 2026-12-09), so each field gets an explicit null ternary in GD. dependencies/softDependencies arrive precomputed as their Java Seq toString text; texturescale arrives preformatted as Java Float.toString text (GD str(1.0) is "1" but Java prints "1.0"). Bools print "true"/"false" on both sides (the ModListing.toString N2627 precedent).']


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
        'name': a('Variant', "            \"name='\" + name + '\\'' +", 'The name field (Mods.java:1422), or null.'),
        'min_game_version': a('Variant', "            \", minGameVersion='\" + minGameVersion + '\\'' +", 'The minGameVersion field (Mods.java:1426), or null.'),
        'display_name': a('Variant', "            \", displayName='\" + displayName + '\\'' +", 'The displayName field (Mods.java:1428), or null.'),
        'author': a('Variant', "            \", author='\" + author + '\\'' +", 'The author field (Mods.java:1428), or null.'),
        'description': a('Variant', "            \", description='\" + description + '\\'' +", 'The description field (Mods.java:1428), or null.'),
        'subtitle': a('Variant', "            \", subtitle='\" + subtitle + '\\'' +", 'The subtitle field (Mods.java:1428), or null.'),
        'version': a('Variant', "            \", version='\" + version + '\\'' +", 'The version field (Mods.java:1428), or null.'),
        'main': a('Variant', "            \", main='\" + main + '\\'' +", 'The main field (Mods.java:1428), or null.'),
        'repo': a('Variant', "            \", repo='\" + repo + '\\'' +", 'The repo field (Mods.java:1428), or null.'),
        'dependencies_text': a('String', '            ", dependencies=" + dependencies +', 'The dependencies Seq precomputed as its Java toString text (Mods.java:1429).'),
        'soft_dependencies_text': a('String', '            ", softDependencies=" + softDependencies +', 'The softDependencies Seq precomputed as its Java toString text (Mods.java:1430).'),
        'hidden': a('bool', '            ", hidden=" + hidden +', 'The hidden field (Mods.java:1432).'),
        'java': a('bool', '            ", java=" + java +', 'The java field (Mods.java:1434).'),
        'texturescale_text': a('String', '            ", texturescale=" + texturescale +', 'The texturescale float preformatted as Java Float.toString text (Mods.java:1438).'),
        'pregenerated': a('bool', '            ", pregenerated=" + pregenerated +', 'The pregenerated field (Mods.java:1440).')
    }
    method_outputs = {
        'to_string': a('String', '            return "ModMeta{" +', 'The toString result (Mods.java:1473-1491).')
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
        ('N2644', OWNER, 'source_mod_meta_to_string', JAVA_FILE, 'mindustry.mod.Mods.ModMeta', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.ModMeta.toString() state from core/src/mindustry/mod/Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.ModMeta.toString() state from core/src/mindustry/mod/Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2644', {})
    source_symbols.upsert_source_slice(GODOT, 'N2644', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods.ModMeta'),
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
