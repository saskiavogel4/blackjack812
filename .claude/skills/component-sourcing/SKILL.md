---
name: component-sourcing
description: How to choose, install, record and adapt UI components from React Bits (reactbits.dev) and 21st.dev with the shadcn CLI. Use when shortlisting, installing or reviewing third-party React components.
---

# Component sourcing: React Bits & 21st.dev

Both libraries are **React + Tailwind** and install through the **shadcn CLI**, so the app must be a
React + Tailwind + shadcn/ui project.

| Library | What it's good for | Install |
|---|---|---|
| **React Bits** (reactbits.dev) — free, open-source, 220+ animated components | Animated text (counters, number roll), backgrounds, interactive cards, micro-interactions | `npx shadcn@latest add @react-bits/<Name>-TS-TW` (variants: JS/TS × CSS/TW — this project uses **TS-TW**) |
| **21st.dev** — 12,000+ community React/Tailwind/shadcn components, blocks and themes | Buttons, panels, dialogs, sliders, toggles, hero/feature blocks | Copy the install command shown on each component's page (a `shadcn add` with the component URL) |

## Selection rules
1. **Need first:** pick a component only for a moment listed in the UX micro-interaction spec or a screen in the UI mockups.
2. **Licence & plan:** check the component's licence; 21st.dev's free plan is limited and React Bits has a Pro tier —
   only free components unless the user approves otherwise.
3. **Weight:** check dependencies before installing. Some effects pull in WebGL/3D or animation libraries
   (e.g. three.js, ogl, gsap). Avoid heavy ones for small effects; never more than one heavy effect per screen.
4. **Accessibility:** must work with keyboard, respect `prefers-reduced-motion`, and not hide meaning in animation.
5. **Restyle:** adapt to the glass design tokens; no foreign colours or fonts.
6. **Wrap it:** use components through our own wrapper in `src/ui/components/` so a library swap touches one file.

## Record every component in `docs/ui/components.md`
| Component | Source | URL | Used for | Dependencies | Licence | Notes |
|---|---|---|---|---|---|---|

The UX expert proposes, the UI expert approves the look, the architect approves dependencies, the engineer installs.
