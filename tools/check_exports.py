"""Export and independently check the three December 31 theorem sets.

Run inside the relevant Lean 4.34.1 project after compiling the modules.
Use lake env with lean4export and nanoda_bin on PATH. See the reports for pins.
Use a separate, new output directory for each run.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from subprocess import run

RANK = 'GeneralLinearForms.ClassicalForms.RankTwo.'
CHECKS = {
    'eleven': (['EarthMoon', 'audit.Plain', 'audit.Sparse', 'audit.Pentagon'],
               ['EM.chi₂_le_eleven', 'EM.earth_moon_drawing', 'EM.minor_bound',
                'plane_union_eleven', 'sparse_eleven', 'density_witness', 'EM.Pentagon.contractions']),
    'nine': (['NineColours'], ['NineColours.example_needs_nine', 'NineColours.bounds']),
    'rank': (['AutomorphicForms.GeneralLinear.EveryPlace.RankTwoLaplace'],
             [RANK+t for t in ('fixes_i_iff_similitude', 'lift_right_J', 'lift_parity',
                              'principal_iff', 'cusp_iff', 'laplacian_lift', 'lapFn_iff',
                              'selberg_of_laplace', 'odd_cusp', 'exists_non_even')])
}
AXIOMS = ['propext', 'Classical.choice', 'Quot.sound']


def check(which, folder):
    modules, targets = CHECKS[which]
    folder = folder.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    data, types, settings = (folder/name for name in ('targets.ndjson', 'types.txt', 'settings.json'))
    with data.open('wb') as output:
        run(['lean4export', *modules, '--', *targets], stdout=output, check=True)
    with data.open('rb') as output:
        print(data.stat().st_size, 'bytes, SHA-256', sha256_file(output), flush=True)
    types.touch()
    config = dict(export_file_path=str(data), permitted_axioms=AXIOMS,
                  unpermitted_axiom_hard_error=True, nat_extension=True, string_extension=True,
                  print_success_message=True, pp_output_path=str(types), pp_options={'proofs': False},
                  pp_declars=targets, num_threads=2, stack_size_bytes=67108864)
    settings.write_text(json.dumps(config, indent=2, ensure_ascii=False))
    run(['nanoda_bin', str(settings)], check=True)
    lines = types.read_text().splitlines()
    names = [s.split()[1] for s in lines if s.startswith('theorem ')]
    axioms = [s.split()[1].split('.{')[0] for s in lines if s.startswith('axiom ')]
    if sorted(names) != sorted(targets) or sorted(axioms) != sorted(AXIOMS):
        raise ValueError('inspect the printed types and axiom names')
    print(f'{len(names)} statements, {len(axioms)} axioms. See {types}.')


def sha256_file(file):
    digest = sha256()
    for block in iter(lambda: file.read(1 << 20), b''):
        digest.update(block)
    return digest.hexdigest()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('which', choices=CHECKS)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    check(args.which, args.folder)
