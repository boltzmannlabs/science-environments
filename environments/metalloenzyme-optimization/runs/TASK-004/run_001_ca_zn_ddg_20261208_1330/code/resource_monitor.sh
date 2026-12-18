#!/bin/bash
# TASK-004 resource monitor: logs CPU%, GPU util, GPU VRAM, RAM, disk every POLL seconds.
# Writes CSV to logs/resources.csv. Does NOT pause/resume anything by itself.
RUNDIR="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$RUNDIR/logs/resources.csv"
POLL="${1:-30}"
echo "timestamp_s,cpu_pct,cpu_load1,mem_used_gb,mem_avail_gb,disk_free_gb,gpu_util_pct,gpu_mem_used_mib,gpu_mem_total_mib" > "$LOG"
while true; do
  TS=$(date +%s)
  read CPU LOAD1 <<< "$(top -bn1 | grep '%Cpu' | head -1 | awk -F'[:,]' '{gsub(/ /,"",$2); gsub(/ /,"",$4); print $2","$4}')"
  read MEMUSED MEMAVAIL <<< "$(free -g | awk '/^Mem:/{print $3","$7}')"
  DISKF=$(df -BG "$RUNDIR" | awk 'NR==2{gsub("G","",$4); print $4}')
  read GU GM GT <<< "$(nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv,noheader,nounits 2>/dev/null | awk -F', ' '{print $1","$2","$3}')"
  echo "$TS,${CPU:-NA},${LOAD1:-NA},${MEMUSED:-NA},${MEMAVAIL:-NA},${DISKF:-NA},${GU:-NA},${GM:-NA},${GT:-NA}" >> "$LOG"
  sleep "$POLL"
done