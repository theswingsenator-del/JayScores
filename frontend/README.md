# JayScores frontend

Next.js 16 + React Three Fiber app that renders the JayScores prediction boards (football and basketball).

```bash
npm install
npm run dev     # http://localhost:3000
npm run build   # production build
```

The app reads predictions from the FastAPI backend in `../backend`. See the [root README](../README.md) for the full setup, including environment variables.

Note: the 3D canvas is imported on mount rather than through `next/dynamic` or `React.lazy`, because wrapping the R3F `Canvas` that way causes WebGL context loss under Next 16.
