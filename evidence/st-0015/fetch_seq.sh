#!/bin/bash
set -u
WORK=/var/folders/1y/6fl87z5s1cdg4y564gbxsp2h0000gp/T/opencode/st0015-work
source "$WORK/ch_env.sh"
D="$WORK/data"; mkdir -p "$D"
URL="http://127.0.0.1:18125/?enable_http_compression=1"
Q() { curl -s -H "Accept-Encoding: gzip" -u "$CLICKHOUSE_USER:$CLICKHOUSE_PASSWORD" "$URL" --data-binary "$1" "${@:2}"; }
MB="(ts_code LIKE '60%.SH' OR ts_code LIKE '00%.SZ')"
echo "STARTSEQ $(date)"
for blk in "2015-09-01:2019-12-31:2015-2019" "2020-01-01:2024-12-31:2020-2024" "2025-01-01:2026-12-03:2025-2026"; do
  s="${blk%%:*}"; rest="${blk#*:}"; e="${rest%%:*}"; tag="${rest##*:}"
  if [ -s "$D/factor-$tag.csv.gz" ]; then echo "skip factor-$tag"; continue; fi
  echo "fetch factor-$tag $(date)"
  Q "SELECT ts_code,trade_date,open,high,low,close,pre_close,vol,amount,adj_factor FROM stk_factor_pro WHERE $MB AND trade_date BETWEEN '$s' AND '$e' FORMAT CSVWithNames" -o "$D/factor-$tag.csv.gz"
  echo "done factor-$tag rows=$(gzip -dc "$D/factor-$tag.csv.gz" | wc -l) $(date)"
done
for blk in "2015-09-01:2019-12-31:2015-2019" "2020-01-01:2024-12-31:2020-2024" "2025-01-01:2026-12-03:2025-2026"; do
  s="${blk%%:*}"; rest="${blk#*:}"; e="${rest%%:*}"; tag="${rest##*:}"
  if [ -s "$D/limit-$tag.csv.gz" ]; then echo "skip limit-$tag"; continue; fi
  echo "fetch limit-$tag $(date)"
  Q "SELECT ts_code,trade_date,up_limit,down_limit FROM stk_limit WHERE $MB AND trade_date BETWEEN '$s' AND '$e' FORMAT CSVWithNames" -o "$D/limit-$tag.csv.gz"
  echo "done limit-$tag rows=$(gzip -dc "$D/limit-$tag.csv.gz" | wc -l) $(date)"
done
Q "SELECT DISTINCT ts_code,trade_date FROM stk_st_daily WHERE $MB AND trade_date BETWEEN '2015-09-01' AND '2026-12-03' FORMAT CSVWithNames" -o "$D/st.csv.gz"
echo "done st $(gzip -dc "$D/st.csv.gz" | wc -l) $(date)"
Q "SELECT DISTINCT ts_code,trade_date,suspend_type FROM stk_suspend WHERE $MB AND trade_date BETWEEN '2015-09-01' AND '2026-12-03' FORMAT CSVWithNames" -o "$D/suspend.csv.gz"
echo "done suspend $(gzip -dc "$D/suspend.csv.gz" | wc -l) $(date)"
Q "SELECT ts_code,list_date,name FROM stk_info WHERE $MB FORMAT CSVWithNames" -o "$D/info.csv.gz"
echo "done info $(gzip -dc "$D/info.csv.gz" | wc -l) $(date)"
Q "SELECT cal_date,pretrade_date FROM trade_calendar WHERE exchange='SSE' AND is_open=1 AND cal_date BETWEEN '20150901' AND '20261203' ORDER BY cal_date FORMAT CSVWithNames" -o "$D/calendar.csv.gz"
echo "done calendar $(gzip -dc "$D/calendar.csv.gz" | wc -l) $(date)"
echo "ALLDONESEQ $(date)"
