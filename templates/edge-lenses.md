# Edge lenses (reusable across projects)

Lenses are NOT personas. They are behavioural or situational modifiers applied on top of a grounded, project-specific
persona, to counter the known positivity bias of simulated users. The library is generic; the personas are not.

| Lens | Applies how | Typical failures it surfaces |
|---|---|---|
| screen-reader | Acts only through the accessibility tree; no visual layout | Missing names/roles, focus order, unlabeled icons, live updates not announced |
| keyboard-only | No pointer | Focus traps, unreachable controls, invisible focus |
| low-vision-200 | Page zoomed to 200%, reflow | Truncation, overlap, horizontal scroll, tiny targets |
| time-pressured | Has 60 seconds, on the move, one hand | Too much reading, buried primary action, slow paths |
| sceptic | Distrusts the product's claims; looks for proof | Unsourced numbers, missing timestamps, vague promises |
| novice / low literacy | Plain-language bar; unfamiliar with conventions | Jargon, ambiguous labels, implicit steps |
| non-native speaker | Reads slowly, literal interpretation | Idioms, long sentences, ambiguous pronouns |
| careless input | Mis-taps, back button, double submit, leaves mid-flow | Lost state, irreversible actions without undo |
| stressed / disrupted | Something already went wrong; emotional load | Blame-y copy, missing next step, alarming tone |
