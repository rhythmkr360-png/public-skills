# App development: from request to verified behavior

Use this playbook when implementing or revising an application feature. Its goal is a usable flow in the existing product, not a separate demo that resembles it.

## 1. Trace one user journey

Start with the action a person takes, what they should see afterward, and what must stay intact. Locate its real entry point, screen or controller, data layer, and tests. Check the repository's build commands, variants, supported environments, assets, and current working changes before choosing an implementation.

Write a short acceptance case. For example: “From the editor, open a supported file. Its contents appear. Canceling a subsequent file picker keeps that document unchanged. An unreadable file offers a useful retry.” Use a synthetic fixture, not someone's document.

## 2. Build the complete path

- **Interaction and state:** Wire the actual control to its action and result. Handle the relevant initial, loading, empty, success, error, offline, and permission states. A retry should either recover or explain how to proceed. Never present simulated data or an inactive control as a working feature.
- **Data:** Make ownership and state changes clear. Preserve existing documents, preferences, and work in progress on cancellation or failure. Check format and size boundaries for file input. For a network dependency, handle unavailable service, slow responses, malformed data, and repeated requests. Do not silently discard existing data to make a migration pass.
- **Interface:** Show what matters first: a meaningful title, the next action, and useful feedback. Make type readable, focus visible, touch targets usable, and labels understandable without color or an icon alone. Check narrow layouts and long or translated text. Use animation and decoration only when they help someone understand a change.
- **Platform behavior:** Follow the platform's navigation, permissions, lifecycle, and storage conventions. On a mobile app, check returning from the background, navigating back, rotation or recreation, and denied or revoked permissions when relevant. For game interfaces, bind artwork to real interactive controls and try the supported input methods during play.

## 3. Verify the result, not just the build

| Check | Evidence to collect |
| --- | --- |
| Build | The intended target and variant build from the documented command. |
| Core flow | Run the acceptance case from its actual entry point and record what happens. |
| Boundaries | Try one realistic failure, a cancellation, and a retry; verify existing data survives. |
| Regression | Run focused tests and the relevant wider suite. Include neighboring behavior that should not change. |
| Presentation | Inspect supported screen sizes and interaction methods for clipping, lost focus, obscured controls, or unreadable text. |

Use applicable rows rather than claiming irrelevant checks. Identify whether each observation came from a test runner, simulator, browser, or physical device. An emulator pass does not establish hardware behavior. When upgrades alter stored data, verify both a fresh install and an upgrade from representative synthetic state.

## 4. Hand off and release deliberately

List changed areas, exact steps to reproduce the check, verified results, and remaining risks. Record persistent decisions with a date and reason so a later change can revisit them. Exclude credentials, personal identifiers, machine-specific paths, raw logs, and private screenshots from the handoff.

If an artifact was requested, identify its version, target, build type, and project-relative location. For Android, distinguish a debug build, unsigned release, signed release, and store bundle. Report whether the artifact was built, tested, submitted, or observed live. These are different claims; do not infer the later stage from the earlier one or release anything solely because this checklist mentions it.
