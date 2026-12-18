"""CUDA capability smoke test for OpenMM (TASK-003 preflight)."""
import openmm
import openmm.unit as u

system = openmm.System()
for _ in range(2):
    system.addParticle(12.0)
nb = openmm.NonbondedForce()
system.addForce(nb)
for _ in range(2):
    nb.addParticle(0.0, 0.34, 0.8)
nb.addException(0, 1, 0.0, 0.34, 0.0)
integ = openmm.LangevinIntegrator(300 * u.kelvin, 1.0 / u.picosecond, 0.002 * u.picoseconds)
plat = openmm.Platform.getPlatformByName("CUDA")
ctx = openmm.Context(system, integ, plat, {"CudaPrecision": "mixed"})
ctx.setPositions([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
state = ctx.getState(openmm.State.Data.ThermodynamicQuantities)
print("CUDA context OK, potential energy (kJ/mol):", state.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole))
# timing: 1000 steps of a small system is trivial; also test context creation speed
print("CUDA SMOKE TEST PASSED")
