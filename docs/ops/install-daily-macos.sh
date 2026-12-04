#!/bin/bash
# NOTEPROOF-FILE
# module:   docs/ops
# owner:    burak           second: arda
# story:    S2
# contract: -
# depends:  docs/ops/noteproof-daily.sh
# status:   stable
#
# Günlük timestamp işini macOS'te launchd ile zamanlar (BRK-7). Kılavuz: docs/ops/daily.md bölüm 2.
#
# Neden cron değil: cron, Mac 23:00'te uykudaysa o geceki işi hiç çalıştırmaz (2 ve 3 Aralık geceleri böyle oldu).
# launchd'nin takvimli işi ise uyku yüzünden kaçırılırsa Mac uyanınca bir kez çalışır; not kuyrukta beklemez.
#
#   bash docs/ops/install-daily-macos.sh              # kurar (ya da yeniden kurar); varsa eski cron satırını kaldırır
#   bash docs/ops/install-daily-macos.sh --uninstall  # kaldırır
#
# Şifre istemez, sudo gerekmez: iş kullanıcının kendi LaunchAgent'ı olarak çalışır.

set -eu

LABEL="noteproof.daily"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
SCRIPT="${REPO}/docs/ops/noteproof-daily.sh"
PLIST="${HOME}/Library/LaunchAgents/${LABEL}.plist"
DOMAIN="gui/$(id -u)"

if [ "$(uname)" != "Darwin" ]; then
  echo "Bu betik yalnızca macOS içindir. Linux'ta cron kullanılır: docs/ops/daily.md bölüm 2."
  exit 2
fi

# Varsa eski cron satırını kaldır: iki zamanlayıcı aynı gece iki kez çalıştırmasın (betiğin kilidi ikinciyi
# zaten 3 ile durdurur, ama günlükte kafa karıştırır).
remove_cron_line() {
  if crontab -l 2>/dev/null | grep -q "noteproof-daily.sh"; then
    crontab -l 2>/dev/null | grep -v "noteproof-daily.sh" | grep -v "^# NoteProof günlük timestamp" | crontab -
    echo "Eski cron satırı kaldırıldı."
  fi
}

if [ "${1:-}" = "--uninstall" ]; then
  launchctl bootout "${DOMAIN}/${LABEL}" 2>/dev/null || true
  rm -f "$PLIST"
  echo "Günlük iş kaldırıldı (${LABEL})."
  exit 0
fi

if [ ! -f "$SCRIPT" ]; then
  echo "HATA: ${SCRIPT} bulunamadı."
  exit 2
fi

mkdir -p "$(dirname "$PLIST")" "${HOME}/Library/Logs/noteproof"
# caffeinate -i: iş sürerken (node'un yetişmesi ve onay beklemesi dakikalar sürer) Mac boşta kaldığı için uyumasın.
# Kapak kapalıyken pilde uykuyu durduramaz; bu yüzden kılavuzdaki "fişte ve kapak açık" kuralı geçerliliğini korur.
cat >"$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>${LABEL}</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/caffeinate</string>
    <string>-i</string>
    <string>/bin/bash</string>
    <string>${SCRIPT}</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key>
    <integer>23</integer>
    <key>Minute</key>
    <integer>0</integer>
  </dict>
  <key>RunAtLoad</key>
  <false/>
  <key>StandardOutPath</key>
  <string>${HOME}/Library/Logs/noteproof/launchd.log</string>
  <key>StandardErrorPath</key>
  <string>${HOME}/Library/Logs/noteproof/launchd.log</string>
</dict>
</plist>
EOF
plutil -lint "$PLIST" >/dev/null

launchctl bootout "${DOMAIN}/${LABEL}" 2>/dev/null || true
launchctl bootstrap "$DOMAIN" "$PLIST"
remove_cron_line

echo "Günlük iş kuruldu: ${LABEL}, her gün 23:00 (Mac uykudaysa uyanınca)."
echo "Kontrol:      launchctl print ${DOMAIN}/${LABEL} | grep -E 'state|runs|last exit'"
echo "Şimdi çalıştır: launchctl kickstart ${DOMAIN}/${LABEL}"
echo "Günlük:       tail -30 ~/Library/Logs/noteproof/daily.log"
