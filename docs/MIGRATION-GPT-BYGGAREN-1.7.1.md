# Migrering till GPT Byggaren v1.7.1

Datum: 2026-12-28. Källcommit: `9ab1a41d4efefe11ffbfa731095e79b00fda3002` (main).
Projektstatusens tidigare version 0.7.0-dev var inkonsistent med senaste GitHub-release v1.1.2. Ny kandidat: 1.2.0.

## Sex migrationssteg

1. Inventering: samtliga 65 källfiler hämtade med verifierade Git blob-hashar.
2. Projektmodell: säkra kopieringsmigreringen kördes. Initialt stopp på äldre literal-mönster och artefakttyper; motsvarande aktuella kanoniska mål normaliserades, varefter originalfunktionen upgrade_runtime_targets lade till Claude Plugin. Workspace/state-kontraktet beskriver endast temporär dialog.
3. Motor: installerad GPT Byggaren 1.7.1, originalets självtest (source, materialize, SHA-256 integrity, installer, smoke build) passerade. Projektet har ingen obligatorisk runtimekod: domänmoduler är offline-stöd och testade internt, tools-listan är tom. Ingen separat projekt-Engine.
4. Distributioner: sex runtime-mål (Chat, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin, OpenCode), plus komplett projekt-ZIP. Custom GPT förblir inaktivt.
5. Dokumentation och hygien: CI, release, tester, status, projektplan, README och projektkontrakt uppdateras. Historiska rapporter, domänfiler och äldre valideringsverktyg behålls. Ingen ursprunglig fil raderad. Båda Skills får samma tre domänreferenser eftersom de delar den fullständiga, oförändrade monolitiska canonical instruktionen; inga runtime-skript eller assets.
6. Slutverifiering: lokal lint, test, bygg- och distributionskontroll. CI på GitHub och faktisk installerad runtimeacceptans (T1–T5) kvarstår. Ingen aktivering eller release godkänns.

## Spårbarhet
`MIGRATION-REPORT.json` innehåller den ursprungliga automatiska bedömningen och det manuellt granskade kompletterande beslutet. Ursprunglig canonical instruktion, Skill-källor, identifierings- och manualregler bevaras. Ingen modulär omstrukturering utan separat godkännande.

## Lokalt verifierade resultat
- Canonical lint: PASS, 0 fel och 0 varningar (ren källkatalog).
- Projektspecifik validering: PASS.
- 51 offline-tester: PASS (inkl. identifiering, manualbelägg, host-gate och arkivtester).
- Originalbygge och sex runtime-validatorer: PASS.
- Current-target leveransvalidator: PASS; samtliga sju ZIP-filer och manifestets artefakthashar.
- Samtliga 65 ursprungliga sökvägar finns kvar i projekt-ZIP; ingen fil har raderats.
- Separat hosttest, GitHub CI och release är inte verifierade.
