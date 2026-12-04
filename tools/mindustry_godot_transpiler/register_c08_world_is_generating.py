"""Register World.isGenerating() (N2580).

World.isGenerating() (World.java:248-250) is one
slice (batch C8-18 SLOT-C, the third slot of the
Phase-2 batch after C8-17): a pure field accessor
-- `return generating;` -- into the private boolean
field `generating` (World.java:37, `private boolean
generating, invalidMap;`). The field is passed in
as a precomputed bool input, not hard-coded, and
the GD function returns it unchanged in the
one-key envelope `{"is_generating": generating}`.

Traps, all pinned by the proof (draft C8-18 §3):
(a) the decl `isGenerating()` appears TWICE in
World.java -- the outer method at 248 (this slot)
and the inner `Context` override at 612 (`return
World.this.isGenerating();`, a delegate back to
the outer method, a different method of the inner
class `Context`, World.java:585, NOT this slot);
the proof drives the GD function of the outer
accessor directly with bool inputs, never through
any Context; (b) `generating` is lifecycle state --
set true/false in several places (World.java:209,
236, 245 via setGenerating, `this.generating =
gen;`) -- this slice ports ONLY the accessor and
does NOT model the lifecycle (no load/generate
is run); the proof pins bool inputs true/false,
not a live generation; (c) Dictionary type-strict
(Godot 4): the value must be a real bool, not
int 0/1 -- the proof pins `is bool` / `typeof ==
TYPE_BOOL` on the returned value; (d) no
null-check, no clamp -- Java returns the field
straight through, so the proof pins true -> true
and false -> false with no other behavior; (e)
no hidden state -- the pure function keeps no
state between calls, pinned by the proof calling
true, false, true in sequence and checking each
result matches its input.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. World.conv
(World.java:165-167) is a twin of
N638/N1078/N2284/N2293 and World.toTile
(World.java:174-176) is a twin of N918/N1401-N1404
-- neither is ported here. World.isInvalidMap()
(World.java:60-62) is the pair of this method
(the same field line, World.java:37) and is NOT
ported here -- it is a later slice (C8-18
BACKUP-D).

One GD function on the existing file
SourceWorldState.gd (created by N2556 for unconv;
isGenerating sits after packArray per Java order
178 < 248, the last function of the file).
One slice source: World.java (plus the field
declaration line for the generating input).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WORLD = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldIsGeneratingProof'
IS_GENERATING_OWNER = 'SourceWorldState.source_world_is_generating_state'
TESTS = ['test_c08_world_is_generating_registration', 'test_all_c08_world_is_generating_input_evidence_is_exact', 'test_world_is_generating_state', 'test_reference_graph_and_actual_c08_world_is_generating']
# The slice source the N2580 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public boolean isGenerating(){',
    '        return generating;',
    '    }',
]
JAVA_METHOD = 'World.isGenerating()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Outer vs inner Context override (World.java:248 vs 612): the decl `isGenerating()` appears twice -- the outer method at 248 (this slot, `return generating;`) and the inner `Context` override at 612 (`return World.this.isGenerating();`, a delegate back to the outer method, a different method of the inner class). Only the outer body is ported; the proof drives the GD function of the outer accessor directly with bool inputs, never through any Context.',
    'Lifecycle not modelled (World.java:209, 236, 245): `generating` is lifecycle state, set true/false in several places via setGenerating (`this.generating = gen;`); this slice ports ONLY the accessor and does NOT model the load/generate lifecycle. The proof pins bool inputs true/false, not a live generation.',
    'Bool is a real bool, not int 0/1 (World.java:249): Dictionary equality in Godot 4 is type-strict, so the GD function returns a real bool in the envelope; the proof pins `is bool` / `typeof == TYPE_BOOL` on the returned value.',
    'No null-check, no clamp (World.java:249): Java returns the field straight through with no null or bounds check, so the GD function returns the precomputed bool input unchanged; the proof pins true -> true and false -> false, and pins that repeated calls keep no hidden state.',
    'World.isGenerating() Windows Godot proof -- debt in GOAL.md section 5: the N2580 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public boolean isGenerating(){'
FIELD_LINE = '    private boolean generating, invalidMap;'
RETURN_LINE = '        return generating;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    is_generating_inputs = {
        'generating': a('bool', FIELD_LINE, 'The generating lifecycle flag (World.java:37, `private boolean generating, invalidMap;`): a precomputed bool input, not hard-coded -- the frame model of the World generating flag, returned unchanged by the accessor.'),
    }
    is_generating_outputs = {
        'is_generating': a('bool', RETURN_LINE, 'Whether the world is currently generating (World.java:249, the whole method: `return generating;`, a real bool -- not int 0/1, with no clamp and no lifecycle modelled, per the bool field-accessor precedent).'),
    }
    return is_generating_inputs, is_generating_outputs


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
    is_generating_inputs, is_generating_outputs = definitions()

    entries = [
        ('N2580', IS_GENERATING_OWNER, 'source_world_is_generating_state', WORLD, 'mindustry.core.World', JAVA_METHOD, is_generating_inputs, is_generating_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.isGenerating() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.isGenerating() state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2580'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2580', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=IS_GENERATING_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2580'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
