"""Register TypeIO.writeClientPlans(Writes, ClientBuildPlans) (N2714, bundled).

TypeIO.writeClientPlans(Writes, ClientBuildPlans) is one of the two bundled
TypeIO write heavy methods of N2714
(batch C8-47 slice 4/5, C8-34 SLOT-C1, Tier C,
canonical-only -- TypeIO lives in io/, nothing
mirrors into the type JSONs).

FRAME APPROVAL: the TypeIO write-frame
(op-list descriptor [[kind, value], ...], kind
b/s/i/f/bool/str/bytes, draft C8-34 section 6.1) was
approved by the main thread on 2026-12-12
~03:09 +07 for slots A1/A2/B1/C1. GD returns
the ordered write ops the Java body would
perform, with Java narrowing ((byte)/(short)
casts, write.b/s/i) replicated in GD and
Point2.pack replicated from the arc formula;
there is no stream in GD. null plans write
short 0, colliding with an empty list. A null
plan, a breaking plan, or a null block throws
mid-stream, modeled as partial ops plus
throws=true. F1-ADJACENT: the config op embeds
a writeObject descriptor -- writeObject itself
is NOT ported by this slice (it belongs to the
undecided F1 byte-cursor family); the frame
supplies the precomputed config op-list for a
valid config, and an invalid config takes the
validClientPlanConfig ternary null branch,
writing the writeObject null byte 0 in GD.

NOT a twin-register: java_method
`TypeIO.writeClientPlans(Writes, ClientBuildPlans)` is 0-hit in the ledger
(whitespace-normalized, shorthand and raw-type
forms checked), the decl+body pair is 0-hit in
ledger exact_exprs, the registry has 0
`source_type_io_write_client_plans_state` symbols and the GD symbol is 0-hit
before this slice (FREE-check at HEAD c11b2498).

Bundled-slice note: this script registers ONLY
TypeIO.writeClientPlans(Writes, ClientBuildPlans). The other method
of N2714 has its own register script and
merges into the SAME N2714 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2622 precedent); the merge
is idempotent and order preserving, so the
scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOWriteClientPlansProof'
OWNER = 'SourceTypeIOState.source_type_io_write_client_plans_state'
TESTS = ['test_c08_type_io_write_client_plans_registration', 'test_all_c08_type_io_write_client_plans_input_evidence_is_exact', 'test_type_io_write_client_plans_state', 'test_reference_graph_and_actual_c08_type_io_write_client_plans']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
EXACT_EXPRS = ['    public static void writeClientPlans(Writes write, ClientBuildPlans plans){', '        if(plans == null){', '            write.s(0);', '        write.s((short)plans.size);', '        for(BuildPlan plan : plans){', '            if(plan.breaking) throw new RuntimeException("Breaking plans should not be sent.");', '            write.i(Point2.pack(plan.x, plan.y));', '            write.s(plan.block.id);', "            if(plan.block.rotate){ //no need to write rotation for blocks that don't use it", '                write.b((byte)plan.rotation);', '            writeObject(write, validClientPlanConfig(plan.config) ? plan.config : null);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.writeClientPlans(Writes, ClientBuildPlans)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.writeClientPlans(Writes, ClientBuildPlans) Windows Godot proof -- debt in GOAL.md section 5: the N2714 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.writeClientPlans(Writes, ClientBuildPlans) is CLEAN, verified at HEAD c11b2498: java_method 0-hit in the ledger (whitespace-normalized, shorthand/raw forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 `source_type_io_write_client_plans_state` symbols, GD symbol 0-hit. No twin-register needed. The class line in EXACT_EXPRS is a generic literal shared by many slices -- not a twin (the pair decides).', 'Write-frame approval (C8-34 section 6.1): main thread approved the op-list descriptor frame on 2026-12-12 ~03:09 +07 for TypeIO write slots A1/A2/B1/C1. GD returns ordered [[kind, narrowed_value], ...] ops (kind b/s/i/f/bool/str/bytes); Java narrowing replicated in GD via wrapi/float32 narrowing; no stream in GD. null plans write short 0 and return, colliding with an empty list. Each plan is a precomputed descriptor dict; a null plan throws on plan.breaking, a breaking plan throws the RuntimeException, and a null block throws on plan.block.id after the pack op -- partial ops plus throws=true. Point2.pack replicates the arc ((short)x << 16) | ((short)y & 0xFFFF) formula in GD. F1-ADJACENT: the config op embeds a writeObject descriptor; writeObject is NOT ported here (undecided F1 family) -- config_ops is precomputed for a valid config, and an invalid config writes the writeObject null byte 0 via the validClientPlanConfig ternary null branch. Rotation only when block.rotate.', 'Bundled-slice note: this script registers ONLY TypeIO.writeClientPlans(Writes, ClientBuildPlans); the other N2714 method merges into the same ledger entry via its own register script.', 'Canonical-only bundle: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2714.']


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
        'is_null': a('bool', '        if(plans == null){', 'Frame input for TypeIO.writeClientPlans(Writes, ClientBuildPlans): true models null plans'),
        'plans': a('Array', '        for(BuildPlan plan : plans){', 'Frame input for TypeIO.writeClientPlans(Writes, ClientBuildPlans): precomputed plan descriptor dicts {is_null, breaking, x, y, block_is_null, block_id, block_rotate, rotation, config_valid, config_ops}; config_ops is the precomputed writeObject op descriptor (F1-adjacent)'),
    }
    method_outputs = {
        'ops': a('Array', '        write.s((short)plans.size);', 'Result of TypeIO.writeClientPlans(Writes, ClientBuildPlans): ordered op-list descriptor [[kind, narrowed_value], ...] of the write ops Java performs.'),
        'throws': a('bool', '            if(plan.breaking) throw new RuntimeException("Breaking plans should not be sent.");', 'Result of TypeIO.writeClientPlans(Writes, ClientBuildPlans): true when Java throws mid-stream (null plan, breaking plan, or null block), with the partial ops already written.'),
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
        ('N2714', OWNER, 'source_type_io_write_client_plans_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.writeClientPlans(Writes, ClientBuildPlans) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.writeClientPlans(Writes, ClientBuildPlans) state from TypeIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2714', {})
    source_symbols.upsert_source_slice(GODOT, 'N2714', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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
