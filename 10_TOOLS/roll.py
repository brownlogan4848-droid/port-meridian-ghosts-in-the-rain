#!/usr/bin/env python3
"""Verifiable 3d6 helper; usage: python 10_TOOLS/roll.py 3d6 2 2 -1"""
import secrets,sys
if len(sys.argv)<2 or sys.argv[1]!='3d6':
 print('Usage: python 10_TOOLS/roll.py 3d6 [attribute=0] [skill=0] [modifier=0]');raise SystemExit(2)
nums=[secrets.randbelow(6)+1 for _ in range(3)]
attr=int(sys.argv[2]) if len(sys.argv)>2 else 0
skill=int(sys.argv[3]) if len(sys.argv)>3 else 0
mod=int(sys.argv[4]) if len(sys.argv)>4 else 0
print(f'3d6 {nums} = {sum(nums)}; attribute {attr:+d}, skill {skill:+d}, modifier {mod:+d} => TOTAL {sum(nums)+attr+skill+mod}')
