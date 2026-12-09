"""UI.formatAmount(long) (N2641, bundled).

UI.formatAmount(long) (core/src/mindustry/core/UI.java) is one of the four
bundled methods of N2641 (batch C8-33,
C8-29 SLOT-B8, Tier B, the
UI formats x4 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2641 ports UI.formatIcons(String), UI.formatTime(float), UI.formatAmount(long), UI.roundAmount(int)):
        public static String formatAmount(long number){
            if(number == Long.MAX_VALUE) return "∞";

Bundled-slice note: this script registers ONLY
the UI.formatAmount(long). The other three methods have
their own register scripts and merge into the
SAME N2641 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIFormatAmountProof'
OWNER = 'SourceUIState.source_ui_format_amount_state'
TESTS = ['test_c08_ui_format_amount_registration', 'test_all_c08_ui_format_amount_input_evidence_is_exact', 'test_ui_format_amount_state', 'test_reference_graph_and_actual_c08_ui_format_amount']
# The slice sources the N2641 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/UI.java',
]
EXACT_EXPRS = ['    public static String formatAmount(long number){', '        if(number == Long.MAX_VALUE) return "∞";', 'public class UI implements ApplicationListener, Loadable{']
JAVA_METHOD = 'UI.formatAmount(long)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['UI.formatAmount(long) Windows Godot proof -- debt in GOAL.md section 5: the N2641 proof runs headless on Linux here and waits for a Windows Godot run.', 'UI.formatAmount(long) is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `UI.formatAmount(long)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_ui_format_amount_state` symbols before this slice. No GD function computes this yet.', 'The other three N2641 methods (UI.formatIcons(String), UI.formatTime(float), UI.roundAmount(int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the UI.formatAmount(long).', 'Strings.fixed (arc) is precomputed per magnitude and travels as `fixed_text`; GD only assembles the branch string. The bundle suffixes billions/millions/thousands (UI.java:181-183) travel as precomputed strings.', 'GD int is 64-bit, so Long.MAX_VALUE (9223372036854775807) and Long.MIN_VALUE are exact; the MIN literal is written as -9223372036854775807 - 1 to avoid literal overflow. The 10_000 branch uses the SIGNED number / 1000 (UI.java:793), not mag -- the proof pins 15000 to "15[gray]K[]".']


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
        'number': a('int', 'formatAmount(long number)', 'The amount (UI.java:781).'),
        'fixed_text': a('String', 'Strings.fixed(mag / 1_000_000_000f, 1)', 'Precomputed Strings.fixed for the applicable magnitude (UI.java:789).'),
        'billions_text': a('String', '"[gray]" + billions + "[]"', 'Precomputed bundle string unit.billions (UI.java:181, 789).'),
        'millions_text': a('String', '"[gray]" + millions + "[]"', 'Precomputed bundle string unit.millions (UI.java:182, 791).'),
        'thousands_text': a('String', '"[gray]" + thousands + "[]"', 'Precomputed bundle string unit.thousands (UI.java:183, 793).')
    }
    method_outputs = {
        'formatted': a('String', '            return sign + Strings.fixed(mag / 1_000_000_000f, 1) + "[gray]" + billions + "[]";', 'The formatted amount (UI.java:789).')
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
        ('N2641', OWNER, 'source_ui_format_amount', JAVA_FILE, 'mindustry.core.UI', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UI.formatAmount(long) state from core/src/mindustry/core/UI.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UI.formatAmount(long) state from core/src/mindustry/core/UI.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2641', {})
    source_symbols.upsert_source_slice(GODOT, 'N2641', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.UI'),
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
