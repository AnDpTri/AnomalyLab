#!/usr/bin/env bash
# Tự xử lý sau khi kernel Kaggle xong: kéo điểm lên Drive (nếu chuỗi việc chưa kéo), chép về D:,
# rồi chạy toàn bộ thực nghiệm ngưỡng + sinh số liệu cho tổ hợp đó. Chỉ dùng CPU.
#     bash scripts/post_kaggle.sh fastflow:mvtec_ad2 efficient_ad:mvtec_ad2 efficient_ad:ksdd2 efficient_ad:visa
cd "$(dirname "$0")/.." || exit 1
K=.venv/Scripts/kaggle.exe; P=.venv/Scripts/python.exe
G="/g/My Drive/DATN"; LOG=logs_post_kaggle.txt
log() { echo "$(date +%H:%M) $*" | tee -a "$LOG"; }
count() { ls "$G/scores/$2/$1"/*_seed0.npz 2>/dev/null | grep -vc '\.tmp\.npz'; }

pending=("$@"); waited=()
while [ ${#pending[@]} -gt 0 ]; do
  next=()
  for job in "${pending[@]}"; do
    m=${job%%:*}; d=${job##*:}; slug="datn-${m//_/-}-${d//_/-}"
    s=$($K kernels status "annghong/$slug" 2>&1 | tail -1)
    case "$s" in
      *ERROR*|*CANCEL*) log "$job: kernel $s, bỏ qua"; continue;;
      *COMPLETE*) ;;
      *) next+=("$job"); continue;;
    esac
    exp=$(ls "$G/splits/$d"/*.json 2>/dev/null | wc -l); have=$(count "$m" "$d")
    if [ "$have" -lt "$exp" ]; then
      # chuỗi việc có thể đang kéo; chờ một vòng rồi mới tự kéo
      if [[ " ${waited[*]} " == *" $job "* ]]; then
        log "$job: tự kéo điểm ($have/$exp)"; $P scripts/kaggle_job.py pull --model "$m" --dataset "$d" >>"$LOG" 2>&1
        have=$(count "$m" "$d")
        if [ "$have" -lt "$exp" ]; then log "$job: kéo thiếu ($have/$exp), DỪNG tổ hợp này"; continue; fi
      else
        waited+=("$job"); next+=("$job"); continue
      fi
    fi
    log "$job: $have/$exp file điểm, chép về D: và chạy thực nghiệm"
    powershell.exe -NoProfile -Command "robocopy 'G:\\My Drive\\DATN\\scores\\$d\\$m' 'D:\\DATN_AnomalyDetection\\scores\\$d\\$m' /E /XF *.tmp.npz /NFL /NDL /NJH /NJS /NP | Out-Null; exit 0"
    $P scripts/detection_table.py --dataset "$d" >>"$LOG" 2>&1
    $P scripts/rerun_threshold_suite.py --dataset "$d" --model "$m" >>"$LOG" 2>&1 || log "$job: rerun_threshold_suite lỗi"
    $P scripts/report_numbers.py --dataset "$d" --model "$m" >>"$LOG" 2>&1 || log "$job: report_numbers lỗi"
    $P scripts/cross_model.py --dataset "$d" >>"$LOG" 2>&1 || log "$job: cross_model lỗi"
    $P scripts/eval_regions.py --scores "scores/$d/$m" >>"$LOG" 2>&1 || log "$job: eval_regions lỗi"
    log "$job: XONG"
  done
  pending=("${next[@]}")
  [ ${#pending[@]} -gt 0 ] && sleep 300
done
log "hết việc"
