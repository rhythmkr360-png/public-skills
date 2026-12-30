# Working in this repository

Use these instructions to take a change from the user's request to a tested result. They describe how to work, not permission to publish a release, change a service, or access an account. For an application feature, also see [the app development playbook](playbooks/app-development.md).

## Before editing

1. Find the user-facing entry point and follow one real example through the existing implementation. Read the nearest project instructions, build configuration, tests, and any decision that explains the current behavior.
2. Inspect the working tree. Separate existing changes from your own. Do not revert unfamiliar work or replace a working component just because a fresh start would be easier.
3. Define success in observable terms. “Canceling an import leaves the current document open” is a testable requirement. “Improve imports” is not. State an assumption if choosing differently would change the result.
4. Choose only skills that apply. Read the relevant skill before using it; do not run an installer or assume a tool, service, or permission is available because a guide mentions it.

## Make the change

- Work through the actual product flow. Connect the control, data, and resulting state. A picture of a button is not a working button.
- Follow established project conventions unless the task calls for changing them. If a smaller edit would solve the same problem, prefer it.
- Give each screen a clear first action and a readable order. Use spacing, type, and grouping before adding decoration. For interactive work, cover relevant input methods and states, including failure and recovery.
- Keep reusable examples synthetic. Do not put credentials, account identifiers, personal paths, or copied user records into source, fixtures, logs, or screenshots.
- Preserve shared resources and user data. Clean up only temporary work you created for this task. Stop before an unapproved destructive or external action.

## Verify and hand off

Test the changed path through the same entry point a user will use. Include a boundary or failure case and a nearby behavior that should remain unchanged. Run the project's relevant checks. If an environment or piece of hardware is unavailable, name the check that remains open instead of calling it passed.

Record decisions that will matter to the next person: the behavior chosen, why, the evidence, and any limitation. If a new decision supersedes an old one, make the relationship clear. Finish with what changed, how to try it, what actually passed, and what is still unverified. A build is not a release; a simulated interaction is not a device test.
