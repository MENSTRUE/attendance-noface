# AGENTS.md — Frontend Rules

- Keep all inference requests routed to `/api/*` (never mock predictions in the UI).
- Always show explicit loading, error, and empty states.
- Do not store uploaded images in `localStorage` or external analytics.
