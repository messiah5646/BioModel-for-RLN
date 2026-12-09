# Round 284: PREREG-S1R, can a short-lived plasma-cell pool reconcile LUMEN with the data?

**New value:** the first model-side response to r283's Cell-paper challenge. Before re-ranking any regimen, it checks whether shortening the plasma-cell lifespan in the reservoir type brings LUMEN's predicted plasma-cell advantage (+0.22) down to what BQ8 observed (+0.12).

- **Design:** the same 64 parameter sets. The long-lived plasma-cell lifespan is shortened by x3, x10 and x30. Response is compared under anti-CD19 vs plasma-cell targeting.
- **Rule:**
  - If x10 or less brings the gap to +0.12 or below in both damage forms, the plasma-cell regimens lose their reservoir-specific rank in BQ2.
  - If not even x30 does, the conflict is logged.
- **Declared:** BQ8's +0.12 is already-seen data, so this is a consistency check, not a test. Simulation only (Hypothetical).

**Next:** run from about 06:26 UTC.
