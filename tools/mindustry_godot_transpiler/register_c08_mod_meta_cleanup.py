"""Register Mods.ModMeta.cleanup() (N2659, bundled).

Mods.ModMeta.cleanup() (Mods.java:1455-1464) is
one of the five bundled schematics/mod methods
of N2659 (batch C8-36 SLOT-B8, Tier B,
canonical-only):
        public void cleanup(){
            if(name != null) name = Strings.stripColors(name);
            if(displayName != null) displayName = Strings.stripColors(displayName);
            if(displayName == null) displayName = name;
            if(version == null) version = "0";
            if(author != null) author = Strings.stripColors(author);
            if(description != null) description = Strings.stripColors(description);
            if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\\n", "");
            if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");
        }
on `public static class ModMeta` (Mods.java:1420).
VOID in Java -- GD returns the cleaned dict of
the 7 mutated fields. Uses Strings.stripColors
(ported N2626 as a per-home helper);
rl=1463 is the last statement line. GD home:
SourceModsState.gd (canonical-only --
mod/ has no "/type/" in java_source).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD cdbbc10e (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_mod_meta_cleanup_state` symbols and
the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Mods.ModMeta.cleanup(). The other four methods
of the bundle have their own register scripts
and merge into the SAME N2659 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModMetaCleanupProof'
OWNER = 'SourceModsState.source_mod_meta_cleanup_state'
TESTS = ['test_c08_mod_meta_cleanup_registration', 'test_all_c08_mod_meta_cleanup_input_evidence_is_exact', 'test_mod_meta_cleanup_state', 'test_reference_graph_and_actual_c08_mod_meta_cleanup']
# The slice sources the N2659 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
DECL = '        public void cleanup(){'
FORMULA = '            if(name != null) name = Strings.stripColors(name);'
EXACT_EXPRS = ['        public void cleanup(){', '            if(name != null) name = Strings.stripColors(name);', '            if(displayName != null) displayName = Strings.stripColors(displayName);', '            if(displayName == null) displayName = name;', '            if(version == null) version = "0";', '            if(author != null) author = Strings.stripColors(author);', '            if(description != null) description = Strings.stripColors(description);', '            if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\\n", "");', '            if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");', '    public static class ModMeta{']
JAVA_METHOD = 'ModMeta.cleanup()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ModMeta.cleanup() Windows Godot proof -- debt in GOAL.md section 5: the N2659 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ModMeta.cleanup() is CLEAN, verified by the main thread (2026-12-10, HEAD cdbbc10e): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_mod_meta_cleanup_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B8): The frame supplies the six nullable text fields as-is; GD strips colors with the per-home _strip_colors helper (the N2626 copy), applies the displayName fallback and the "0" version default in Java order, and returns the cleaned dict. VOID in Java -- GD returns the 7 mutated fields.',
    'Bundled-slice note: this script registers ONLY Mods.ModMeta.cleanup(). The other four schematics/mod methods of the N2659 bundle have their own register scripts and merge into the SAME N2659 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Field count (Mods.java:1455-1464): cleanup makes 8 assignment statements across 7 fields (displayName is assigned twice, in two branches); the GD dict returns exactly the 7 mutated fields -- name, displayName, version, author, description, subtitle, internalName -- not the draft "8 fields".',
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
        'name': a('Variant', FORMULA, 'The ModMeta name field (Mods.java:1456): the name String, or null -- Variant because it may be null.'),
        'display_name': a('Variant', '            if(displayName != null) displayName = Strings.stripColors(displayName);', 'The ModMeta displayName field (Mods.java:1457-1458): the display name String, or null -- Variant because it may be null.'),
        'version': a('Variant', '            if(version == null) version = "0";', 'The ModMeta version field (Mods.java:1459): the version String, or null -- Variant because it may be null.'),
        'author': a('Variant', '            if(author != null) author = Strings.stripColors(author);', 'The ModMeta author field (Mods.java:1460): the author String, or null -- Variant because it may be null.'),
        'description': a('Variant', '            if(description != null) description = Strings.stripColors(description);', 'The ModMeta description field (Mods.java:1461): the description String, or null -- Variant because it may be null.'),
        'subtitle': a('Variant', '            if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\\n", "");', 'The ModMeta subtitle field (Mods.java:1462): the subtitle String, or null -- Variant because it may be null.'),
    }
    method_outputs = {
        'name': a('Variant', FORMULA, 'The cleaned name (Mods.java:1456): color-stripped, or null when the input was null.'),
        'display_name': a('Variant', '            if(displayName == null) displayName = name;', 'The cleaned displayName (Mods.java:1457-1458): color-stripped, or the cleaned name when the input was null.'),
        'version': a('String', '            if(version == null) version = "0";', 'The cleaned version (Mods.java:1459): "0" when the input was null, else unchanged -- never null.'),
        'author': a('Variant', '            if(author != null) author = Strings.stripColors(author);', 'The cleaned author (Mods.java:1460): color-stripped, or null when the input was null.'),
        'description': a('Variant', '            if(description != null) description = Strings.stripColors(description);', 'The cleaned description (Mods.java:1461): color-stripped, or null when the input was null.'),
        'subtitle': a('Variant', '            if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\\n", "");', 'The cleaned subtitle (Mods.java:1462): color-stripped with newlines removed, or null when the input was null.'),
        'internal_name': a('Variant', '            if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");', 'The cleaned internalName (Mods.java:1463): the lowercased, space-dashed cleaned name, or null when the name was null.'),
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
        ('N2659', OWNER, 'source_mod_meta_cleanup_state', JAVA_FILE, 'mindustry.mod.Mods.ModMeta', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ModMeta.cleanup() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ModMeta.cleanup() state from Mods.java.'))
        all_names.extend(names)

    # The N2659 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2659', {})
    source_symbols.upsert_source_slice(GODOT, 'N2659', dict(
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
