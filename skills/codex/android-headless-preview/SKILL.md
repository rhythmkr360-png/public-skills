---
name: android-headless-preview
description: Use when validating Android UI via headless tests, screenshots or emulator/device testing.
---

# Android preview and validation

Use the project's existing test and preview tooling. Inspect Gradle, SDK versions, UI framework, configured test runner and available devices. For screenshot checks, use supported Compose/UI test tooling or a compatible headless runner; use a physical device or emulator for platform behavior when available.

- Reproduce the screen with realistic states and fixtures. Cover common screen widths, fonts, themes, localization, focus and permission denial.
- Run build and targeted tests, then render and inspect the actual image. Compare UI states and verify text, clipping, contrast, spacing and input interactions.
- Do not treat a screenshot-only pass as proof of lifecycle, storage, sensors, keyboard, real performance or app-store release behavior.
- Manage dependencies through trusted build configuration. Do not copy private offline binary caches, signing keys or emulator user-data images into a shared repository.
- Record exact build variant, device or runner, screenshot dimensions, checks and known unverified cases. Preserve existing emulator data; clean temporary artifacts only when authorized.
