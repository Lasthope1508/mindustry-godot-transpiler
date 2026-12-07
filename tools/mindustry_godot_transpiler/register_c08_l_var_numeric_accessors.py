"""N3017: source-backed numeric accessors on the existing LVar receiver.

FREE checks and original missing-registration/native RED are retained in the slice evidence.
Three methods share one atomic slice; individual entry scripts call this module.
"""
import argparse
import json
import re
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _l_var_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/logic/LVar.java'
SLICE_ID = 'N3017'
METHODS = {
    'numf': (6, 'float', 'float', 'C08LVarNumfProof', 'test_c08_l_var_numf',
             'return isobj ? objval != null ? 1 : 0 : invalid(numval) ? 0 : (float)numval;'),
    'numfOrNan': (8, 'float', 'float', 'C08LVarNumfOrNanProof', 'test_c08_l_var_numf_or_nan',
                  'return isobj ? objval != null ? 1 : Float.NaN : invalid(numval) ? 0 : (float)numval;'),
    'numi': (9, 'int', 'int', 'C08LVarNumiProof', 'test_c08_l_var_numi', 'return (int)num();'),
}
RULE = ('Actual N3014 constructor-backed generated LVar receiver, no new fields or defaults. '
        'numf and numfOrNan read current source fields directly, ignoring virtual num/numOrNan; '
        'object mode tests reference-nullness and ignores stale numeric state. Numeric invalid '
        'is tested on ORIGINAL binary64 via canonical base-static invalid before binary32 narrowing. '
        'Finite huge inputs may narrow to signed infinity; preserve exact binary32 rounding, '
        'subnormals and signed zero. numi evaluates virtual same-receiver num once and then '
        'applies Java double-to-int conversion (NaN0, signed32 saturation, finite truncation). '
        'All seven source fields remain unchanged except effects of a source override invoked '
        'by numi. Array arguments are binding transport, not invented source parameters.')


def records():
    assert re.fullmatch(r'N\d+', SLICE_ID) and int(SLICE_ID[1:]) >= 3000, 'Allocate after fresh FREE checks first'
    source = ROOT / 'mindustry-upstream' / JAVA
    text = source.read_text(encoding='utf8')
    parsed = parse_java_file(source, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = text
    assert _l_var_receiver_lines(parsed, parsed['types'][0])
    symbols = {}
    exact = []
    owners = []
    for name, (index, source_return, generated_return, proof, test, expression) in METHODS.items():
        declaration = 'public ' + source_return + ' ' + name + '(){'
        assert declaration in text and expression in text
        owner = 'LVar.java_method_' + name + '_' + str(index)
        key = 'source_l_var_' + name + '.generated_receiver'
        record = dict(status='source-backed', source_slice=SLICE_ID, java_source=JAVA,
                      java_method='LVar.' + name + '()', java_expr=expression,
                      godot_owner=owner, godot_symbol=key, generated_owner=owner,
                      generated_return_type=generated_return, generated_static=False,
                      source_params=[], source_method_credit=1,
                      receiver_prerequisite_slice='N3014', receiver_state_schema='source_l_var_receiver',
                      tests=[test, 'test_c08_l_var_numeric_accessors'],
                      runtime_proof='/root/' + proof, rule=RULE)
        if name == 'numi':
            record['generated_adapter_temporaries'] = {
                '_java_num_result': 'Transient single evaluation of num() operand in source return (int)num(); no new persistent receiver state.'}
        symbols[key] = record
        exact.extend([declaration, expression])
        owners.append(owner)
    ledger = dict(status='done', java_source=JAVA, java_class='mindustry.logic.LVar',
                  java_method='/'.join('LVar.' + name + '()' for name in METHODS),
                  godot_owner=owners[0], generated_owners=owners,
                  generated_fields=[], reuses_receiver_prerequisites_from='N3014',
                  source_method_credit=3, prerequisite_method_credit=0,
                  exact_exprs=exact, source_symbols=list(symbols),
                  tests=[row[4] for row in METHODS.values()] + ['test_c08_l_var_numeric_accessors'],
                  runtime_proof='; '.join('/root/' + row[3] for row in METHODS.values()),
                  rule=RULE,
                  deferred_exprs=[
                      'numfWorld awaits actual canonical World.unconv; no World/Vars formula copy or VM ownership transfer.',
                      'building/team/set/toString and LAssembler/LExecutor lifecycle remain open.',
                      'Existing N3014 fields/constructors/invalid/num retain their owners and credits; no new persistent state schema.',
                      'Top-level generated ABI metadata plus actual reflection/proofs are explicit. The declared nested-binding scanner is not claimed to validate these records.',
                      'Compiler temporary _java_num_result represents the single Java cast operand, not a Java source variable or a caller-injected parameter.',
                      'Actual matching Linux OR Windows PASS suffices; no second-platform duplicate obligation.'])
    return symbols, ledger


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true', help='Read-only semantic registration verification')
    options = parser.parse_args()
    symbols, ledger = records()
    if options.verify:
        current_symbols = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        current_ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        assert all(current_symbols.get(key) == value for key, value in symbols.items())
        assert current_ledger.get(SLICE_ID) == ledger
        print(json.dumps({'verified': SLICE_ID, 'methods': 3, 'writes': 0}))
        return
    roots = {'source_symbol_registry': 'symbols', 'source_slice_ledger': 'slices'}
    originals = {GENERATED / (name + '.json'): ((GENERATED / (name + '.json')).read_text(encoding='utf8'), root)
                 for name, root in roots.items()}
    existing = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
    assert SLICE_ID not in existing or existing[SLICE_ID] == ledger, 'Do not overwrite another allocation'
    existing_symbols = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
    assert all(key not in existing_symbols or existing_symbols[key] == value for key, value in symbols.items()), 'Do not overwrite another symbol owner'
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, SLICE_ID, ledger)
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, (original, root) in originals.items():
        preserve_json(path, original, root)
    print(json.dumps({'registered': SLICE_ID, 'methods': 3, 'new_receiver_fields': 0}))


if __name__ == '__main__':
    main()
