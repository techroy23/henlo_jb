# Maintenance guidance

- Keep go/, payload/, bootstrap_lite/ and prepare_jb.sh unchanged unless explicitly authorized for a separate review.
- Keep the public file allowlist narrow; never serve the repository root indiscriminately.
- Default Docker networking is network_mode: bridge, with internal port 3000 and configurable published binding.
- Preserve Vita-compatible markup and avoid strict script CSP without hardware testing.
- Run python3 -m unittest discover -s tests -v; tests must not execute exploit scripts or native payloads.
- Do not publish images to GHCR or deploy without explicit approval.
