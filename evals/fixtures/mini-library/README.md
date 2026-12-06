# Fixture: mini-library (synthetic, not client data)

A tiny fake project used to smoke-test the plugin end to end and, later, as an eval fixture for S0–S2.
Planted traps the stages should catch:

- Two named staff members in the notes (S0 redaction).
- A duplicate survey row: L011 repeats L004 (S1).
- A contradictory respondent: L007 agrees with both q3 and its reverse q4 (S1).
- Out-of-scope wishes: SMS channel, late-fee waivers (S2 scope candidates).
- Inconsistent labels in the `device` column (S1).
