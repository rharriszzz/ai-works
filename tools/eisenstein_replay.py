"""Reproduce the reduced-import check of constantterm/gln PR 286.

Use the source at commit 5587c8e0 and a fresh directory, in an environment
with Lean 4.34.1 and the matching Mathlib available. See the December 31 note.
The input files are never changed. No downloaded build scripts are needed.
"""
from argparse import ArgumentParser
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess

TARGET = 'Examples.EisensteinCM'
ORIGINAL = 'e3581b9a084985429876fc17ddbb5fbfd634d557cfcc5bf971b259bf2d82f52d'
ADAPTED = '23cbb8ec8da35fd7c6358405597036d87e41b82987f8e9235b26d69cc18c0cbe'
COMMON = """
NumberTheory.NumberField.AdeleRing
NumberTheory.NumberField.Ideal.Basic
NumberTheory.NumberField.ClassNumber
NumberTheory.NumberField.Cyclotomic.Three
NumberTheory.NumberField.Units.DirichletTheorem
NumberTheory.NumberField.ProductFormula
NumberTheory.NumberField.CMField
NumberTheory.Height.NumberField
NumberTheory.LSeries.Dirichlet
Analysis.Fourier.FourierTransform
Analysis.Matrix.Order
MeasureTheory.Measure.Haar.Quotient
MeasureTheory.Measure.Haar.NormedSpace
Tactic
""".split()

# Additional imports required by individual files in this build.
EXTRA = {
    'ForMathlib.NumberTheory.HeckeCharacter.Defs':
        'NumberTheory.NumberField.Ideal.Asymptotics',
    'Functoriality.SmallRank.AutomorphicForms.PoincareSeries.Statement':
        'Data.Matrix.ColumnRowPartitioned LinearAlgebra.SymplecticGroup RingTheory.DedekindDomain.SInteger',
    'Functoriality.SmallRank.AutomorphicForms.CellEstimates.Defs':
        'Data.Matrix.ColumnRowPartitioned LinearAlgebra.SymplecticGroup RingTheory.DedekindDomain.SInteger',
    'Functoriality.SmallRank.AutomorphicForms.PoincareSeries.RealIwasawa':
        'Analysis.Matrix.LDL',
    'Functoriality.SmallRank.AutomorphicForms.PoincareSeries.FiniteIwasawaMinors':
        'Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.AutomorphicForms.CellEstimates.VanishingMoments':
        'Analysis.Calculus.Taylor LinearAlgebra.Lagrange',
    'Functoriality.SmallRank.Analysis.ExponentialPolynomials.Statement':
        'Analysis.Meromorphic.Order',
    'Functoriality.SmallRank.Lattices.HeckeHeights.Statement':
        'RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.Analysis.ExponentialPolynomials.MellinStrips':
        'Analysis.MellinInversion',
    'Functoriality.SmallRank.HeckeAlgebras.Congruences.Statement':
        'LinearAlgebra.Matrix.Permutation NumberTheory.Padics.Complex RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.HeckeAlgebras.Congruences.UnitriangularGenerators':
        'LinearAlgebra.Matrix.Permutation',
    'Functoriality.SmallRank.HeckeAlgebras.Congruences.CommonPrime':
        'FieldTheory.IsAlgClosed.Classification',
    'Functoriality.SmallRank.HeckeAlgebras.Congruences.DoubleCosets':
        'LinearAlgebra.Matrix.Swap GroupTheory.DoubleCoset LinearAlgebra.Matrix.Permutation',
    'Functoriality.SmallRank.HeckeAlgebras.Congruences.InducedPrime':
        'Topology.Algebra.Module.Cardinality RingTheory.Valuation.Integral NumberTheory.Padics.Complex',
    'Functoriality.SmallRank.LFunctions.DirichletSeriesPositivity.Statement':
        'RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.LFunctions.DirichletSeriesPositivity.Places':
        'NumberTheory.NumberField.DedekindZeta',
    'Functoriality.SmallRank.LFunctions.LocalFactors.Statement':
        'RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.Statements.SymplecticTransfer.Defs':
        'RepresentationTheory.Basic LinearAlgebra.PiTensorProduct.Basic',
    'Functoriality.SmallRank.AutomorphicForms.ConstantTerms.Defs':
        'RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.Statements.SymmetricPowerDeduction.LocalParameters':
        'NumberTheory.Padics.Complex',
    'Functoriality.SmallRank.Adeles.AdelicGroups.LocalField':
        'Analysis.Normed.Field.ProperSpace',
    'Functoriality.SmallRank.Adeles.AdelicGroups.MatrixGroups':
        'Topology.MetricSpace.Ultra.Pi',
    'Functoriality.SmallRank.Adeles.AdelicGroups.IwasawaDecomposition':
        'Data.Sym.Card',
    'Functoriality.SmallRank.Adeles.AdelicGroups.ProductMeasures':
        'MeasureTheory.Group.ModularCharacter',
    'Functoriality.SmallRank.AutomorphicForms.Definitions.ArchimedeanPlaces':
        'Analysis.Normed.Algebra.MatrixExponential',
    'Functoriality.SmallRank.NumberFields.CharactersWithLocalConditions.Statement':
        'FieldTheory.Relrank RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.Statements.AutomorphyLifting.GaloisModel':
        'NumberTheory.Cyclotomic.CyclotomicCharacter NumberTheory.NumberField.DirichletDensity NumberTheory.Padics.Complex',
    'Functoriality.SmallRank.NumberFields.CharactersWithLocalConditions.InertiaLifting':
        'RingTheory.RootsOfUnity.AlgebraicallyClosed RingTheory.RootsOfUnity.EnoughRootsOfUnity FieldTheory.Galois.Profinite RingTheory.Invariant.Profinite',
    'Functoriality.SmallRank.GaloisRepresentations.AutomorphyLifting.PrimeTrichotomy':
        'LinearAlgebra.Eigenspace.Triangularizable NumberTheory.Padics.Complex',
    'Functoriality.SmallRank.GaloisRepresentations.ImprimitiveImage.ArithmeticStatement':
        'NumberTheory.Padics.Complex RepresentationTheory.Basic RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.GaloisRepresentations.ImprimitiveImage.DimensionStatement':
        'RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.GaloisRepresentations.ImprimitiveImage.FrobeniusElements':
        'RingTheory.RootsOfUnity.AlgebraicallyClosed',
    'Functoriality.SmallRank.GaloisRepresentations.ImprimitiveImage.Statement':
        'RepresentationTheory.Basic RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.GaloisRepresentations.ImprimitiveImage.Arithmetic':
        'NumberTheory.Padics.RingHoms NumberTheory.Multiplicity RingTheory.MvPowerSeries.Equiv RingTheory.MvPowerSeries.NoZeroDivisors RingTheory.KrullDimension.NonZeroDivisors RingTheory.KrullDimension.Regular RingTheory.Ideal.GoingDown RingTheory.Ideal.KrullsHeightTheorem',
    'Functoriality.SmallRank.GaloisRepresentations.AutomorphyLifting.AuxiliaryPrimeChoice':
        'NumberTheory.Padics.Complex',
    'Functoriality.SmallRank.GaloisRepresentations.LiftingRings.FlagStatement':
        'RingTheory.RegularLocalRing.Defs RingTheory.KrullDimension.Regular RingTheory.MvPowerSeries.Equiv AlgebraicGeometry.Noetherian RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.GroupTheory.ResidualImage.AdjointStatement':
        'RepresentationTheory.Subrepresentation LinearAlgebra.Semisimple RepresentationTheory.Homological.GroupCohomology.LowDegree RepresentationTheory.Basic RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.GaloisRepresentations.LiftingRings.SteinbergStatement':
        'RingTheory.AdicCompletion.Algebra LinearAlgebra.Semisimple RingTheory.RegularLocalRing.Defs NumberTheory.Padics.RingHoms RingTheory.Nilpotent.Exp NumberTheory.Padics.Complex RingTheory.DedekindDomain.SInteger LinearAlgebra.SymplecticGroup Analysis.Meromorphic.Order Analysis.Normed.Unbundled.RingSeminorm',
    'Functoriality.SmallRank.Assembly.GaloisComparison.ReducedHypotheses':
        'AlgebraicGeometry.Noetherian',
    'Functoriality.SmallRank.GaloisRepresentations.WeilDeligne.Defs':
        'RingTheory.SimpleModule.Rank',
    'Functoriality.SmallRank.ClassFieldTheory.ArtinMap.Defs':
        'Topology.Algebra.Group.TopologicalAbelianization',
    'Functoriality.SmallRank.AutomorphicForms.CuspidalBasics.IdeleClassCompactness':
        'NumberTheory.NumberField.Cyclotomic.PID NumberTheory.NumberField.FiniteAdeleRing',
}


def sources(root):
    """Collect the 124 files in dependency order for this particular revision."""
    found = {}
    seen = set()

    def visit(module):
        if module in seen or not module.startswith(('ForMathlib.', 'Functoriality.', 'Examples.')):
            return
        seen.add(module)
        path = Path(module.replace('.', '/') + '.lean')
        text = (root/path).read_text(encoding='utf-8')
        for name in re.findall(r'^(?:public |meta |private )*import +([\w.]+)', text, re.M):
            visit(name)
        found[module] = (path, text)

    visit(TARGET)
    return found


def digest(modules):
    h = sha256()
    for path, text in modules.values():
        h.update(path.as_posix().encode() + b'\0' + text.encode() + b'\0')
    return h.hexdigest()


def modify(module, text):
    if module.endswith('.PoincareSeries.FiniteIwasawaMinors'):
        lines = text.splitlines(keepends=True)
        if lines[199] != '  rfl\n':
            raise ValueError('Expected the last tactic at line 200')
        del lines[199]
        text = ''.join(lines)

    def imports(names):
        return ''.join('import Mathlib.' + name + '\n' for name in names)

    if module == 'ForMathlib.NumberTheory.NumberField.Ideals':
        return text.replace('import Mathlib\n', imports(COMMON + ['RingTheory.DedekindDomain.SInteger']))
    return imports(EXTRA.get(module, '').split()) + text.replace('import Mathlib\n', imports(COMMON))


def prepare(root, dest):
    original = sources(root)
    if len(original) != 124 or digest(original) != ORIGINAL:
        raise ValueError('Source mismatch. Check the PR revision and use LF line endings.')
    adapted = {m: (path, modify(m, text)) for m, (path, text) in original.items()}
    if digest(adapted) != ADAPTED or original[TARGET] != adapted[TARGET]:
        raise ValueError('Adapted source mismatch')
    dest.mkdir(parents=True, exist_ok=False)
    for path, text in adapted.values():
        (dest/path).parent.mkdir(parents=True, exist_ok=True)
        (dest/path).write_text(text, encoding='utf-8')
    return adapted


def build(dest, modules):
    base = Path('.lake/build/lib/lean')
    env = os.environ.copy()
    env['LEAN_PATH'] = str(dest/base) + os.pathsep + env['LEAN_PATH']
    env['LEAN_NUM_THREADS'] = '1'
    for i, (module, (path, _)) in enumerate(modules.items(), 1):
        out = base/path.with_suffix('.olean')
        (dest/out).parent.mkdir(parents=True, exist_ok=True)
        flags = []
        if module == TARGET:
            flags = ['-DwarningAsError=true']
        elif module.startswith('ForMathlib.'):
            flags = ['-DautoImplicit=false', '-DmaxHeartbeats=4000000',
                     '-DsynthInstance.maxHeartbeats=400000']
        elif module.endswith('.ConstantTerms.FiniteDifferences'):
            flags = ['-DsynthInstance.maxHeartbeats=200000', '-DmaxHeartbeats=800000']
        print(i, module, flush=True)
        subprocess.run(['lean', *flags, '-o', out, path], cwd=dest, env=env, check=True)
    subprocess.run(['leanchecker', '--verbose', TARGET], cwd=dest, env=env, check=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('gln', type=Path)
    parser.add_argument('dest', type=Path)
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    modules = prepare(args.gln, args.dest)
    print(f'Checked {len(modules)} original and adapted source files.')
    if not args.prepare_only:
        build(args.dest.resolve(), modules)
