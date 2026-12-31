> **Historical source archive — unverified.** This PVE SSH bootstrap section was transferred from the HIS baseline at commit `d09b508d008186875dc85a2ee4925cf6f0a843cb`. It has not been validated for current PVE, access, or network conditions. It is retained for future HIA Ansible recovery design only; do not use it as current operational guidance.

## Enable SSH on a fresh PVE install

The authorized recovery operator signs in as `root` at the physical console of the verified standalone replacement PVE 9.2 host, using the password set during installation. The bootstrap creates or verifies `jared`, `fran`, and `ai` later, at `REBUILD`. Confirm the original PVE and Rotom cannot return with conflicting identities and limit SSH reachability to the trusted management network. Record the previous unit state before changing it. The procedure brings up the installed SSH daemon using the existing configuration. Restore keys and test client access separately at the [bootstrap SSH checkpoint](PVE-Recovery-Online-and-USB-Methods.md#verify-recovery-ssh).

**Read-only**

```bash
systemctl status ssh.service ssh.socket --no-pager
systemctl is-enabled ssh.service
systemctl is-enabled ssh.socket
ss -ltnp '( sport = :22 )'
```

Stop on a missing, masked, or failed service unit, active or enabled `ssh.socket`, or an unexpected listener. Use `journalctl -u ssh.service -b --no-pager` and inspect locally. Resolve a missing package using the reviewed fresh PVE installation path. Keep the current authentication directives, key files, and firewall policy intact. If the preflight passes and `ssh.service` is already active and enabled, go straight to verification. Otherwise start and enable the installed service.

**PVE — authorized operator**

```bash
systemctl enable --now ssh.service
```

**Read-only**

```bash
systemctl is-active ssh.service
systemctl is-enabled ssh.service
/usr/sbin/sshd -t
ss -ltnp '( sport = :22 )'
```

Expect `active`, `enabled`, a clean daemon configuration check, and an SSH listener reachable only as intended by the management network policy. A listener check alone does not establish client authentication or firewall reachability. Keep the console open for recovery. On failure, stop before restoring accounts or host keys. If reverting this procedure, disable the service only if this procedure enabled it and stop it only if this procedure started it. Check the unit and listener against their recorded initial state and record the result. Review this procedure when the PVE version, SSH unit layout, management network, or bootstrap identity checks change. [Debian OpenSSH server files](https://packages.debian.org/trixie/amd64/openssh-server/filelist) · [sshd configuration check](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html) · [systemctl options](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html).

