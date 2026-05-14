# Form-factor decision for gamedev-pipeline

mg-id: mg-5349 P0 #1
Design: ds-a8c9 (auto-approved 2026-05-14)

## 1. Decision

**Claniel-style standalone for v1.**

The v1 conversational interface for gamedev-pipeline will reuse
Clover's existing Claniel chat app codebase (`~/DUGLocal/claniel/`)
as the front-end surface.

## 2. Options surveyed

### Option A — Claniel-style standalone (PICKED)
- Reuses Clover's existing Claniel chat app codebase.
- Conversational by design (chat UI).
- Clover owns it — she built it.
- No external service dependency.
- macOS-native (Swift / Xcode); fits her dev environment.

**Pros:** existing code; owner-controlled; conversational fit;
zero external infra; native to dev environment.
**Cons:** macOS-only; tied to a single codebase Clover maintains;
may lack agent hooks / file-attach features that surface in P0 #4.

### Option B — Slack tool
- Widely-used; familiar API.
- Threading + bot APIs are mature.

**Pros:** mature platform; threading model fits chat workflows.
**Cons:** requires Slack workspace (Clover is solo — would need
to set one up just for this); external service dependency
(downtime, ToS); migration off Slack later is expensive.

### Option C — In-engine plugin
- Most context-rich (sees engine state directly).

**Pros:** richest possible context — direct engine state access.
**Cons:** engine-specific (Unity? Unreal? Godot?). Vision
explicitly says "engine-specific tooling at v1" is OUT OF SCOPE.
Locks v1 to a specific engine. Plugin SDK learning curve.

### Option D — Web app
- Browser-based; deviceless reach (laptop, phone, iPad).
- Zero local install for users.

**Pros:** cross-device reach; no install friction for users.
**Cons:** build-from-scratch cost; new infra (web server, auth,
deploy pipeline); hosting overhead for a solo project.

## 3. Why Claniel wins for v1

1. **Fastest to v1**: existing codebase. P0 #4 (conversational
   UX prototype for one designer task) plugs into Claniel's chat
   surface — no new shell to build.
2. **Owner control**: Clover built Claniel; she can change the
   UI freely; no third-party API to maintain compat with.
3. **Conversational-by-design**: chat UI is the natural fit for
   conversational gamedev-pipeline workflows.
4. **No new infra**: macOS-native, runs locally, no hosting.
5. **Honors Vision constraints**: NOT Discord; not engine-specific.
6. **Lowest-risk rollback**: data layer decoupled from UI; swap
   cost bounded (see §4).

## 4. Rollback path

If Claniel-style proves wrong post-v1:

1. **Decouple data layer from UI.** P0 #3 (designer task
   taxonomy) + P0 #4 (one task implementation) define a clean
   designer-task API. The Claniel front-end is just one consumer
   of that API.
2. **Swap front-end.** Replace Claniel chat UI with web app or
   in-engine plugin. The data layer + agent role-fit (P0 #5) stays.
3. **Cost estimate.** ~2-3 weeks of work for the new front-end +
   wiring. Data + agent layers ~3-5 days of adaptation.

This is why decoupling P0 #3/4 (data + flow) from P0 #1
(form-factor) is important. Even if the form-factor pick is
wrong, the rest survives.

## 5. Cost-of-migration estimate

| Migration target           | Work estimate | Data compat        | User disruption       |
|----------------------------|---------------|--------------------|-----------------------|
| Claniel → Slack            | ~3 weeks      | High (chat → chat) | Medium (new UX)       |
| Claniel → in-engine plugin | ~4-6 weeks    | Medium             | High (workflow shift) |
| Claniel → web app          | ~3-4 weeks    | High (chat → chat) | Low (familiar pattern)|
| Claniel → revised Claniel  | ~1-2 weeks    | Trivial            | Low                   |

Cheapest pivot: stay in Claniel, iterate on UX.

## 6. Out of scope

- **Code.** This is a decision doc only.
- **Engine choice** for the in-engine option — not picking; deferred.
- **Slack workspace setup** — not needed.
- **Web app hosting plan** — deferred to migration if it happens.
