#!/usr/bin/env bash
set -euo pipefail
OUTDIR=${1:-outputs}
mkdir -p "$OUTDIR"

{
  echo "# System"
  date -Iseconds
  uname -a
  [ -f /etc/os-release ] && cat /etc/os-release
  echo

  echo "# Network"
  ip addr || true
  ip route || true
  ss -ltpn || true
  echo

  echo "# Firewall"
  (ufw status || true)
  (iptables -S || true)
  echo

  echo "# Packages (top 50)"
  (dpkg -l 2>/dev/null | head -n 50) || true
  (rpm -qa 2>/dev/null | head -n 50) || true
} > "$OUTDIR/env_overview.txt"

echo "Done. See $OUTDIR/env_overview.txt"
