#!/bin/bash
# NOTEPROOF-FILE
# module:   docs/ops
# owner:    burak           second: arda
# story:    S2, S7
# contract: 02#5.5 günlük iş, 02#8 NOTEPROOF_RPC_*
# depends:  anchor.daily, register.sync_proofs
# status:   wip
#
# Günlük timestamp işinin zamanlayıcı betiği (BRK-7). Her gün 23:00'te çalışır:
#   macOS: launchd (bash docs/ops/install-daily-macos.sh ile kurulur; uykuda kaçan işi uyanınca çalıştırır)
#   Linux: cron   0 23 * * * /bin/bash <repo>/docs/ops/noteproof-daily.sh
# Kurulum, günlükler ve hata durumları: docs/ops/daily.md
#
# Sırasıyla:
#   1. RPC bilgilerini yükler: önce repo kökündeki .env (02 bölüm 8), yoksa bitcoin.conf'un [signet] bölümü.
#      Şifre hiçbir yere yazdırılmaz.
#   2. Signet node'u kapalıysa başlatır ve zincirin güncel olmasını bekler (en çok NODE_WAIT_SECONDS).
#   3. python -m anchor.daily: kuyruk boşsa hiçbir şey göndermez; yarıda kalan batch varsa önce onu bitirir.
#   4. python -m register.sync_proofs: proof'ları grafiğe işler. Kayıt sunucusu açıksa depo kilitlidir ve bu adım
#      atlanır; sunucu proof'ları 5 dakikada bir kendisi eşitler (ARD-6).
# Çıkış kodu anchor.daily'ninkidir: 0 tamam, 1 node ya da cüzdan sorunu, 2 ayar eksik. 3: aynı anda ikinci çalışma.

set -u

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
PYTHON="${REPO}/.venv/bin/python"
NODE_WAIT_SECONDS=1200   # node yeni başladıysa signet'i yakalaması birkaç dakika sürer (signet: ~10 dk'da bir blok)

case "$(uname)" in
  Darwin) LOG_DIR="${HOME}/Library/Logs/noteproof"; BITCOIN_CONF="${HOME}/Library/Application Support/Bitcoin/bitcoin.conf" ;;
  *)      LOG_DIR="${HOME}/.local/state/noteproof"; BITCOIN_CONF="${HOME}/.bitcoin/bitcoin.conf" ;;
esac
mkdir -p "$LOG_DIR"
# cron'un çıktısı kaybolmasın: her şey günlük dosyasına eklenir. Günlüğe not içeriği değil, hash ve txid yazılır.
exec >>"${LOG_DIR}/daily.log" 2>&1

# cron'un PATH'i çok kısadır; bitcoind ve bitcoin-cli Homebrew'da (macOS) ya da /usr/local/bin'de (Linux).
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"

log() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') $*"; }

# Aynı anda iki çalışma olmasın (ör. elle başlatılan iş sürerken cron'un tetiklemesi): ikisi aynı kuyruğu işlerdi.
LOCK="${LOG_DIR}/daily.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  if [ -f "${LOCK}/pid" ] && kill -0 "$(cat "${LOCK}/pid")" 2>/dev/null; then
    log "Başka bir günlük iş hâlâ çalışıyor (pid $(cat "${LOCK}/pid")); bu çalışma atlandı."
    exit 3
  fi
  log "Eski kilit bulundu (önceki çalışma yarıda kesilmiş); kaldırılıyor."
  rm -rf "$LOCK" && mkdir "$LOCK"
fi
echo $$ >"${LOCK}/pid"
trap 'rm -rf "$LOCK"' EXIT

log "=== Günlük iş başladı (${REPO})"
cd "$REPO" || exit 2

if [ ! -x "$PYTHON" ]; then
  log "HATA: ${PYTHON} yok. Kurulum: docs/rules/06_KURULUM.md (python3.12 -m venv .venv)."
  exit 2
fi

# --- 1. RPC bilgileri -----------------------------------------------------------------------------------
if [ -f "${REPO}/.env" ]; then
  set -a; . "${REPO}/.env"; set +a
fi
if [ -z "${NOTEPROOF_RPC_USER:-}" ] || [ -z "${NOTEPROOF_RPC_PASSWORD:-}" ]; then
  if [ ! -f "$BITCOIN_CONF" ]; then
    log "HATA: RPC bilgileri yok: ne .env'de NOTEPROOF_RPC_USER/PASSWORD var ne de ${BITCOIN_CONF} bulundu."
    exit 2
  fi
  # [signet] bölümündeki değerler; bölüm dışındakiler genel ayardır ve onlar da geçerlidir.
  conf_value() {
    awk -F= -v key="$1" '
      /^\[/ { section = $0; next }
      $1 == key && (section == "" || section == "[signet]") { value = substr($0, index($0, "=") + 1) }
      END { print value }' "$BITCOIN_CONF"
  }
  NOTEPROOF_RPC_USER="$(conf_value rpcuser)"
  NOTEPROOF_RPC_PASSWORD="$(conf_value rpcpassword)"
  port="$(conf_value rpcport)"
  export NOTEPROOF_RPC_USER NOTEPROOF_RPC_PASSWORD
  export NOTEPROOF_RPC_URL="${NOTEPROOF_RPC_URL:-http://127.0.0.1:${port:-38332}}"
fi
export NOTEPROOF_RPC_WALLET="${NOTEPROOF_RPC_WALLET:-noteproof}"

# --- 2. Node açık ve güncel mi? -------------------------------------------------------------------------
node_ready() {
  # initialblockdownload false, blocks = headers ve son blok en çok 2 saatlik. Son koşul gerekli: node yeni
  # açıldığında eşlerden yeni başlık gelmeden blocks = headers görünür, oysa zincir saatlerce geride olabilir.
  # (signet'te ~10 dakikada bir blok çıkar; 2 saat bloksuz pratikte olmaz.)
  bitcoin-cli -signet getblockchaininfo 2>/dev/null | "$PYTHON" -c '
import json, sys, time
try:
    info = json.load(sys.stdin)
except ValueError:
    sys.exit(1)
synced = not info["initialblockdownload"] and info["blocks"] == info["headers"] > 0
sys.exit(0 if synced and time.time() - info["time"] < 2 * 3600 else 1)'
}

if ! bitcoin-cli -signet getblockchaininfo >/dev/null 2>&1; then
  log "Node kapalı; başlatılıyor: bitcoind -signet -daemon"
  bitcoind -signet -daemon || { log "HATA: bitcoind başlatılamadı."; exit 1; }
fi
waited=0
until node_ready; do
  if [ "$waited" -ge "$NODE_WAIT_SECONDS" ]; then
    log "HATA: node ${NODE_WAIT_SECONDS} saniyede güncellenmedi; iş yapılmadı. Kuyruk duruyor, yarın devam eder."
    exit 1
  fi
  sleep 15
  waited=$((waited + 15))
done
log "Node hazır: $(bitcoin-cli -signet getblockcount) blok (${waited} sn beklendi)"

# --- 3. Günlük iş ---------------------------------------------------------------------------------------
"$PYTHON" -m anchor.daily
status=$?
log "anchor.daily çıkış kodu: ${status}"

# --- 4. Proof eşitleme (ARD-6) --------------------------------------------------------------------------
if [ "$status" -eq 0 ]; then
  "$PYTHON" -m register.sync_proofs
  sync=$?
  case "$sync" in
    0) log "sync_proofs: tamam" ;;
    1) log "sync_proofs: bazı proof'lar atlandı (yukarıda nedenleri var; kayıt servisinden gelmeyen notlar atlanır)" ;;
    2) log "sync_proofs: depo kilitli, kayıt sunucusu açık; proof'ları sunucu en geç 5 dakikada eşitler" ;;
    *) log "sync_proofs: beklenmeyen çıkış kodu ${sync}" ;;
  esac
fi

log "=== Günlük iş bitti (çıkış ${status})"
exit "$status"
