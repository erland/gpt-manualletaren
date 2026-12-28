# Manualletaren – projektstatus

**Projektversion:** 1.2.0 (migreringskandidat från senaste GitHub-release 1.1.2).
**Byggmotor:** GPT Byggaren v1.7.1.

## Leverans
- Två befintliga domän-Skills, canonical instruktion och domänimplementationer bevaras.
- Projekt-ZIP och sex runtime-paket, inklusive Claude Plugin.
- Projektet har ingen obligatorisk lokal runtimekod; separat projekt-Engine behövs inte.
- Kontroller och begränsningar dokumenteras i `docs/MIGRATION-GPT-BYGGAREN-1.7.1.md`.
- `project-status.yaml` är normerande; `project/status.json` är synkroniserad.

## Kvarstår
- GitHub CI på nya migrationsändringar.
- Installerade hosttester av webbsökning, PDF-innehåll och exakt modell-/variantkoppling för använda runtimes.
- Separat beslut om merge och stabil release.

**Releaseklar:** nej. **Aktiverade runtimes:** inga.
