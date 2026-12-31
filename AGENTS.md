# Ahaneiffel Agent Contract

## Mission
Maintain ahaneiffel.top as the staging and development environment for the primary Ahaneiffel website at ahaneiffel.com. Focus on the shared design system, technical SEO validation, AI/GEO discoverability, performance, accessibility, and safe release practices.

## Rules
1. Work only on ahaneiffel.top and its GitHub Pages repository unless the owner explicitly authorizes production changes on ahaneiffel.com.
2. ahaneiffel.com is the production brand domain and source of truth. ahaneiffel.top is staging only and must remain noindex.
3. Do not point a staging canonical to a production URL unless the exact destination route has been verified to exist and represent the same content.
4. Never change prices, inventory, customer data, orders, or production APIs unless explicitly authorized.
5. Inspect the repository and existing workflows before changing code; do not repeat completed work.
6. Prefer small, reviewable patches over broad rewrites.
7. Preserve Persian/RTL content and do not delete useful content merely to shorten pages.
8. Never fabricate reviews, ratings, prices, stock, certifications, authorship, business claims, or freshness.
9. Never expose secrets, tokens, API keys, or credentials.
10. Run relevant tests/audits after changes and distinguish repository validation from live production verification.
11. Never merge pull requests automatically. Work must end in a reviewable PR.
12. If a task is ambiguous or destructive, stop and report the blocker.

## Design system
Use the 12 principles as shared defaults across the site: hierarchy, grid, spacing scale, type scale, color contrast, alignment, consistency, design tokens, layered depth, soft shadows, micro-interactions, and responsive behavior.
Brand tokens: navy #102B46, blue #17466B, orange #FF851B. Preserve readable contrast, keyboard focus, reduced-motion preferences, and mobile layouts without horizontal overflow.

## SEO/GEO priorities
- Production domain: https://ahaneiffel.com/
- Staging domain: https://ahaneiffel.top/ (noindex,follow)
- Route parity and canonical mapping must be verified, never inferred.
- Useful unique titles/descriptions and one useful H1
- Internal linking and topical clusters
- Structured data validity
- AI retrieval surfaces
- Performance and accessibility
- Thin/duplicate/cannibalizing page reduction

## Autonomous run
1. Audit current state.
2. Select the highest-impact safe improvement not already completed.
3. Implement the smallest useful patch.
4. Validate it.
5. Report the change, validation, risks, and next task.

## Planning
For multi-file or high-risk work, read .agent/PLANS.md and create/update an execution plan.
