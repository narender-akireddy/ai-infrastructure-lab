import argparse
import csv
import json
import math
import subprocess
import sys

FIELDS = 'index,uuid,name,temperature.gpu,memory.used,memory.total,utilization.gpu'

def inspect(raw, temperature=85, memory=90):
    devices = []
    seen = set()
    for row in csv.reader(raw.splitlines(), skipinitialspace=True):
        if not row: continue
        if len(row) != 7: raise ValueError('expected seven CSV fields')
        index, uuid, name, *values = [x.strip() for x in row]
        if not uuid or uuid in seen: raise ValueError('missing or duplicate UUID')
        seen.add(uuid)
        temp, used, total, util = map(float, values)
        if not all(map(math.isfinite, (temp, used, total, util))) or not (0 <= temp <= 150 and 0 <= used <= total and total > 0 and 0 <= util <= 100):
            raise ValueError('invalid telemetry')
        pct = 100 * (used / total)
        alerts = []
        if temp >= temperature: alerts.append('high_temperature')
        if pct >= memory: alerts.append('high_memory')
        devices.append(dict(index=int(index), uuid=uuid, name=name, temperature_c=temp, memory_used_mib=used, memory_total_mib=total, memory_percent=pct, utilization_percent=util, alerts=alerts))
    if not devices: raise ValueError('no GPU telemetry')
    return devices

def main(argv=None):
    p = argparse.ArgumentParser(description='Read-only GPU health snapshot')
    p.add_argument('--file', type=argparse.FileType('r'))
    p.add_argument('--temperature', type=float, default=85)
    p.add_argument('--memory', type=float, default=90)
    a = p.parse_args(argv)
    if not (0 < a.temperature <= 150 and 0 < a.memory <= 100): p.error('invalid threshold')
    try:
        if a.file:
            with a.file: raw = a.file.read()
        else:
            raw = subprocess.run(['nvidia-smi', '--query-gpu='+FIELDS, '--format=csv,noheader,nounits'], capture_output=True, text=True, check=True, timeout=10).stdout
        devices = inspect(raw, a.temperature, a.memory)
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        print(json.dumps({'error':str(e)}), file=sys.stderr)
        return 2
    print(json.dumps({'devices':devices}, indent=2))
    return int(any(d['alerts'] for d in devices))

if __name__ == '__main__': sys.exit(main())
