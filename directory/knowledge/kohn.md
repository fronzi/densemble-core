# Knowledge base — kohn

> Curated starting points for **kohn** (computational physics, DFT and beyond, condensed matter theory). Built and checked on 2026-11-27.
> - Every DOI below was resolved via doi.org; the reference text is the resolver's metadata.
> - Every URL was checked for an HTTP 200 response. **†** = the site exists but blocked the
>   automated check (403/503/TLS error). Open it in a browser before relying on it.
> - Books are bibliographic pointers only (copyrighted; use a library or licensed copy).
>   Their details were **not** checked automatically.
> - Use: fetch the *specific* page you need on demand (WebFetch), never whole manuals into context.
>   Always check the manual version against the code version actually installed.
> - Add new verified sources at the bottom of the relevant section, with the date
>   (see `knowledge/README.md`).


## Plane-wave / periodic DFT codes

- VASP wiki (manual): <https://vasp.at/wiki/index.php/The_VASP_Manual> — licensed code; wiki is public
- Quantum ESPRESSO documentation: <https://www.quantum-espresso.org/documentation/>
- QE pw.x input description: <https://www.quantum-espresso.org/Doc/INPUT_PW.html>
- ABINIT documentation (incl. GW/BSE, DFPT tutorials): <https://docs.abinit.org/>
- CP2K manual: <https://manual.cp2k.org/trunk/>
- SIESTA documentation: <https://docs.siesta-project.org/en/latest/>
- GPAW documentation: <https://gpaw.readthedocs.io/>
- FHI-aims: <https://fhi-aims.org/>
- CASTEP: <https://www.castep.org/>
- CRYSTAL: <https://www.crystal.unito.it/>

## Excited states and many-body methods (TDDFT, GW/BSE, DMFT, QMC)

- Octopus (real-time TDDFT): <https://octopus-code.org/documentation/> †
- Yambo (GW/BSE) wiki: <https://wiki.yambo-code.eu/wiki/index.php?title=Main_Page>
- BerkeleyGW documentation: <https://berkeleygw.org/documentation/>
- WEST (large-scale GW): <https://west-code.org/>
- exciting (all-electron, GW/BSE): <https://exciting-code.org/>
- TRIQS (DMFT toolbox): <https://triqs.github.io/triqs/latest/>
- QMCPACK: <https://qmcpack.org/>

## Lattice dynamics, electron-phonon, transport

- Phonopy: <https://phonopy.github.io/phonopy/>
- Phono3py: <https://phonopy.github.io/phono3py/>
- SSCHA (anharmonic, quantum nuclei): <https://sscha.eu/>
- EPW (electron-phonon): <https://docs.epw-code.org/>
- BoltzTraP2: <https://gitlab.com/sousaw/BoltzTraP2>
- AMSET (carrier scattering): <https://hackingmaterials.lbl.gov/amset/>

## Wannier functions, topology, bonding

- Wannier90: <https://wannier90.readthedocs.io/en/latest/>
- WannierTools: <https://www.wanniertools.org/>
- Z2Pack: <https://z2pack.greschd.ch/en/latest/>
- LOBSTER (COHP): <http://www.cohp.de/>
- Bader charge analysis: <https://theory.cm.utexas.edu/henkelman/code/bader/>

## Pre/post-processing, workflows, defects, ML potentials

- ASE: <https://ase-lib.org/>
- pymatgen: <https://pymatgen.org/>
- atomate2: <https://materialsproject.github.io/atomate2/>
- AiiDA: <https://aiida.readthedocs.io/en/latest/>
- custodian (error handling): <https://materialsproject.github.io/custodian/>
- VASPKIT: <https://vaspkit.com/>
- PyProcar: <https://pyprocar.readthedocs.io/en/latest/>
- VTST tools (NEB, dimer): <https://henkelmangroup.github.io/vtsttools/>
- doped (defect workflows): <https://doped.readthedocs.io/en/latest/>
- MACE: <https://mace-docs.readthedocs.io/en/latest/>
- NequIP/Allegro: <https://nequip.readthedocs.io/en/latest/>
- DeePMD-kit: <https://docs.deepmodeling.com/projects/deepmd/en/stable/>
- LAMMPS: <https://docs.lammps.org/>

## Pseudopotentials and databases

- SSSP (verified pseudopotential library): <https://sssp.materialscloud.org/>
- PseudoDojo: <https://www.pseudo-dojo.org/>
- Materials Project: <https://next-gen.materialsproject.org/> †
- OQMD: <https://oqmd.org/>
- AFLOW: <https://aflow.org/>
- NOMAD: <https://nomad-lab.eu/select-gui>
- Materials Cloud: <https://www.materialscloud.org/>
- C2DB (2D materials): <https://c2db.fysik.dtu.dk/>
- JARVIS: <https://jarvis.nist.gov/>
- COD (open crystal structures): <https://www.crystallography.net/cod/>
- ICSD: <https://icsd.fiz-karlsruhe.de/> — licensed

## HPC

- Slurm documentation: <https://slurm.schedmd.com/documentation.html>
- Slurm `sbatch` reference: <https://slurm.schedmd.com/sbatch.html>
- Scheduler command equivalents (PBS, Slurm and others): <https://slurm.schedmd.com/rosetta.html>
- OpenPBS (open-source PBS Pro) source and documentation links: <https://github.com/openpbs/openpbs>
- HPC Wiki — scheduling basics: <https://hpc-wiki.info/hpc/Scheduling_Basics>

## Open teaching material

- K. Burke et al., *The ABC of DFT* (free PDF from the author's group): <https://dft.uci.edu/doc/g1.pdf>

## Foundational papers (verified)

- Hohenberg et al. (1964). *Inhomogeneous Electron Gas*. Physical Review **136**, B864-B871. https://doi.org/10.1103/PhysRev.136.B864
- Kohn et al. (1965). *Self-Consistent Equations Including Exchange and Correlation Effects*. Physical Review **140**, A1133-A1138. https://doi.org/10.1103/PhysRev.140.A1133
- Runge et al. (1984). *Density-Functional Theory for Time-Dependent Systems*. Physical Review Letters **52**, 997-1000. https://doi.org/10.1103/PhysRevLett.52.997
- Perdew et al. (1996). *Generalized Gradient Approximation Made Simple*. Physical Review Letters **77**, 3865-3868. https://doi.org/10.1103/PhysRevLett.77.3865
- Heyd et al. (2003). *Hybrid functionals based on a screened Coulomb potential*. The Journal of Chemical Physics **118**, 8207-8215. https://doi.org/10.1063/1.1564060
- Sun et al. (2015). *Strongly Constrained and Appropriately Normed Semilocal Density Functional*. Physical Review Letters **115**, 036402. https://doi.org/10.1103/PhysRevLett.115.036402
- Blöchl (1994). *Projector augmented-wave method*. Physical Review B **50**, 17953-17979. https://doi.org/10.1103/PhysRevB.50.17953
- Kresse et al. (1999). *From ultrasoft pseudopotentials to the projector augmented-wave method*. Physical Review B **59**, 1758-1775. https://doi.org/10.1103/PhysRevB.59.1758
- Monkhorst et al. (1976). *Special points for Brillouin-zone integrations*. Physical Review B **13**, 5188-5192. https://doi.org/10.1103/PhysRevB.13.5188
- Grimme et al. (2010). *A consistent and accurate ab initio parametrization of density functional dispersion correction (DFT-D) for the 94 elements H-Pu*. The Journal of Chemical Physics **132**, 154104. https://doi.org/10.1063/1.3382344
- Dudarev et al. (1998). *Electron-energy-loss spectra and the structural stability of nickel oxide: An LSDA+U study*. Physical Review B **57**, 1505-1509. https://doi.org/10.1103/PhysRevB.57.1505
- Henkelman et al. (2000). *A climbing image nudged elastic band method for finding saddle points and minimum energy paths*. The Journal of Chemical Physics **113**, 9901-9904. https://doi.org/10.1063/1.1329672
- Hybertsen et al. (1986). *Electron correlation in semiconductors and insulators: Band gaps and quasiparticle energies*. Physical Review B **34**, 5390-5413. https://doi.org/10.1103/PhysRevB.34.5390
- Rohlfing et al. (2000). *Electron-hole excitations and optical spectra from first principles*. Physical Review B **62**, 4927-4944. https://doi.org/10.1103/PhysRevB.62.4927

## Reviews and method guides (verified)

- Onida et al. (2002). *Electronic excitations: density-functional versus many-body Green’s-function approaches*. Reviews of Modern Physics **74**, 601-659. https://doi.org/10.1103/RevModPhys.74.601 — TDDFT vs MBPT
- Golze et al. (2019). *The GW Compendium: A Practical Guide to Theoretical Photoemission Spectroscopy*. Frontiers in Chemistry **7**, 377. https://doi.org/10.3389/fchem.2019.00377 — practical GW, open access
- Aryasetiawan et al. (1998). *The GW method*. Reports on Progress in Physics **61**, 237-312. https://doi.org/10.1088/0034-4885/61/3/002
- Georges et al. (1996). *Dynamical mean-field theory of strongly correlated fermion systems and the limit of infinite dimensions*. Reviews of Modern Physics **68**, 13-125. https://doi.org/10.1103/RevModPhys.68.13
- Kotliar et al. (2006). *Electronic structure calculations with dynamical mean-field theory*. Reviews of Modern Physics **78**, 865-951. https://doi.org/10.1103/RevModPhys.78.865
- Baroni et al. (2001). *Phonons and related crystal properties from density-functional perturbation theory*. Reviews of Modern Physics **73**, 515-562. https://doi.org/10.1103/RevModPhys.73.515
- Giustino (2017). *Electron-phonon interactions from first principles*. Reviews of Modern Physics **89**, 015003. https://doi.org/10.1103/RevModPhys.89.015003
- Marzari et al. (2012). *Maximally localized Wannier functions: Theory and applications*. Reviews of Modern Physics **84**, 1419-1475. https://doi.org/10.1103/RevModPhys.84.1419
- Freysoldt et al. (2014). *First-principles calculations for point defects in solids*. Reviews of Modern Physics **86**, 253-305. https://doi.org/10.1103/RevModPhys.86.253
- Hasan et al. (2010). *Colloquium : Topological insulators*. Reviews of Modern Physics **82**, 3045-3067. https://doi.org/10.1103/RevModPhys.82.3045
- Lejaeghere et al. (2016). *Reproducibility in density functional theory calculations of solids*. Science **351**, aad3000. https://doi.org/10.1126/science.aad3000 — Δ-test, cross-code reproducibility
- Bosoni et al. (2023). *How to verify the precision of density-functional-theory implementations via reproducible and universal workflows*. Nature Reviews Physics **6**, 45-58. https://doi.org/10.1038/s42254-023-00655-3 — verification protocol
- Pickard et al. (2011). *Ab initio random structure searching*. Journal of Physics: Condensed Matter **23**, 053201. https://doi.org/10.1088/0953-8984/23/5/053201
- Oganov et al. (2006). *Crystal structure prediction using ab initio evolutionary techniques: Principles and applications*. The Journal of Chemical Physics **124**, 244704. https://doi.org/10.1063/1.2210932

## Reference books (not checked automatically)

- R. M. Martin, *Electronic Structure: Basic Theory and Practical Methods* (Cambridge UP).
- R. M. Martin, L. Reining, D. M. Ceperley, *Interacting Electrons: Theory and Computational Approaches* (Cambridge UP).
- F. Giustino, *Materials Modelling using Density Functional Theory* (Oxford UP).
- C. A. Ullrich, *Time-Dependent Density-Functional Theory: Concepts and Applications* (Oxford UP).
- D. Vanderbilt, *Berry Phases in Electronic Structure Theory* (Cambridge UP).
- N. W. Ashcroft, N. D. Mermin, *Solid State Physics*.

## Added by agents (verified, dated)

_(empty)_

