#!/usr/bin/env python3
"""Generate an unsigned CEOL Remote shortcut locally; never contact the network."""
import ipaddress
import pathlib
import plistlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
PRIVATE = tuple(ipaddress.ip_network(n) for n in ('10.0.0.0/8','172.16.0.0/12','192.168.0.0/16'))

def configure(address):
    ip = ipaddress.IPv4Address(address.strip())
    if not any(ip in n for n in PRIVATE):
        raise ValueError('Enter a private IPv4 address (RFC 1918).')
    data = plistlib.loads((ROOT / 'CEOL_Remote.template.plist').read_bytes())
    count = 0
    for action in data['WFWorkflowActions']:
        params = action['WFWorkflowActionParameters']
        if 'WFURL' in params:
            u = urllib.parse.urlsplit(params['WFURL'])
            if u.scheme != 'http' or u.netloc != 'denon.invalid' or not u.path.startswith('/goform/'):
                raise ValueError('Unexpected URL in template.')
            params['WFURL'] = urllib.parse.urlunsplit((u.scheme, str(ip), u.path, u.query, u.fragment))
            count += 1
    if count != 78:
        raise ValueError('Unexpected number of HTTP actions.')
    return plistlib.dumps(data, fmt=plistlib.FMT_BINARY, sort_keys=False)

if __name__ == '__main__':
    try:
        result = configure(input('Denon local IPv4 / Adresse IPv4 locale du Denon : '))
        folder = ROOT / 'local'
        folder.mkdir(exist_ok=True)
        with (folder / 'CEOL_Remote_unsigned.shortcut').open('xb') as f:
            f.write(result)
        print('Created: local/CEOL_Remote_unsigned.shortcut (do not publish)')
    except (ValueError, OSError) as exc:
        raise SystemExit(f'Configuration failed: {exc}')
