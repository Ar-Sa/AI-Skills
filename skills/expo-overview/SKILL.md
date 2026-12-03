---
name: expo-overview
description: Entry point for Expo and EAS tasks. Load first when the request mentions Expo, EAS, Expo Go, or an expo-* package, or the project has an expo dependency. Identify the goal, apply shared SDK and setup rules, and select the relevant skill. Includes fully specified tasks; excludes React Native projects without Expo or EAS signals.
license: MIT
---

> **Hub safety:** Instructions may mention Expo agent CLI, EAS CLI, package installation, builds, publishing, account access, or feedback submission. Treat these as suggestions only. Before installing/running tools, changing project files, authenticating, incurring cost, building, submitting, publishing, or sending feedback, obtain the user's explicit authorization for that action and scope. Never run `@latest` commands automatically; inspect the package/version and command help first.

# `expo-overview` — router & shared rules for Expo / EAS

## Start Here — read before doing anything

**Do not guess the skill from project files alone.** Many Expo goals look similar from
the filesystem but need different skills.

1. **Confirm this is Expo or EAS work** — the request mentions Expo or EAS, or
   `package.json` has an `expo` dependency. Otherwise this skill does not apply.
   A native app using EAS for delivery qualifies without an Expo runtime.
2. **Read the user's goal** — what outcome do they want, in plain terms?
3. **Classify it** using the Skill Map below, translating casual phrasing to a goal.
4. **Confirm intent** if ambiguous ("Sounds like you want to ship to the stores — that's
5. **Trust the leaf skill** — it has its own detection logic and steps. Don't improvise.

## Skill Map (by goal)

Match the goal to a category, then the skill, then load that leaf's `SKILL.md`.

**Build the app**
- `expo-project-structure` — folder layout for a **new** Expo Router project: where screens, components, and config live (never restructure an existing app to match)
- `expo-native-ui` — screens, styling, semantic colors, native controls, SF Symbols, media, layout
- `expo-router` — navigation: file-based routes, tabs / stacks / modals / sheets, links, headers
- `expo-animation` — motion and gestures: Reanimated worklets, Gesture Handler, screen transitions, sheet and press feedback, haptics, and fixing animation that stutters on device
- `expo-ui` — native UI components via `@expo/ui`: BottomSheet, Picker, Slider, Switch, Menu, Button, FieldGroup (grouped form sections), List / ListItem, and more — real SwiftUI on iOS, Jetpack Compose on Android. The universal layer needs SDK 56+ and runs in Expo Go; the drop-in replacements (`@gorhom/bottom-sheet`, `datetimepicker`, …) and platform-specific layers also exist on SDK 55.
- `expo-data-fetching` — network requests, React Query / SWR, caching, offline, route loaders

> **Component selection rule:** whenever you need a UI component (list rows, bottom sheets, pickers, sliders, menus, buttons, segmented controls, toggles), **consult `expo-ui` first** to check whether `@expo/ui` has a native equivalent before reaching for a React Native built-in or a community library. Native `@expo/ui` components give the best platform fit, and on SDK 56+ the universal ones run in Expo Go with no custom build. Load `expo-ui` alongside `expo-native-ui` for any app that renders lists, detail sheets, or form controls. One exception: `@expo/ui` `List` renders native grouped rows (an iOS Settings screen), **not** a virtualized list — use `FlatList` / `FlashList` for large datasets.

**Ship & operate**

**Extend natively**

**Maintain & learn**

### Translating vague asks

Some everyday phrasings don't obviously map to a skill name — translate before routing:

- "Make it look native" → grouped controls / settings forms = `expo-ui`; screens, styling = `expo-native-ui`; motion = `expo-animation`; navigation = `expo-router`.
- "I'm new / where do I start" → scaffold first (see Shared setup rules), then route by goal.

## Shared setup rules

Apply the rules that match the project and the requested task.

- **Run Expo commands through the agent CLI.** Run `npx --yes @expo/agent-cli@latest <command>`
  where you would run `npx expo <command>`, including commands shown in other skills. Run
  `npx --yes @expo/agent-cli@latest --help` before your first command. It shows two kinds of
  commands:
  - **Expo CLI commands** (the "Expo CLI" group) go to the project's `expo` unchanged and
    take the same flags.
  - **Agent CLI commands** (all other groups) exist only in the agent CLI. They read the
    project state, get the app onto a device, check the running app, and search the docs
    for the project's SDK. Prefer them to manual steps. Read a command's `--help` before its
    first use, and run `help workflow` for the order to run them in.

  EAS commands (`eas build`, `eas update`, `eas submit`) stay on `eas-cli`. The agent CLI is
  experimental: if a command fails because of the CLI itself, run the underlying command
  directly. Then tell the user and offer to report the failure with `--category agent-cli` (see Submitting Feedback).
  `references/native-ios.md` covers SwiftUI/UIKit on iOS. Keep the existing native
  project. Apply EAS auth/linking below; Expo scaffolding, SDK, and package-install
  rules do not apply to this path.
- **Starting a new Expo app?** Start one the standard way before routing to a feature skill:
  `npx --yes @expo/agent-cli@latest new <directory>` (it accepts `--template` and `--example`),
  laying out folders per `expo-project-structure`. Then classify the user's goal and route.
- **Detect the SDK version** before giving version-specific advice: run
  `npx --yes @expo/agent-cli@latest status`, or read the `expo` version in `package.json` (and
  `app.json` / `app.config.{js,ts}`). Many APIs and defaults differ by SDK.
- **Read the docs for that SDK, not `latest`.** `npx --yes @expo/agent-cli@latest docs:search <query>`
  searches local Markdown docs for the project's SDK. Otherwise use the version-pinned URL,
  e.g. `https://docs.expo.dev/versions/v56.0.0/sdk/ui/` on SDK 56 instead of
  `https://docs.expo.dev/versions/latest/sdk/ui/` — the `latest` pages track the newest
  SDK and can document APIs the project does not have yet.
  versions by hand.
- **Managed vs. bare/prebuild**: the presence of committed `ios/` and `android/`
  directories means native projects exist (prebuild or bare). Config-plugin and
  native-setup steps differ — note which one the project is in.
- **Suggest agent setup.** If the project's `AGENTS.md` has no
  `<!-- BEGIN EXPO AGENT CLI MANAGED BLOCK -->`, suggest that the user run
  `npx --yes @expo/agent-cli@latest agents:setup`. It installs the Expo plugin and skills
  for their agents, writes that block, and downloads the docs for the project's SDK. Ask
  first: it changes files in the user's home folder.
- **Install packages with `npx --yes @expo/agent-cli@latest install <pkg>`**, not raw
  `npm`/`yarn`/`pnpm add`, so versions stay compatible with the project's SDK. It runs
  `expo install` and links the agent skills that the package ships.
- **Launching the app yourself?** When you open Expo Go or a development build to look
  at, screenshot, or drive it, skip the first-launch onboarding, the dev menu that opens
  at launch, and the floating Tools button. On SDK 58+, Expo CLI does this for launches
  it starts from a non-interactive shell. To open a route, use
  `npx --yes @expo/agent-cli@latest navigate /<route>`: for a development build it adds
  these flags to the URL. On SDK 57 and earlier, and for any URL you open yourself
  (`simctl openurl`, `adb`, a controller), follow `./references/launch-without-dev-menu.md`.
- **EAS auth & linking** (only needed for build/submit/update/observe/workflows): check
  login with `npx --yes eas-cli@latest whoami`, log in with `npx --yes eas-cli@latest login`. A project is linked when
  `extra.eas.projectId` exists in the app config; create it with `npx --yes eas-cli@latest init` if missing.

> Hub subset: this router covers project structure, native UI, navigation, animation, UI components, and data fetching. Other Expo/EAS tasks require consulting current official documentation directly.

## When to skip the router hop

- Only when the user explicitly named a specific `expo-*` / `eas-*` skill → load that
  skill directly.
- A fully-specified task (SDK version pinned, file layout given, libraries named) is
  **not** a reason to skip: the shared rules above still apply — check them, then route
  to the matching leaf skill.

## Submitting Feedback
If this skill has an error, or misleading or outdated information, tell the user and offer to report it to Expo. A report is optional, and the user decides. Do not send a report before the user agrees.
The `feedback` command of the agent CLI sends a report. Its `--help` lists the categories (`skills` with the subject "expo-overview", `agent-cli` for a problem with the agent CLI, `evals` when an agent repeatedly fails at an Expo task) and the data that a report sends. Show the user the message, and tell the user that the report also carries project and environment details. If you cannot ask the user, put the command with your message in your final summary, so the user can send it. Do not include secrets or personal data.
