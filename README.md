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
