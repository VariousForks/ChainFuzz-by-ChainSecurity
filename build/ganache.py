#!/usr/bin/python3

import json
import os
import subprocess
import sys

print(sys.argv)
if len(sys.argv) < 2:
    print("you must provide accounts file")
    exit(1)

# read the accounts (key, balance) and start ganache-cli with those accounts
args = ["ganache-cli", "--allowUnlimitedContractSize", "--gasLimit", "0xfffffffffff"]
with open(sys.argv[1]) as f:
    data = json.load(f)
    for account in data['accounts']:
        args.append("--account=0x{},{}".format(account['key'], account['amount']))

with open(os.devnull, 'w') as devnull:
    process = subprocess.call(args, stdout=devnull)
