"""Register Mods.getIncompatibility(Seq) (N2659, bundled).

Mods.getIncompatibility(Seq) (Mods.java:1007-1016) is
one of the five bundled schematics/mod methods
of N2659 (batch C8-36 SLOT-B8, Tier B,
canonical-only):
    public Seq<String> getIncompatibility(Seq<String> out){
        Seq<String> mods = getModStrings();
        Seq<String> result = mods.copy();
        for(String mod : mods){
            if(out.remove(mod)){
                result.remove(mod);
            }
        }
        return result;
    }
on `public class Mods implements Loadable{`
(Mods.java:33). Pure Seq set-difference on
precomputed mod strings; mutates its out arg
-- frame takes a copy. GD home:
SourceModsState.gd (canonical-only --
mod/ has no "/type/" in java_source).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD cdbbc10e (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_mods_get_incompatibility_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Mods.getIncompatibility(Seq). The other four
methods of the bundle have their own register
scripts and merge into the SAME N2659 ledger
entry (combined java_method / godot_owner /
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
PROOF = '/root/C08ModsGetIncompatibilityProof'
OWNER = 'SourceModsState.source_mods_get_incompatibility_state'
TESTS = ['test_c08_mods_get_incompatibility_registration', 'test_all_c08_mods_get_incompatibility_input_evidence_is_exact', 'test_mods_get_incompatibility_state', 'test_reference_graph_and_actual_c08_mods_get_incompatibility']
# The slice sources the N2659 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
DECL = '    public Seq<String> getIncompatibility(Seq<String> out){'
FORMULA = '        Seq<String> mods = getModStrings();'
EXACT_EXPRS = ['    public Seq<String> getIncompatibility(Seq<String> out){', '        Seq<String> mods = getModStrings();', '        Seq<String> result = mods.copy();', '        for(String mod : mods){', '            if(out.remove(mod)){', '                result.remove(mod);', '            }', '        }', '        return result;', 'public class Mods implements Loadable{']
JAVA_METHOD = 'Mods.getIncompatibility(Seq)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Mods.getIncompatibility(Seq) Windows Godot proof -- debt in GOAL.md section 5: the N2659 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Mods.getIncompatibility(Seq) is CLEAN, verified by the main thread (2026-12-10, HEAD cdbbc10e): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_mods_get_incompatibility_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B8): The frame supplies getModStrings() precomputed as `mods` and a copy of the caller out Seq; GD copies both, removes each mod found in out from the result (first occurrence), and returns the remainder.',
    'Bundled-slice note: this script registers ONLY Mods.getIncompatibility(Seq). The other four schematics/mod methods of the N2659 bundle have their own register scripts and merge into the SAME N2659 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Out mutation (Mods.java:1007-1016, javadoc "The inputted array is changed"): Java mutates the caller out Seq by removing each shared mod; the GD frame takes a copy, so the mutation is NOT visible to the caller -- the proof pins that the passed-in Array is unchanged after the call.',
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
        'mods': a('Array', FORMULA, 'The getModStrings() result (Mods.java:1008-1010): the "name:version" strings of the enabled, non-hidden mods, in order.'),
        'out': a('Array', DECL, 'The caller out Seq (Mods.java:1007): a copy of the mods the other side has -- Java mutates it, so the frame hands a copy.'),
    }
    method_outputs = {
        'incompatible': a('Array', '        return result;', 'The missing mods (Mods.java:1015): the getModStrings() entries not present in out, in original order.')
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
        ('N2659', OWNER, 'source_mods_get_incompatibility_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.getIncompatibility(Seq) state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.getIncompatibility(Seq) state from Mods.java.'))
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
