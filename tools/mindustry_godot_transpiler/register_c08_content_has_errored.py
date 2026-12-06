"""Register Content.hasErrored() (N2598, bundled).

Content.hasErrored() (Content.java:54-56) is the
first of the three bundled methods of N2598 (batch
C8-24 SLOT-C, the Content minfo trio): a pure
field-presence read, `return minfo.error != null;`
-- the frame passes only the precomputed bool
presence of minfo.error, never a live
ModContentInfo object. minfo is a field of Content
(Content.java:16, `public ModContentInfo minfo =
new ModContentInfo();`); ModContentInfo is the
nested static class at Content.java:78-89, whose
`error` field (Content.java:83, `public @Nullable
String error;`, null when no error occurred) is the
input evidence. The GD function is the identity on
that bool, returned in the one-key envelope
{"has_errored": ...} as a real TYPE_BOOL.

The slice is CLEAN -- no twin-register: the
signature `Content.hasErrored()` is 0-hit in the
ledger, the body line `return minfo.error !=
null;` is 0-hit in every slice's exact_exprs, the
registry key `content_has_errored` is 0-hit, the
GD symbol is 0-hit, and no slice's deferred_exprs
reserves this method. The closing `    }` in
EXACT_EXPRS is a generic literal shared by many
slices (precedent: N2548/N2549/N2550/N2551/
N2558/N2559/N2562/N2563 all carry it) -- not a
twin. Content.java lives under ctype/, NOT type/
-- the merged contract goes into the canonical
source_api_contracts.json ONLY, never into
source_modules/type_api_contracts.json or
type_slices.json (the mirror-iff-"/type/" rule).

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_planet_get_content_type_state (N2582, the
last getContentType override) and before
source_content_is_vanilla_state (N2598 C2) by
Java order in Content.java (29 < 54 < 59 < 64).
The other two N2598 methods (isVanilla,
isModded) have their own register scripts and
merge into the SAME N2598 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT = 'core/src/mindustry/ctype/Content.java'
PROOF = '/root/C08ContentHasErroredProof'
HAS_ERRORED_OWNER = 'SourceContentRegistryRuntimeState.source_content_has_errored_state'
TESTS = ['test_c08_content_has_errored_registration', 'test_all_c08_content_has_errored_input_evidence_is_exact', 'test_content_has_errored_state', 'test_reference_graph_and_actual_c08_content_has_errored']
# The slice source the N2598 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/Content.java',
]
EXACT_EXPRS = [
    '    public boolean hasErrored(){',
    '        return minfo.error != null;',
    '    }',
]
JAVA_METHOD = 'Content.hasErrored()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure field-presence read (Content.java:55): `return minfo.error != null;` -- NO logic is copied beyond the null check. The frame passes only the precomputed bool presence of minfo.error; the GD function is the identity on it.',
    'minfo is a field of Content (Content.java:16, `public ModContentInfo minfo = new ModContentInfo();`), NOT a parameter -- no ModContentInfo object is ever passed to the GD function. ModContentInfo is the nested static class at Content.java:78-89.',
    'The error field (Content.java:83, `public @Nullable String error;`) is null when no error occurred during mod loading and non-null otherwise -- the proof pins both values as real TYPE_BOOL results (the N2583 lesson: bool != int is a script error in GDScript 4.6, so proofs compare bools with typeof, never `!=`).',
    'Content.hasErrored() Windows Godot proof -- debt in GOAL.md section 5: the N2598 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Content.toString() (Content.java:73-75, `return getContentType().name() + "#" + id;`) is a DIFFERENT method with a different return -- NOT ported here (spare C8-24 section 7 F6).',
]

RETURN_LINE = '        return minfo.error != null;'
ERROR_FIELD = '        public @Nullable String error;'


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
    def a(typ, expr, rule, source=CONTENT, **extra):
        return backed(typ, source, expr, rule, **extra)

    has_errored_inputs = {
        'error_present': a('bool', ERROR_FIELD, 'Whether a load error occurred (Content.java:83, `public @Nullable String error;`, null when no error occurred during mod loading): the precomputed bool presence of minfo.error -- the frame model of the nullable field, since Java allows a null error; the GD function returns it unchanged.'),
    }
    has_errored_outputs = {
        'has_errored': a('bool', RETURN_LINE, 'Whether an error occurred during mod loading (Content.java:54-56, `return minfo.error != null;`): the error_present input itself -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return has_errored_inputs, has_errored_outputs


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
    has_errored_inputs, has_errored_outputs = definitions()

    entries = [
        ('N2598', HAS_ERRORED_OWNER, 'source_content_has_errored_state', CONTENT, 'mindustry.ctype.Content', JAVA_METHOD, has_errored_inputs, has_errored_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Content.hasErrored() state from Content.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Content.hasErrored() state from Content.java.'))
        all_names.extend(names)

    # The N2598 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2598', {})
    source_symbols.upsert_source_slice(GODOT, 'N2598', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), CONTENT),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.Content'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), HAS_ERRORED_OWNER),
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
