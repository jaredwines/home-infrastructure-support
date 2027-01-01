# Rotom Architecture Diagram

> **RS source provenance:** Source `architecture/Rotom-Architecture-Diagram.md` at RS commit `2b8d4d4`. Owner acceptance on 2026-12-30 adopted this document for routine HIS guidance; RS remains retained as unverified historical context, not current recovery or rollback guidance. This copy does not establish a newer live-state check.

Rotom is the Debian application VM running on the Proxmox host `pve`. Its applications use both VM-local storage and a separate UniFi NAS. These diagrams combine dated evidence through 2026-12-08 with later documented changes, including the Jared Wines route recorded on 2026-12-13; they are an orientation, not an operational procedure or a new live audit. The [server inventory](../devices/README.md) and numbered runbooks own current facts and procedures.

## 1. Systems and services

The host runs Rotom as VM 100. Docker Compose organizes its applications into five service domains. The NAS is a separate system on the LAN.

```mermaid
flowchart TB
    PVE["Proxmox VE host · pve<br/>192.168.1.68"]
    ROTOM["Rotom · Debian VM 100<br/>192.168.1.69"]
    NAS["UniFi NAS<br/>192.168.1.70"]
    PVE -->|"hosts"| ROTOM
    ROTOM -->|"NFS storage"| NAS
    PVE -->|"backup destinations"| NAS
    ROTOM --> PLATFORM["Platform<br/>Caddy, Homepage, Glances,<br/>Arcane, DDNS, Infisical, Rotom Support,<br/>Command Center, Seafile, Sambee"]
    ROTOM --> LIBRARIES["Libraries<br/>Jellyfin, Radarr, Sonarr, Prowlarr,<br/>qBittorrentVPN, RomM, Paperless,<br/>Seerr, Audiobookshelf"]
    ROTOM --> WEBSITES["Hosted Websites<br/>Aloha Millworks, Jared Wines"]
    ROTOM --> GAMES["Game Servers<br/>Palworld · Jared and Fran"]
    ROTOM --> SMART["Smart Home<br/>Home Assistant, Homebridge"]
```

## 2. How requests reach services

DNS answers a name lookup; it does not carry the application request. The solid arrows show request paths, while dotted arrows show DNS lookups or updates.

```mermaid
flowchart LR
    LAN["LAN users and devices"]
    PUBLIC["Internet users"]
    DNS["Cloudflare DNS"]
    LOCALDNS["LAN DNS"]
    GATEWAY["UniFi gateway"]
    CADDY["Caddy HTTPS proxy<br/>on Rotom"]
    UI["CaddyUI<br/>loopback administration"]
    WEB["Web applications<br/>and hosted websites"]
    SUPPORT["Public Rotom Support<br/>loopback upstream"]
    PVE["Public PVE UI<br/>HTTPS upstream"]
    DIRECT["Selected direct LAN listeners<br/>and Palworld UDP ports"]
    DDNS["Cloudflare DDNS<br/>on Rotom"]
    PUBLIC -. "DNS lookup" .-> DNS
    LAN -. "DNS lookup" .-> LOCALDNS
    DDNS -. "updates DNS" .-> DNS
    PUBLIC -->|"where forwarding allows"| GATEWAY
    GATEWAY -->|"web requests"| CADDY
    LAN -->|"web requests"| CADDY
    LAN -->|"direct access"| DIRECT
    UI -. "manages routes" .-> CADDY
    CADDY -->|"hostname routes"| WEB
    CADDY -->|"public route"| SUPPORT
    CADDY -->|"public route"| PVE
```

A DNS answer or proxy route alone does not establish public access: gateway forwarding, Caddy routes, and application controls also matter. Some LAN services have direct listeners; Palworld uses UDP rather than an HTTP proxy. See [network and domains](../runbooks/networking.md) for exact routes and boundaries.

## 3. Data and protection

Each arrow describes a different protection path. The NAS holds both application data and backup destinations; these are separate roles.

```mermaid
flowchart LR
    LOCAL["Rotom VM-local data<br/>including /srv/rotom"]
    LIB["NAS Libraries data<br/>including Paperless and audiobooks"]
    CLOUD["NAS Cloud data<br/>Seafile library payload"]
    PVEHOST["PVE host configuration<br/>and recovery material"]
    RESTIC["Rotom Restic Backup<br/>selected guest-local data"]
    VM["Rotom VM Backup<br/>PVE VZDump · VM 100"]
    PVER["PVE Restic Backup"]
    SNAP["NAS snapshots"]
    RREPO["NAS: Rotom Restic repository"]
    VREPO["NAS: VM backup archives"]
    PREPO["NAS: PVE Restic repository"]
    LOCAL --> RESTIC --> RREPO
    LOCAL -->|"VM disk"| VM --> VREPO
    PVEHOST --> PVER --> PREPO
    LIB --> SNAP
    CLOUD -. "daily point and small-file restore verified" .-> SNAP
```

- **Rotom Restic** protects selected guest-local paths; it excludes `/mnt` and does not back up the external Libraries or Cloud data.
- **Rotom VM Backup** protects the VM disk, not the contents of external NFS mounts.
- **NAS snapshots** are the NAS-side protection path for Libraries and Cloud data. December 8 Cloud and Libraries recovery points were identified; a small Cloud file was copied and hash-matched, while the Libraries point contained a nonempty Paperless file and the audiobook directory. Full payload recovery and compatibility with VM-local databases remain untested; confirm incident-specific coverage before relying on it.
- **PVE Restic** protects selected PVE host configuration and recovery material separately from the Rotom VM.

The former empty Game Servers, Smart Home, and Hosted Websites NAS service-boundary mounts were retired on 2026-10-20; their application state remains VM-local. Jared's December 8 UniFi Drive screenshots established current Cloud and Libraries daily schedules and 128-snapshot count limits; no full control-plane export was captured. See [backup and restore](../runbooks/backup-and-restore.md), [NAS and storage](../devices/nas/runbooks/storage-and-mounts.md), and the detailed [architecture system overview](Rotom-Architecture-System.md).
