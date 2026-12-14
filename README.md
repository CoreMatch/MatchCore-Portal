<div align="center">
  <img src="public/images/hero-wide-1x.webp" alt="MatchCore Arena" width="800">
  <h1>MatchCore Portal</h1>
  <p><strong>Competitive Minecraft, with every point accounted for.</strong></p>
  <p><a href="./README.zh-CN.md">简体中文</a></p>
</div>

MatchCore is a competitive Bedwars platform built around focused 1v1 and 2v2 matches, weighted Elo ratings, and a clear record of every result.

This repository powers [mcnb.dev](https://mcnb.dev/), the bilingual home for MatchCore Arena and the Armorial ecosystem.

## Why MatchCore

- **Built for competition.** Step into ranked Bedwars with a rating that reflects every completed match.
- **Your results stay visible.** Career history, rankings, and score changes give progress a lasting record.
- **One identity across the ecosystem.** Armorial connects players, services, and their Minecraft experience.

## Explore

- [MatchCore Arena](https://mcnb.dev/) — the competitive experience
- [Armorial](https://auth.mcnb.dev/) — accounts and ecosystem services
- [Armorial Wiki](https://wiki.mcnb.dev/) — deployment and development documentation
- [Arena Client](https://github.com/CoreMatch/MatchCoreArena-Client) — desktop client source

## About this site

The portal pairs English and Chinese pages with original MatchCore artwork, responsive layouts, and a live Arena status check with a clearly labeled fallback. MatchCore client builds are distributed from source; no prebuilt installer is currently offered.

## Build locally

Use Node.js 22.12 or newer. Install the locked dependencies and build from the repository root.

```bash
npm ci
npm run build
```

The build writes the static site and the post-build Arena status snapshot to `dist/`. Use `npm exec -- astro build` for a local static build without fetching the snapshot. The site builds English and Simplified Chinese routes. The workflow checks the build, while publication is managed separately.

## License

[AGPL-3.0](LICENSE)
