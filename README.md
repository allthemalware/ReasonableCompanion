# ReasonableCompanion

Installs the Reason sound packs and Rack Extensions your account can access,
using the same live lists as Reason Companion. Python 3.9+, no dependencies.
Windows, macOS, and Linux (Wine/Bottles).

## Usage

```bash
python3 download_packs.py --dry-run   # list what would be installed
python3 download_packs.py             # install
```

By default it uses Companion's signed-in session (read-only; it is never
renewed, so Companion stays signed in). That session expires within minutes
when Companion is idle, so for long runs sign in separately:

```bash
python3 download_packs.py --login
```

On Linux, point it at the prefix:

```bash
python3 download_packs.py --wine-prefix /path/to/prefix [--wine-user NAME]
```

## Rack Extensions

Every run also checks for Rack Extensions that are missing or out of date, and
asks before downloading them. `--dry-run` lists them. Use `--rack-extensions`
to download without being asked (needed when there is no terminal), or
`--no-rack-extensions` to leave them alone.

Close Reason first. Devices always go into Reason's own folders (`--output`
only moves packs), and an update replaces the older version. Only files are
installed; Reason still checks your license for each device.

## Desktop interface

```bash
python3 reasonable_companion_gui.py   # needs Tk
```

![Desktop interface](docs/screenshots/main.png)

## Options

| Option | Description |
| --- | --- |
| `--dry-run` | List packs and Rack Extensions; write nothing. |
| `-o, --output DIR` | Install packs somewhere other than Companion's Packs folder. |
| `--wine-prefix PATH`, `--wine-user NAME` | Wine/Bottles prefix and user. |
| `--start ID`, `--end ID` | Limit to a pack ID range. |
| `--rack-extensions`, `--no-rack-extensions` | Download Rack Extensions without asking, or skip them. |
| `--login`, `--username NAME --password-stdin` | Sign in with your account. |
| `--no-sync` | Don't register installs with your account. |
| `-v, --verbose` | Show progress and warnings. |

## Notes

- Installed packs are skipped and never modified; re-running resumes.
- Downloads are unpacked beside their folder and moved in when complete.
- Subscription Rack Extensions are listed only if the sign-in shows a Reason+
  subscription, which `--token` cannot show.
- On macOS with python.org Python, run *Install Certificates* once.

## Tests

```bash
python3 -m unittest discover -s tests
```

## License

[MIT](LICENSE)
