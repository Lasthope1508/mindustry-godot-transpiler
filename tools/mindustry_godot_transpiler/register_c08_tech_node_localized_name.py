"""Register TechTree.TechNode.localizedName() (N2628, bundled).

TechTree.TechNode.localizedName() (core/src/mindustry/content/TechTree.java) is one of the thirteen
bundled methods of N2628 (batch C8-30, C8-28 SLOT-A10, Tier A,
draft section 4 -- the whole io/service/core singles bundle bundles
into 1 slice number: same frame style, canonical-only java_source;
N2628 ports SaveFileReader.CustomChunk.shouldWrite(); SaveFileReader.CustomChunk.writeNet(); GameService.isAchieved(String); GameService.getStat(String, int); GameService.campaign(); SStat.get(); FileTree.get(String); FileTree.resolve(String); UI.getDependencies(); UI.hasAnnouncement(); TechTree.TechNode.localizedName(); World.Context.getSector(); World.Context.isGenerating()):
            public String localizedName(){
                return Core.bundle.get("techtree." + name, name);
            }

Bundled-slice note: this script registers ONLY
the TechTree.TechNode.localizedName(). The other twelve methods have
their own register scripts and merge into the
SAME N2628 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in draft
order and any single run leaves the entry
coherent.
"""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/content/TechTree.java'
PROOF = '/root/C08TechNodeLocalizedNameProof'
OWNER = 'SourceTechTreeState.source_tech_node_localized_name_state'
TESTS = ['test_c08_tech_node_localized_name_registration', 'test_all_c08_tech_node_localized_name_input_evidence_is_exact', 'test_tech_node_localized_name_state', 'test_reference_graph_and_actual_c08_tech_node_localized_name']
# The slice sources the N2628 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/content/TechTree.java',
]
EXACT_EXPRS = [
    "        public String localizedName(){",
    "            return Core.bundle.get(\"techtree.\" + name, name);",
    "    public static class TechNode{",
]
JAVA_METHOD = 'TechTree.TechNode.localizedName()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    "TechTree.TechNode.localizedName() Windows Godot proof -- debt in GOAL.md section 5: the N2628 proof runs headless on Linux here and waits for a Windows Godot run.",
    "TechTree.TechNode.localizedName() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `TechTree.TechNode.localizedName()` is 0-hit (whitespace-normalized), the decl+return pair (`public String localizedName(){` + `return Core.bundle.get(\"techtree.\" + name, name);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_tech_node_localized_name_state` symbols before this slice. No GD function computes the TechNode localized name yet.",
    "The other twelve N2628 methods are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the TechNode localizedName accessor.",
    "Bundle lookup, precomputed: the frame carries the node name and the resolved localized string. Different from TechTree.context() (74), the static context getter ported in N2613.",
    "The bundle itself (Core.bundle) is NOT ported here and this slice holds no claim on it.",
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
    def a(typ, expr, rule, source=SOURCE, **extra):
        return backed(typ, source, expr, rule, **extra)

    inputs = {
        'name': a('String', "            return Core.bundle.get(\"techtree.\" + name, name);", "The node name (TechTree.java:164, `name`): the bundle key is \"techtree.\" + this name, precomputed -- the live TechNode is never carried into the frame."),
        'localized': a('String', "            return Core.bundle.get(\"techtree.\" + name, name);", "The resolved localized name (TechTree.java:164, `Core.bundle.get(\"techtree.\" + name, name)`): the bundle value, or the node name itself when the bundle has no entry -- precomputed."),
    }
    outputs = {
        'localized_name': a('String', "            return Core.bundle.get(\"techtree.\" + name, name);", "The localized name (TechTree.java:164): the resolved bundle value -- a real String (TYPE_STRING)."),
    }
    return inputs, outputs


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
    inputs, outputs = definitions()

    entries = [
        ('N2628', OWNER, 'source_tech_node_localized_name_state', SOURCE, 'mindustry.content.TechTree.TechNode', JAVA_METHOD, inputs, outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TechTree.TechNode.localizedName() state from TechTree.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TechTree.TechNode.localizedName() state from TechTree.java.'))
        all_names.extend(names)

    # The N2628 ledger entry is shared by the thirteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2628', {})
    source_symbols.upsert_source_slice(GODOT, 'N2628', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), SOURCE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.content.TechTree.TechNode'),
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
