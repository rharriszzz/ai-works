"""Export and independently check selected theorem sets in the digest.

Run inside the relevant project after compiling the modules. Use lake env with
nanoda_bin and the matching Lean exporter on PATH. See the reports for pins.
Use a separate, new output directory for each run.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from subprocess import run

RANK = 'GeneralLinearForms.ClassicalForms.RankTwo.'
CHECKS = {
    'ramsey': (['Local59Short'], ['Schur.upperOfTenLocal', 'Schur.schurOfTenLocal']),
    'burnett': (['Burnett.Check1', 'Burnett.Check2', 'Burnett.Check3'],
                ['check_'+t for t in ('ineq1', 'ineq2', 'algebra', 'calib_minkowski',
                                      'calib_negativePressure', 'calib_energyViolation',
                                      'curvature', 'target_S3', 'target_S1xS2')]),
    'skills': (['VC.Final'],
               ['VC.'+t for t in ('main', 'correct', 'uncalled', 'silence', 'no_call',
                                  'later_installations', 'removal_any', 'install_step',
                                  'removal_last', 'removal_last_fixed', 'silence_public')]),
    'daley': (['MG1ConvVar'],
              ['Daley.MG1.'+t for t in ('stat_mean', 'daley_mg1', 'variance_of_exponential',
                                        'daley_mg1_iff', 'variance_expMeasure')]),
    'gyro': (['Challenge'],
             ['Challenge.finite_singular_settings', 'Challenge.angles_constant', 'Challenge.kurokawa',
              'Gyro.hasDerivAt_momentum', 'Gyro.parallel_axes_infinite', 'Gyro.pyramid_independent']),
    'eisenstein': (['Examples.EisensteinCM'],
                   ['EisensteinCM.'+t for t in ('ideal_ideles', 'cast_unitary', 'cast_values',
                                                'split_cubes', 'cast_local', 'cast_polynomials',
                                                'inert_local', 'cast_factors')]),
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
    exporter = 'leanexport' if which in ('burnett', 'skills', 'ramsey') else 'lean4export'
    folder = folder.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    data, types, settings = (folder/name for name in ('targets.ndjson', 'types.txt', 'settings.json'))
    with data.open('wb') as output:
        run([exporter, *modules, '--', *targets], stdout=output, check=True)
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
    names = [s.split()[1].split('.{')[0] for s in lines if s.startswith('theorem ')]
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
