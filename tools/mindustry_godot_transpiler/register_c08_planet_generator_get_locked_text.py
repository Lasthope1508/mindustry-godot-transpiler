"""Register PlanetGenerator.getLockedText(Sector, StringBuilder) (N2657, bundled).

PlanetGenerator.getLockedText(Sector, StringBuilder)
(PlanetGenerator.java:46-47) is one of the six
bundled planet/sector compute methods of N2657
(batch C8-36 SLOT-B6, Tier B, MIRROR):
    public void getLockedText(Sector hovered, StringBuilder out){
        out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));
    }
on `public abstract class PlanetGenerator extends
BasicGenerator implements HexMesher`
(PlanetGenerator.java:22). VOID in Java -- GD
returns the built string. Frame: the lock icon
(Iconc.lock) and the bundle "locked" string
precomputed; GD only concatenates "[gray]" +
icon + " " + text. rl=47 is the last statement
line (no return). GD home:
SourcePlanetGeneratorState.gd (mirror -- the
joined N2657 java_source contains "/type/",
so the merged N2657 contract mirrors into
the type JSONs keyed by the "; "-joined
godot_owner of ALL six methods, the N2656
Map.compareTo precedent: a maps/ method
joins the bundle-level mirror).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 86aa152d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_planet_generator_get_locked_text_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
PlanetGenerator.getLockedText(Sector,
StringBuilder). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2657 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
PROOF = '/root/C08PlanetGeneratorGetLockedTextProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_get_locked_text_state'
TESTS = ['test_c08_planet_generator_get_locked_text_registration', 'test_all_c08_planet_generator_get_locked_text_input_evidence_is_exact', 'test_planet_generator_get_locked_text_state', 'test_reference_graph_and_actual_c08_planet_generator_get_locked_text']
# The slice sources the N2657 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/PlanetGenerator.java',
]
DECL = '    public void getLockedText(Sector hovered, StringBuilder out){'
FORMULA = '        out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));'
EXACT_EXPRS = ['    public void getLockedText(Sector hovered, StringBuilder out){', '        out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));', 'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{']
JAVA_METHOD = 'PlanetGenerator.getLockedText(Sector, StringBuilder)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PlanetGenerator.getLockedText(Sector, StringBuilder) Windows Godot proof -- debt in GOAL.md section 5: the N2657 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PlanetGenerator.getLockedText(Sector, StringBuilder) is CLEAN, verified by the main thread (2026-12-10, HEAD 86aa152d): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_planet_generator_get_locked_text_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B6): The frame supplies the lock icon (Iconc.lock) precomputed as `lock_icon` and the bundle "locked" string precomputed as `locked_text`; GD only concatenates "[gray]" + icon + " " + text. VOID in Java -- GD returns the built string; rl=47 is the last statement line (no return).',
    'Bundled-slice note: this script registers ONLY PlanetGenerator.getLockedText(Sector, StringBuilder). The other five planet/sector compute methods of the N2657 bundle have their own register scripts and merge into the SAME N2657 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Mirror scope: the joined N2657 java_source contains "/type/", so the merged N2657 contract mirrors into the type JSONs keyed by the "; "-joined godot_owner of ALL six methods -- this maps/generators/ method joins the bundle-level mirror, the N2656 Map.compareTo precedent.',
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
        'lock_icon': a('String', FORMULA, 'The precomputed lock icon (PlanetGenerator.java:47): Iconc.lock as a string.'),
        'locked_text': a('String', FORMULA, 'The precomputed bundle string (PlanetGenerator.java:47): Core.bundle.get("locked").'),
    }
    method_outputs = {
        'locked_text': a('String', FORMULA, 'The locked text (PlanetGenerator.java:47): "[gray]" + lock icon + " " + the bundle "locked" string.')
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
        ('N2657', OWNER, 'source_planet_generator_get_locked_text_state', JAVA_FILE, 'mindustry.maps.generators.PlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getLockedText(Sector, StringBuilder) state from PlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.getLockedText(Sector, StringBuilder) state from PlanetGenerator.java.'))
        all_names.extend(names)

    # The N2657 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2657', {})
    source_symbols.upsert_source_slice(GODOT, 'N2657', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.PlanetGenerator'),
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
