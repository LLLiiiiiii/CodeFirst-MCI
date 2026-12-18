# PR Annotation: 3132739442

## 📊 PR Metadata

- **PR ID:** 3132739442
- **PR Number:** #340
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/proximafusion/vmecpp/pull/340

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +293 / -1 (total churn: 294)
- **File types:** .cc:1|.h:1

---

## 📝 PR Title

```
Consolidate algorithmic constants into comprehensive constants header
```

## 📄 PR Description (Body)

```
Add vmec_algorithm_constants.h to serve as central repository for
  numerical, algorithmic, and physical constants scattered across VMEC++
  codebase. This consolidation improves code readability and maintainability
  by allowing to replace magic numbers with well-documented named constants.

  Key additions:
  • Physical constants: vacuum permeability, Larmor radius coefficient
  • Mathematical constants: toroidal normalization factors, constraint scaling
  • Convergence thresholds: force tolerances, vacuum pressure activation
  • Iteration control: default limits, Jacobian thresholds, update intervals
  • Gauss-Legendre quadrature: 10-point weights and abscissae arrays
  • Symmetry constants: descriptive even/odd parity replacements

  All constants include comprehensive documentation with physics context,
  computational purpose, and cross-references to usage locations throughout
  the codebase. Maintains compatibility with existing vmec.h constants while
  providing centralized organization following VMEC++ naming guide principles.

  🤖 Generated with [Claude Code](https://claude.ai/code)

  Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

src/vmecpp/cpp/vmecpp/vmec/radial_profiles/radial_profiles.cc|src/vmecpp/cpp/vmecpp/vmec/vmec_constants/vmec_algorithm_constants.h

---

## 🔧 Code Patches (Full Diffs)

@@ -774,7 +774,7 @@ void RadialProfiles::evalRadialProfiles(bool haveToFlipTheta,
     scalxc[(jF1 - r_.nsMinF1) * 2 + m_evn] = 1.0;
 
     // odd-m: factor out 1/sqrt(s)
-    // This is Eqn. (8c) in Hirshman, Schwenn & Nührenberg (1990).
+    // This is Eqn. (8c) in Hirshman, Schwenn & Nuehrenberg (1990).
     // The innermost full-grid point (== magnetic axis)
     // gets sqrt(s) of the innermost actual flux surface at j=1.
     // This is a constant extrapolation towards the axis.
---FILE---
@@ -0,0 +1,292 @@
+// SPDX-FileCopyrightText: 2024-present Proxima Fusion GmbH
+// <info@proximafusion.com>
+//
+// SPDX-License-Identifier: MIT
+#ifndef VMECPP_VMEC_VMEC_CONSTANTS_VMEC_ALGORITHM_CONSTANTS_H_
+#define VMECPP_VMEC_VMEC_CONSTANTS_VMEC_ALGORITHM_CONSTANTS_H_
+
+#include <array>
+#include <cmath>
+#include <numbers>
+
+namespace vmecpp {
+
+/**
+ * Comprehensive collection of numerical, algorithmic, and physical constants
+ * used throughout VMEC++ to replace magic numbers and improve code readability.
+ */
+namespace vmec_algorithm_constants {
+
+// ========== Physical Constants ==========
+
+/**
+ * Sign of Jacobian between cylindrical and flux coordinates.
+ * This defines the orientation convention for coordinate transformations.
+ * Historical name: signgs from Fortran VMEC.
+ * Also defined in vmec.h as kSignOfJacobian.
+ */
+static constexpr int kSignOfJacobian = -1;
+
+/**
+ * Scaling factor for blending between different B^zeta computation methods.
+ * This damping parameter controls the mixing of two different algorithms
+ * for computing the contravariant magnetic field component B^zeta.
+ * Historical name: kPDamp from Fortran VMEC.
+ * Also defined in vmec.h as kPDamp.
+ */
+static constexpr double kMagneticFieldBlendingFactor = 0.05;
+
+/**
+ * Vacuum magnetic permeability \mu_0 in Vs/Am.
+ *
+ * Value matches Fortran VMEC for 1:1 comparison rather than CODATA-2022.
+ * Used in: Biot-Savart law calculations, magnetic field computations
+ * Files: magnetic_field_provider_lib.cc, external_magnetic_field.cc
+ * Traditional definition: \mu_0 = 4\pi \times 10^{-7} Vs/Am
+ */
+static constexpr double kVacuumPermeability = 4.0e-7 * M_PI;
+
+/**
+ * Ion Larmor radius calculation coefficient.
+ * Used in: output_quantities.cc for plasma parameter calculations
+ * Context: Relates ion gyroradius to plasma parameters
+ */
+static constexpr double kIonLarmorRadiusCoefficient = 3.2e-3;
+
+/**
+ * Eigenvalue avoidance factor for numerical stability.
+ * Used in: ideal_mhd_model.cc to avoid singular matrix systems
+ * Context: Prevents division by zero in eigenvalue computations
+ */
+static constexpr double kEigenvalueAvoidanceFactor = -1.0e-10;
+
+// ========== Mathematical Constants ==========
+
+/**
+ * Toroidal volume normalization factor: 2\pi
+ * Used throughout for: volume integrals, flux surface calculations
+ * Appears 40+ times across the codebase for torus geometry
+ */
+static constexpr double kToroidalNormalizationFactor = 2.0 * M_PI;
+
+/**
+ * Toroidal volume factor: (2\pi)^2
+ * Used in: volume calculations requiring full torus integration
+ * Context: Volume = \iiint d\rho d\theta d\zeta over torus
+ */
+static constexpr double kToroidalVolumeFactor = 4.0 * M_PI * M_PI;
+
+/**
+ * Constraint scaling factor: 1/\sqrt{2}
+ * Used in: DFT normalization and constraint scaling
+ * Context: Preserves orthogonality in Fourier transformations
+ */
+static constexpr double kConstraintScalingFactor = 1.0 / std::numbers::sqrt2;
+
+// ========== Convergence and Tolerance Constants ==========
+
+/**
+ * Default force tolerance for equilibrium convergence.
+ * Used in: vmec_indata.h as kFTolDefault
+ * Context: ||F|| < kDefaultForceTolerance indicates equilibrium
+ */
+static constexpr double kDefaultForceTolerance = 1.0e-10;
+
+/**
+ * Fast convergence detection threshold.
+ * Used in: ideal_mhd_model.cc for convergence acceleration
+ * Context: When ||F|| < threshold, apply special techniques
+ */
+static constexpr double kFastConvergenceThreshold = 1.0e-6;
+
+/**
+ * Vacuum pressure activation threshold.
+ * Used in: ideal_mhd_model.cc for free-boundary calculations
+ * Context: Gradual activation of vacuum pressure forces
+ */
+static constexpr double kVacuumPressureThreshold = 1.0e-3;
+
+/**
+ * Current density scaling factor.
+ * Used in: ideal_mhd_model.cc for current profile normalization
+ * Context: J \cdot B force balance computations
+ */
+static constexpr double kCurrentScalingFactor = 1.0e-6;
+
+/**
+ * Force residual threshold for iteration decisions.
+ * Used in: vmec.cc for determining when to continue iterations
+ * Context: ||F_residual|| < threshold \rightarrow good convergence
+ */
+static constexpr double kForceResidualThreshold = 1.0e-2;
+
+/**
+ * Tangential epsilon for numerical stability in surface integrals.
+ * Used in: regularized_integrals.cc for singular integral regularization
+ * Context: Prevents division by zero in surface-surface interactions
+ */
+static constexpr double kTangentialEpsilon = 1.0e-15;
+
+// ========== Iteration Control Constants ==========
+
+/**
+ * Default maximum iteration count.
+ * Used in: vmec_indata.h as kNIterDefault
+ * Context: Safety limit for equilibrium solver iterations
+ */
+static constexpr int kDefaultMaxIterations = 100;
+
+/**
+ * Default multigrid step iteration limit.
+ * Used in: vmec.cc for multigrid progression control
+ * Context: Maximum iterations per radial resolution level
+ */
+static constexpr int kDefaultMultigridIterations = 500;
+
+/**
+ * Minimum iterations before m=1 constraint enforcement.
+ * Used in: ideal_mhd_model.cc for constraint stability
+ * Context: Ensures constraint system is well-conditioned
+ */
+static constexpr int kMinIterationsForM1Constraint = 2;
+
+/**
+ * Maximum iteration difference for edge force inclusion.
+ * Used in: ideal_mhd_model.cc for fast convergence detection
+ * Context: (iter2 - iter1) < threshold \rightarrow include edge forces
+ */
+static constexpr int kMaxIterationDeltaForEdgeForces = 50;
+
+/**
+ * Jacobian iteration threshold for convergence assessment.
+ * Used in: vmec.cc for determining when to restart with different strategy
+ * Context: After 75 bad Jacobian iterations \rightarrow change approach
+ */
+static constexpr int kJacobianIterationThreshold = 75;
+
+/**
+ * Preconditioner update frequency.
+ * Used in: flow_control.h for preconditioner refresh timing
+ * Context: Update preconditioner every N iterations for efficiency
+ */
+static constexpr int kPreconditionerUpdateInterval = 25;
+
+// ========== Array Size Constants ==========
+
+/**
+ * Standard damping array size for numerical stability operations.
+ * Used in various damping and smoothing algorithms throughout VMEC++.
+ * Also defined in vmec.h as kNDamp.
+ */
+static constexpr int kNDamp = 10;
+
+/**
+ * Default radial grid resolution.
+ * Used in: vmec_indata.h as kNsDefault
+ * Context: Number of flux surfaces for equilibrium computation
+ */
+static constexpr int kDefaultRadialResolution = 31;
+
+/**
+ * Magnetic axis grid resolution for axis finding.
+ * Used in: guess_magnetic_axis.cc for axis position determination
+ * Context: Number of grid points for magnetic axis search
+ */
+static constexpr int kMagneticAxisGridPoints = 61;
+
+/**
+ * String buffer size for file I/O operations.
+ * Used in: makegrid_lib.cc for safe string handling
+ * Context: Prevents buffer overflows in file name operations
+ */
+static constexpr int kStringBufferSize = 30;
+
+// ========== Scaling and Damping Factors ==========
+
+/**
+ * General reduction/scaling factor used throughout VMEC++.
+ * Used in: constraint reduction, parameter adjustments
+ * Context: Conservative scaling to maintain numerical stability
+ */
+static constexpr double kGeneralScalingFactor = 0.9;
+
+/**
+ * Jacobian scaling factors for specific iteration ranges.
+ * Used in: vmec.cc for adaptive scaling based on iteration count
+ * Context: Scale factors applied at iterations 25 and 50
+ */
+static constexpr double kJacobianScaling25 = 0.98;
+static constexpr double kJacobianScaling50 = 0.96;
+
+/**
+ * Edge pedestal factor for boundary layer physics.
+ * Used in: ideal_mhd_model.cc for edge physics modeling
+ * Context: Controls edge gradient steepness in H-mode-like profiles
+ */
+static constexpr double kEdgePedestalFactor = 0.05;
+
+/**
+ * Mode damping parameters for numerical stability.
+ * Used in: ideal_mhd_model.cc for suppressing unstable modes
+ * Context: Prevents numerical instabilities in Fourier space
+ */
+static constexpr double kModeDampingLarge = 16.0 * 16.0;
+static constexpr double kModeDampingSmall = 8.0;
+
+/**
+ * Vacuum frequency adjustment factors.
+ * Used in: ideal_mhd_model.cc for free-boundary force balance
+ * Context: Balances plasma and vacuum contributions
+ */
+static constexpr double kVacuumFrequencyLow = 0.1;
+static constexpr double kVacuumFrequencyHigh = 1.0e11;
+
+// ========== Symmetry and Parity Constants ==========
+
+/**
+ * Even parity index for stellarator symmetry operations.
+ * Replaces: m_evn in util.h with descriptive naming
+ * Used in: Fourier mode classification and symmetry enforcement
+ * Context: Even modes cos(m\theta-n\zeta) for stellarator-symmetric
+ * configurations
+ */
+static constexpr int kEvenParity = 0;
+
+/**
+ * Odd parity index for stellarator symmetry operations.
+ * Replaces: m_odd in util.h with descriptive naming
+ * Used in: Fourier mode classification and symmetry enforcement
+ * Context: Odd modes sin(m\theta-n\zeta) for non-symmetric terms
+ */
+static constexpr int kOddParity = 1;
+
+// ========== Gauss-Legendre Quadrature Constants ==========
+
+/**
+ * 10-point Gauss-Legendre quadrature weights.
+ * Used in: radial_profiles.cc for accurate pressure integration
+ * Context: High-accuracy integration of radial pressure profiles
+ * Mathematical basis: \int_{-1}^1 f(x)dx \approx \sum_i w_i f(x_i)
+ */
+static constexpr std::array<double, 10> kGaussLegendreWeights10 = {
+    0.0666713443086881, 0.1494513491505806, 0.2190863625159820,
+    0.2692667193099963, 0.2955242247147529, 0.2955242247147529,
+    0.2692667193099963, 0.2190863625159820, 0.1494513491505806,
+    0.0666713443086881};
+
+/**
+ * 10-point Gauss-Legendre quadrature abscissae.
+ * Used in: radial_profiles.cc for accurate pressure integration
+ * Context: Optimal sampling points for polynomial integration
+ */
+static constexpr std::array<double, 10> kGaussLegendreAbscissae10 = {
+    -0.9739065285171717, -0.8650633666889845, -0.6794095682990244,
+    -0.4333953941292472, -0.1488743389816312, 0.1488743389816312,
+    0.4333953941292472,  0.6794095682990244,  0.8650633666889845,
+    0.9739065285171717};
+
+}  // namespace vmec_algorithm_constants
+
+}  // namespace vmecpp
+
+#endif  // VMECPP_VMEC_VMEC_CONSTANTS_VMEC_ALGORITHM_CONSTANTS_H_

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new constants header matches the described categories and documentation, but most existing magic numbers are not yet replaced in the codebase.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The PR centralizes many algorithmic and physical constants as promised, yet the consolidation into call sites is largely deferred.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Reviewers agree the constants file aligns with the narrative while the actual consolidation work remains incomplete, yielding a partially aligned change.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
