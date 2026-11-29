# timeout: 9000
# With transparent huge pages OFF (now forced by start_server): fresh capacity for the rerun, then the 90%-load
# tracer slowdown test (no tracer / 25 ms / 10 ms), same sessions and seed. Also checks the tracer sees pages again.
set -u
cd /mnt/gapsound/v2
source serve.sh
RUN=/mnt/gapsound/results/main; P=$RUN/perturb; mkdir -p $RUN/logs $P
cp -n /mnt/gapsound/results/v2-main/workload.json /mnt/gapsound/results/v2-main/pregen.json $RUN/   # (source run since deleted; the copies live in results/main)
export VLLM_CPU_KVCACHE_SPACE=2
if [ ! -s $RUN/capacity.json ]; then
  start_server $RUN/logs/srv-calibrate.log --enable-prefix-caching || exit 1
  cat /sys/kernel/mm/transparent_hugepage/enabled
  taskset -c $CLIENT_CPUS python calibrate.py $RUN/pregen.json 200 $RUN/capacity.json || { stop_server; exit 1; }
  stop_server
fi
CAP=$(python -c "import json; print(json.load(open('$RUN/capacity.json'))['throughput_rps'])")
MT=$(python -c "import json; w=json.load(open('$RUN/pregen.json'))['sessions']; print(sum(len(s['replies']) for s in w)/len(w))")
N=$(python -c "import math; print(min(400, math.ceil(0.9*$CAP*600/$MT)))")
echo "capacity $CAP req/s (THP off; was 0.469 with THP on) -> 90% load, $N sessions"
for MODE in none 25 10; do
  [ -s $P/replay-$MODE.json ] && continue
  start_server $P/srv-$MODE.log --enable-prefix-caching || exit 1
  if [ $MODE != none ]; then
    rm -f /tmp/gs_stop
    taskset -c $TRACER_CPU python slicer.py $SRV_PID $MODE $P/trace-$MODE.npz /tmp/gs_stop > $P/slicer-$MODE.log 2>&1 & TP=$!
    sleep 5
    kill -0 $TP 2>/dev/null || { echo TRACER_FAILED; cat $P/slicer-$MODE.log; stop_server; exit 1; }
    grep "idle check" $P/slicer-$MODE.log
  fi
  taskset -c $CLIENT_CPUS python replay.py $RUN/pregen.json shared 0.9 $CAP $P/replay-$MODE.json 0 24 $N
  if [ $MODE != none ]; then
    touch /tmp/gs_stop; wait $TP; tail -1 $P/slicer-$MODE.log
    python -c "
import numpy as np; d=np.load('$P/trace-$MODE.npz'); b=d['bits']; s=np.linspace(0,len(b)-1,400).astype(int)
n=np.unpackbits(b[s],axis=1).sum(1); print('$MODE ms: monitored pages/slice mean', int(n.mean()), 'median', int(np.median(n)), 'of', d['mon'].size, '(working tracer: hundreds, not ~all)')"
  fi
  stop_server
done
python perturb_compare.py $P/replay-none.json $P/replay-25.json $P/replay-10.json
