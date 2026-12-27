# How to Self-Host OpenClaw on an Ubuntu VPS

![How to Self-Host OpenClaw on an Ubuntu VPS. A red robotic lobster sits on a stack of servers.](images/cover.png)

Your laptop can go to sleep while OpenClaw keeps running. The trick is to give the **Gateway** and the **dashboard connection** different lifetimes. Ubuntu runs the Gateway as a background service. You open an SSH tunnel whenever you want to use the dashboard.

This guide sets up a single-user OpenClaw instance on **Ubuntu Server 24.04 LTS**. You’ll send a test message from your browser, disconnect, then verify that the same Gateway is still running. You can leave port **18789** closed to the internet throughout.

## What runs on the VPS?

The VPS holds your OpenClaw configuration, workspace and session data. For this walkthrough, a hosted model provider handles inference. Prompts and relevant context can leave the VPS, and provider charges may apply. Running model weights on the server would require a separate sizing and deployment plan.

![A laptop browser reaches its own loopback port 18789. SSH forwards the connection to the Ubuntu VPS, where OpenClaw listens on loopback. Only SSH accepts inbound connections from the laptop.](images/private-gateway.svg)

The two addresses in the diagram are identical because each machine has its own loopback interface. Without the tunnel, entering `127.0.0.1` in your browser reaches your laptop. With the tunnel, SSH carries traffic on that local port to the VPS. This follows [OpenClaw’s remote access guide](https://docs.openclaw.ai/gateway/remote).

You’ll need a fresh VPS with systemd, an existing sudo account, working key-based SSH access, and a supported [model provider](https://docs.openclaw.ai/providers). The commands assume a Bash login shell on Ubuntu and an OpenSSH client on your computer. You can skip the domain, reverse proxy and public web server. The examples assume SSH port 22. For a custom port, use `-p PORT` with SSH and `-P PORT` with SCP.

### Check the project before you install

The [official OpenClaw repository](https://github.com/openclaw/openclaw) is a useful starting point for checking the project owner, reading the README and finding [release notes](https://github.com/openclaw/openclaw/releases). You can follow this guide without cloning the repository.

[![The public openclaw/openclaw repository on GitHub with its main branch, file list and About panel.](images/openclaw-github.png)](https://github.com/openclaw/openclaw)

*GitHub screenshot of [openclaw/openclaw](https://github.com/openclaw/openclaw). Check the owner and repository name before following installation links.*

## 1. Give OpenClaw its own Linux account

In your VPS provider’s firewall, allow inbound SSH from your trusted IP on the port you already use. Keep inbound TCP 18789 closed for IPv4 and IPv6. Leave your working admin session open while testing the new login.

On **your computer**, connect with your usual administrator account. Replace `admin` and `vps.example.com` throughout with your actual login and host.

```bash
ssh admin@vps.example.com
```

On the **VPS as admin**, install the prerequisites and create an unprivileged user. If `openclaw` already exists, choose a fresh username and adjust the login, group and home directory in the account and SSH steps. Keep the CLI name unchanged.

```bash
sudo apt update
sudo apt install -y ca-certificates curl git less
sudo adduser --disabled-password --gecos "" openclaw
sudo install -d -m 700 -o openclaw -g openclaw /home/openclaw/.ssh
sudo loginctl enable-linger openclaw
```

[Ubuntu’s lingering setting](https://manpages.ubuntu.com/manpages/noble/en/man1/loginctl.1.html) starts the user’s service manager at boot and keeps it available after logout. That matters when the last SSH session closes.

On **your computer**, open a second terminal. These commands assume your chosen **public** key is `~/.ssh/id_ed25519.pub`. Substitute the correct path if needed.

```bash
scp ~/.ssh/id_ed25519.pub admin@vps.example.com:openclaw-login.pub
```

Back in the **admin session**, install that single public key for the new account. This command replaces the destination file, so use it only for the fresh account you just created.

```bash
sudo install -m 600 -o openclaw -g openclaw "$HOME/openclaw-login.pub" /home/openclaw/.ssh/authorized_keys
```

From **your computer**, test a direct login.

```bash
ssh openclaw@vps.example.com
```

Keep using this new session for the remaining VPS commands. A direct login gives the user a systemd session. Keep the private key on your computer and leave this account out of the sudo group.

## 2. Install OpenClaw without system-wide Node.js

On the **VPS as openclaw**, download the [official user-local installer](https://docs.openclaw.ai/install/installer). It installs its own Node.js runtime and CLI under your home directory.

![The OpenClaw installer comparison lists install-cli.sh as the option that keeps Node and OpenClaw together without root access.](images/installer-options.png)

*The second row of [OpenClaw’s installer comparison](https://docs.openclaw.ai/install/installer) is the one to follow for this account.*

```bash
cd "$HOME"
curl -fsSL --proto '=https' --tlsv1.2 https://openclaw.ai/install-cli.sh -o install-cli.sh
less install-cli.sh
```

Press `q` to exit the viewer. If the download succeeded and you’re comfortable running the script, continue in the same session.

```bash
bash install-cli.sh --no-onboard
export PATH="$HOME/.openclaw/bin:$PATH"
openclaw --version
```

If the version prints, make the path available to future Bash login sessions. Ubuntu’s default Bash setup reads `~/.profile` on login.

```bash
grep -qxF 'export PATH="$HOME/.openclaw/bin:$PATH"' ~/.profile || echo 'export PATH="$HOME/.openclaw/bin:$PATH"' >> ~/.profile
```

If the command is missing, try `"$HOME/.openclaw/bin/openclaw" --version`. A successful result points to a shell path issue. If the file is missing, check the installer output before continuing.

## 3. Choose a model and install the Gateway service

Run the [manual onboarding wizard](https://docs.openclaw.ai/cli/onboard) on the VPS.

```bash
openclaw onboard --flow manual --install-daemon
```

![OpenClaw’s setup options distinguish the quick start from the manual wizard, which prompts for port, bind address and secret storage.](images/setup-path.png)

*The [onboarding reference](https://docs.openclaw.ai/cli/onboard) explains why we use `--flow manual`. It lets you confirm the listening address before starting the service.*

|Setting|Choice for this setup|
|---|---|
|Gateway location|Local. The wizard is running on the machine that will host the Gateway.|
|Model|Choose a provider and a model your account can access. Use the wizard’s sign-in or secret prompt.|
|Listen address|Loopback, on port `18789`.|
|Authentication|Keep authentication enabled. Use a generated token if offered.|
|Service|Install the background service with Node.|
|Channels and extra tools|Skip optional integrations until browser chat works.|

Choose the local Gateway even though the VPS is remote **to you**. Selecting remote mode here would configure the CLI to connect to a Gateway somewhere else.

Keep provider credentials out of shell commands, screenshots and shared logs. Review [OpenClaw’s security guidance](https://docs.openclaw.ai/gateway/security) before granting file, shell or messaging access. An unprivileged account still has access to its own files.

## 4. Verify the listener before opening the dashboard

On the **VPS**, check each part separately.

```bash
openclaw gateway status
openclaw gateway health
loginctl show-user "$USER" -p Linger
ss -lnt 'sport = :18789'
openclaw security audit
```

Look for a running service, a successful health check and `Linger=yes`. Inspect the **Local Address** column of `ss`. A listener on `127.0.0.1:18789` or `[::1]:18789` is local to the server. The tunnel below needs the IPv4 listener.

If you see `0.0.0.0:18789`, `[::]:18789`, `*:18789` or a public address in that column, stop the Gateway with `openclaw gateway stop`. Revisit the manual wizard, select loopback and repeat the checks. Review any significant audit findings before connecting accounts.

## 5. Open the dashboard through SSH

On **your computer**, start a separate terminal and leave this command running.

```bash
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18789:127.0.0.1:18789 openclaw@vps.example.com
```

A quiet terminal is expected. The first address belongs to your computer, the second to the VPS. The explicit local bind keeps other computers on your network from using your forwarded port.

In the **VPS session**, generate a temporary browser pairing link.

```bash
openclaw dashboard --json --browser-only
```

![OpenClaw Dashboard CLI documentation showing the browser-only command for pairing a browser.](images/browser-pairing.png)

*Use the third command in the [Dashboard CLI examples](https://docs.openclaw.ai/cli/dashboard) on a VPS without a browser.*

Copy the complete `browserUrl` value into a trusted browser on **your computer** within ten minutes. Keep the link private. The [dashboard CLI reference](https://docs.openclaw.ai/cli/dashboard) explains how this option omits the reusable Gateway credential.

If the browser asks for device approval, run `openclaw devices list` on the VPS. Match the pending request to the browser you just opened, check its role and permissions, then replace `REQUEST_ID` below with that request’s ID.

```bash
openclaw devices approve REQUEST_ID
```

If the request is unfamiliar, leave it pending. Follow the [browser pairing guide](https://docs.openclaw.ai/web/control-ui/connect-and-pair) for expired links or a changed browser profile.

## 6. Prove the setup survives a disconnect

The [OpenClaw product demo](https://openclaw.ai/) shows a conversation beside an invoice dashboard. A new installation can look much simpler. For this test, you only need the message box.

![OpenClaw product demo with chat in the center, a message box at the bottom and an invoice summary on the right.](images/openclaw-demo.png)

*Official OpenClaw demo, shown for orientation. The example data and integrations are specific to the demo.*

In the dashboard, send a short message such as **“Reply with the word ready.”** A reply exercises the model connection. A loaded page alone proves only that the browser can reach the UI.

![Three checks isolate faults. Gateway health tests the service, the dashboard tests the tunnel and browser pairing, and a chat reply tests model access.](images/checks.svg)

For a stronger test, run this on the VPS and note the process ID (PID) for the Gateway listener.

```bash
ss -lntp 'sport = :18789'
```

Press **Ctrl+C** in the tunnel terminal, then exit all SSH sessions belonging to `openclaw`. Wait a minute. Reconnect as `openclaw`, run the same command again and compare the PID. Check `openclaw gateway status` as well. A changed PID means the process restarted or was replaced. A successful health check tells you it is available now.

Restart the tunnel. In the same paired browser, visit the local dashboard at `http://127.0.0.1:18789/` and send another message. You can now close the tunnel whenever you finish using the dashboard.

## If something fails, start with the last check that worked

|Symptom|What to check|
|---|---|
|Gateway service is installed but stopped|Run `openclaw gateway start`, then `openclaw gateway status --deep`. Review `openclaw logs --follow` on the VPS.|
|The service disappears after logout|Check `Linger=yes` and confirm that you installed the background service under the same account you’re logging into.|
|SSH says “Address already in use”|Check for an existing tunnel or local Gateway on your computer. Close only a process you recognize, then retry.|
|SSH reports “Connection refused” when you open the page|Check the VPS listener and port. A successful SSH login alone cannot verify that the Gateway is listening.|
|Dashboard opens but pairing expires|Generate a fresh `browserUrl` and use the same browser profile. Keep authentication enabled.|
|Dashboard connects but chat fails|Check the selected model, provider credentials, available quota and outbound HTTPS access. Run `openclaw onboard` to revisit model setup.|

## Back up before the first upgrade

Run these commands as **openclaw** on the VPS.

```bash
openclaw backup create --verify
openclaw update --dry-run
```

Treat the [backup archive](https://docs.openclaw.ai/cli/backup) as sensitive. Save an encrypted copy outside the VPS and check that you can recover it. Verification checks the archive. A test restore on a separate machine gives you stronger evidence that the recovery plan works.

When you’re ready for a potential service restart, follow the [update guide](https://docs.openclaw.ai/install/updating) and repeat your checks.

```bash
openclaw update
openclaw gateway health
openclaw security audit
```

Keep the browser chat test as your baseline. Add one integration at a time and repeat that test after each change. If a new channel fails while browser chat still works, you’ve already narrowed the problem to the new integration.
