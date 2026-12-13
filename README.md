# henlo
webkit-based jailbreak for Playstation Vita/TV on firmware 3.65+

![bootstrap-idle](https://user-images.githubusercontent.com/30833773/211209121-d036c67b-9ed3-444c-b4d2-5932ad5466e5.jpg)

## Usage

Open [https://vitajb.12388321.xyz/](https://vitajb.12388321.xyz/) in the PlayStation Vita browser to use HENlo. Other browsers show a visitor guide and a safe preview; the preview cannot launch the exploit.

![Non-Vita visitor guide](docs/screenshots/non-vita-page.png)

The Vita page image below is a browser emulation at 960×544, not a capture from physical hardware.

![Vita welcome page](docs/screenshots/vita-page.png)

## this project is currently in the beta phase
focus: bootstrap stability and overall functionality

## Configure the Vita URL

Non-Vita visitors see instructions instead of being redirected. Set the address they should open on their Vita in `.env`:

1. Copy `.env.example` to `.env`.
2. Set `VITA_URL` to the public HENlo address, for example `https://vitajb.12388321.xyz/`.
3. Start or rebuild the service with `docker compose up -d --build`.
4. Visit the site from a non-Vita browser to confirm the instructions show the configured address.

Open that address in the PlayStation Vita browser to use HENlo.

## Self-hosting

```sh
cp .env.example .env
docker compose up -d --build
```

The web container listens on port 3000 and uses Docker's existing default bridge network. Set `HENLO_HOST_PORT` and `HENLO_BIND_IP` in .env to customize the published port and address. For an existing installation, preserve the previous host binding when upgrading (for example port 10008). Configure your reverse proxy to use the published host address and port. Restrict direct origin access when running behind a reverse proxy.

The server exposes only its runtime web assets and /health. It rejects ordinary desktop navigation to the launch page; user-agent detection is an accidental-navigation safeguard, not authentication. The public GitHub Pages deployment, if enabled, does not use this Python server or its safeguards.

The Docker container runs as non-root, with a read-only filesystem, dropped capabilities, no-new-privileges, bounded temporary storage and log rotation. The server limits simultaneous connections and applies socket timeouts. Strict script CSP has deliberately not been enabled pending legacy Vita browser compatibility testing.

Run web-hosting regression tests with:

```sh
python3 -m unittest discover -s tests -v
```

The tests do not execute the jailbreak or its payload. Physical Vita compatibility and upstream software integrity need separate verification.
