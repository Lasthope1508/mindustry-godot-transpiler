"""Register PlayerInfo.plainLastName() (N2626, bundled).

PlayerInfo.plainLastName() (Administration.java:640-642, inner
class PlayerInfo) is the fourth of the four bundled methods
of N2626 (batch C8-28 SLOT-B5, Tier B, plan doc section
7.3 -- the stripColors family bundles into 1 slice number:
same frame, same helper; N2626 ports Map.plainName +
Map.plainAuthor + Map.plainDescription +
PlayerInfo.plainLastName):
        public String plainLastName(){
            return Strings.stripColors(lastName);
        }
on `    public static class PlayerInfo implements Serializable{` (Administration.java:616). A pure
delegate into arc Strings.stripColors
(Strings.java:190-213 + parseColorMarkup, frame
decided in C8-25 7.1) with the lastName field
precomputed as input. One input symbol (last_name)
+ one result symbol (plain_last_name).

NOT a twin-register: the distinctive body literal
`return Strings.stripColors(lastName);` paired with
the decl `        public String plainLastName(){`
is 0-hit in ledger exact_exprs (main-thread
verified). The generic signature line is not
quoted by any other slice. One slice source for
the method itself: Administration.java.

Bundled-slice note: this script registers ONLY
the PlayerInfo.plainLastName(). The other three
methods of the N2626 bundle (Map.plainName,
Map.plainAuthor, Map.plainDescription) have their
own register scripts and merge into the SAME
N2626 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
Java order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
PLAYER_INFO_PLAIN_LAST_NAME_JAVA = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08PlayerInfoPlainLastNameProof'
PLAYER_INFO_PLAIN_LAST_NAME_OWNER = 'SourceAdministrationState.source_player_info_plain_last_name_state'
TESTS = ['test_c08_player_info_plain_last_name_registration', 'test_all_c08_player_info_plain_last_name_input_evidence_is_exact', 'test_player_info_plain_last_name_state', 'test_reference_graph_and_actual_c08_player_info_plain_last_name']
# The 1 slice source the N2626 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/net/Administration.java',
]
FORMULA = '            return Strings.stripColors(lastName);'
EXACT_EXPRS = [
    '        public String plainLastName(){',
    FORMULA,
    '    public static class PlayerInfo implements Serializable{',
]
JAVA_METHOD = 'PlayerInfo.plainLastName()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PlayerInfo.plainLastName() Windows Godot proof -- debt in GOAL.md section 5: the N2626 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PlayerInfo.plainLastName() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `PlayerInfo.plainLastName()` is 0-hit, the decl+formula pair (`        public String plainLastName(){` + `return Strings.stripColors(lastName);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_player_info_plain_last_name_state` symbols before this slice. No GD function strips color markup from a player last name yet.',
    'The other three stripColors methods of the N2626 bundle (Map.plainName, Map.plainAuthor, Map.plainDescription) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PlayerInfo plainLastName.',
    'The GD helper _strip_colors(text) implements arc Strings.stripColors verbatim (Strings.java:190-213 + parseColorMarkup 228-256, frame decided in C8-25 7.1): "#" + 1-8 hex digits + "]" stripped, "[[" escape keeps ONE "[" and re-examines the second "[" as a new tag, "[]" pop stripped, a known color name + "]" stripped only when the name is in the arc-default Colors table (Colors.java:55-103 reset(): 38 UPPER names plus the lowercase no-underscore copy of each -- Colors.get is an exact map lookup, so the match is case-sensitive). Mod-registered color names are out of frame. One copy of the helper lives in each GD home (SourceMapState.gd and SourceAdministrationState.gd), per the C8-28 SLOT-B5 draft.',
    'The frame carries the lastName field precomputed (Administration.java:618, `public String lastName = "<unknown>", lastIP = "<unknown>";`) -- the live PlayerInfo and the Administration playerInfo map are never carried into the frame. The GD function only applies _strip_colors to that precomputed last name.',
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
    def a(typ, expr, rule, source=PLAYER_INFO_PLAIN_LAST_NAME_JAVA, **extra):
        return backed(typ, source, expr, rule, **extra)

    PLAYER_INFO_PLAIN_LAST_NAME_inputs = {
        'last_name': a('String', '            return Strings.stripColors(lastName);', 'The precomputed lastName field (Administration.java:640-642, `return Strings.stripColors(lastName);`): the frame carries the resolved last-name string -- the live PlayerInfo and the Administration playerInfo map are never carried into the frame.'),
    }
    PLAYER_INFO_PLAIN_LAST_NAME_outputs = {
        'plain_last_name': a('String', '            return Strings.stripColors(lastName);', 'The stripped last name (Administration.java:640-642, `return Strings.stripColors(lastName);`): the last name with every color tag removed by arc Strings.stripColors -- plain text is unchanged.'),
    }
    return PLAYER_INFO_PLAIN_LAST_NAME_inputs, PLAYER_INFO_PLAIN_LAST_NAME_outputs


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
    PLAYER_INFO_PLAIN_LAST_NAME_inputs, PLAYER_INFO_PLAIN_LAST_NAME_outputs = definitions()

    entries = [
        ('N2626', PLAYER_INFO_PLAIN_LAST_NAME_OWNER, 'source_player_info_plain_last_name_state', PLAYER_INFO_PLAIN_LAST_NAME_JAVA, 'mindustry.net.Administration.PlayerInfo', JAVA_METHOD, PLAYER_INFO_PLAIN_LAST_NAME_inputs, PLAYER_INFO_PLAIN_LAST_NAME_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlayerInfo.plainLastName() state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlayerInfo.plainLastName() state from Administration.java.'))
        all_names.extend(names)

    # The N2626 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2626', {})
    source_symbols.upsert_source_slice(GODOT, 'N2626', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PLAYER_INFO_PLAIN_LAST_NAME_JAVA),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Administration.PlayerInfo'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), PLAYER_INFO_PLAIN_LAST_NAME_OWNER),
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
