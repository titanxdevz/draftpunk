# How to Set Up Geyser & Floodgate on Minecraft

![How to Set Up Geyser and Floodgate on Minecraft. A bridge joins two floating islands above a waterfall.](images/cover.png)

Your Java friends have already built a base. Someone else wants to join from a phone. Can they play in the same world without buying Java Edition or starting over?

Yes. On a **Minecraft Java server running Paper**, install Geyser and Floodgate together. Java players keep their usual address. Bedrock players use a separate port that takes them into the same world.

This walkthrough assumes you already have one working Paper server, access to its files and console, and permission to change its network settings. It covers **self-hosted Paper with Geyser’s built-in NetherNet signaling**. If you use a hosting panel, check the allocation notes below. For Velocity, BungeeCord, Fabric or a standalone bridge, choose the matching platform in the [Geyser setup guide](https://geysermc.org/wiki/geyser/setup/) before installing anything.

## What each plugin does

[Geyser](https://github.com/GeyserMC/Geyser) translates communication between a Bedrock client and a Java server. [Floodgate](https://github.com/GeyserMC/Floodgate) lets a player join with their Bedrock account without needing a separate paid Java account. Keep `online-mode=true` in `server.properties` for this direct Paper setup. Java players continue signing in normally.

![Java players connect directly to Paper over TCP 25565. Bedrock players use Geyser and Floodgate on TCP and UDP 19132. Both paths end in the same world.](images/diagram-crossplay.svg)

*These are example ports. The Java address can stay exactly as it was. The Bedrock port needs its own allocation.*

## 1. Check three versions before downloading

In the Paper console, type `version` and note the Minecraft version. Then compare it with the [live Geyser compatibility table](https://geysermc.org/wiki/geyser/supported-versions/).

[![Geyser's compatibility page lists supported Bedrock versions and the Java client version that Geyser emulates.](images/screenshot-versions.png)](https://geysermc.org/wiki/geyser/supported-versions/)

*The [GeyserMC snapshot](https://geysermc.org/wiki/geyser/supported-versions/) shows Bedrock 26.40–26.71 and Java Edition 26.4.1. Check the live page again after any game update.*

|What to check|What to do|
|---|---|
|Bedrock game version|Use a client in the supported range. For the NetherNet setup below, Geyser recommends 26.50 or newer within that range for full support.|
|Minecraft Java server version|If Paper already accepts the Java client version Geyser emulates, continue. For an older compatible server, install [ViaVersion](https://viaversion.com/) to accept that newer client protocol.|
|Java runtime running Paper|Check your host’s startup log or run `java -version` in the server shell. [Paper’s runtime table](https://docs.papermc.io/paper/getting-started/) recommends Java 25 for Paper 26.1 and newer.|

Minecraft Java Edition 26.4.1 and the Java 25 runtime describe different things. Upgrading the runtime alone won’t make an older server accept newer Minecraft clients. For servers older than 1.20.5, consult Geyser’s older-server instructions before using the Spigot plugin.

## 2. Get the two Paper plugins

The [GeyserMC GitHub repository](https://github.com/GeyserMC/Geyser) is useful for checking the project owner and looking up known issues. The green **Code** button gives you source code. Paper needs compiled plugin files.

[![The GeyserMC/Geyser repository on GitHub with its source tree and project description.](images/screenshot-github.png)](https://github.com/GeyserMC/Geyser)

Open the [official GeyserMC downloads page](https://geysermc.org/download/). Use the **Geyser** tab first, then switch to **Floodgate**.

[![The GeyserMC download page has separate Geyser, Floodgate and Other Projects tabs.](images/screenshot-downloads.png)](https://geysermc.org/download/)

*Both plugins come from [GeyserMC](https://geysermc.org/download/). Select the Spigot build on each tab for a Paper server.*

- **Geyser** — download `Geyser-Spigot.jar`.
- **Floodgate** — download the Floodgate Spigot JAR, typically `floodgate-spigot.jar`.

If you’re unsure why the filenames say Spigot, the [official setup selector](https://geysermc.org/wiki/geyser/setup/) groups Paper and Spigot together.

![GeyserMC setup showing Self Host and Paper / Spigot selected, with the Geyser-Spigot.jar download link.](images/screenshot-paper.png)

Stop the server cleanly with `stop` in the console. Back up your worlds, `server.properties` and `plugins/` folder. Put the downloaded files directly inside the server’s `plugins/` directory. Remove any superseded copies of the same plugins from that directory after backing them up.

```text
minecraft-server/
├── server.properties
├── plugins/
│   ├── Geyser-Spigot.jar
│   └── floodgate-spigot.jar
└── world/
```

Start Paper and let it finish loading. Run `plugins` in the server console. Confirm Geyser and Floodgate are enabled, then stop the server again. This first start creates the configuration files.

## 3. Tell Geyser to use Floodgate

Open `plugins/Geyser-Spigot/config.yml`. Find the existing `bedrock:` section. Change the following two values, preserving the rest of that section.

```yaml
bedrock:
  port: 19132
  transport: nethernet
```

In **the same Geyser file**, search for `auth-type:`. Keep its existing indentation and replace just that line with the following setting.

```yaml
auth-type: floodgate
```

These are excerpts. Pasting a second `bedrock:` block or adding `auth-type` at the bottom of the file can leave the intended setting unchanged.

[![Floodgate’s Paper and Spigot instructions show that auth-type belongs in Geyser’s configuration.](images/screenshot-floodgate.png)](https://geysermc.org/wiki/floodgate/setup/)

*The [Floodgate instructions](https://geysermc.org/wiki/floodgate/setup/) distinguish a same-server installation from a proxy setup. With both plugins on this Paper server, leave Floodgate’s key in place and keep it private.*

Save the file and start Paper. Watch the console for a successful Geyser startup on the chosen port. If the console reports that the address is already in use, resolve that conflict before changing any firewall rules.

## 4. Make the Bedrock port reachable

For this configuration, **19132 needs both TCP and UDP**. With [NetherNet and built-in signaling](https://geysermc.org/wiki/geyser/setup/), the client uses TCP to find the server and UDP to play. Older UDP-only instructions can leave you with a healthy server that Bedrock players can’t find.

|Listener|Example port|Purpose|
|---|---|---|
|Paper|25565 TCP|Existing Java connections|
|Geyser|19132 TCP|Bedrock signaling|
|Geyser|19132 UDP|Bedrock gameplay|

Choose the steps that match where you host the server.

- **Home network** — Test locally first using the server’s LAN IPv4 address. For friends outside your home, reserve that address on your router and forward TCP and UDP 19132 to it. Allow both protocols through the server firewall. If your ISP uses carrier-grade NAT, router forwarding alone may be insufficient.
- **VPS** — Allow both protocols on 19132 in the provider firewall and the operating system firewall. Leave the existing Java rule in place.
- **Game hosting panel** — Follow the provider-specific setup tab. Suppose the host assigns `25642` for Bedrock. Confirm the allocation supports both protocols for built-in signaling, set `bedrock.port` to `25642`, restart, and tell players to enter `25642`. If the host offers UDP only, ask which signaling option it supports.

Keep the Bedrock port separate from the Java listener, voice chat, Query and web maps. If you play only on your local network, you can skip internet port forwarding.

## 5. Join from Bedrock and confirm crossplay

On Minecraft for Windows or mobile, sign in with a Bedrock account that can play multiplayer. Open **Play → Servers → Add Server**. Enter your own server details in place of these examples.

|Field|Example|
|---|---|
|Server name|Friday Survival|
|Server address|`play.example.com`|
|Port|`19132`|

Enter just the hostname or IP in the address field. If your Java players use a custom DNS arrangement, first confirm that the hostname itself resolves to the Geyser host. For consoles without an Add Server option, use [Geyser’s console guide](https://geysermc.org/wiki/geyser/using-geyser-with-consoles/).

**Seeing a first-use trust prompt?** Geyser’s built-in signaling uses HTTP by default. Confirm the destination with the server owner before trusting it. For a public server, follow the [NetherNet HTTPS guide](https://geysermc.org/wiki/geyser/nethernet-https/) to set up a certificate for the hostname players use.

If your server already uses an allowlist, keep it on. For a player whose Bedrock gamertag is `RiverFox`, run this in the server console.

```text
fwhitelist add RiverFox
```

Replace the example with the real gamertag. [Floodgate’s allowlist command](https://geysermc.org/wiki/floodgate/features/) accepts the name without the configured username prefix.

Now join from Java using your usual address. Have the Bedrock player join too. Run these [Geyser commands](https://geysermc.org/wiki/geyser/commands/) in the server console.

```text
geyser version
geyser list
```

The first command reports the installed build. The second should show the connected Bedrock player. Java players connect directly, so their absence from that list is expected.

For an end-to-end check, meet at the same coordinates in the same dimension. Have one player place a block and the other remove it. If you’re hosting for friends outside your home, repeat the Bedrock join over mobile data with Wi-Fi turned off. That last test checks the public route your LAN test skipped.

## Troubleshoot by what the player can see

|Symptom|First check|
|---|---|
|Java works, but Bedrock cannot find the server|Verify the Bedrock port, hostname and TCP signaling rule. A successful Java connection only tests the Java listener.|
|Bedrock shows the server but times out when joining|Check the UDP rule and forwarding destination. Confirm a voice plugin or Query isn’t using that port.|
|Bedrock asks for a separate Java account|Confirm Floodgate loaded, then recheck `auth-type: floodgate` in Geyser’s generated config and restart Paper.|
|The game reports an outdated client or server|Compare the installed Geyser build, Bedrock version and accepted Java protocol against the live compatibility table.|
|The player is rejected by the allowlist|Check the exact gamertag with `fwhitelist` and confirm that you’re editing the right server.|
|Players can join locally but friends cannot|Check the provider firewall, router destination and whether your connection has a reachable public address.|

Once both players can change the same block, save a copy of the working configuration and note the two plugin builds. After a Bedrock update, check compatibility and repeat the join test before changing a firewall rule that already worked.
