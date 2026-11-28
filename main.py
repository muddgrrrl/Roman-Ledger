import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description='Convert decimal integers from 1 through 3999 to standard Roman numerals, one per line.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    symbols = [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
    for line in data.splitlines():
        if not line.strip():
            continue
        value = int(line)
        if not 1 <= value <= 3999:
            raise ValueError('Expected an integer between 1 and 3999')
        result = []
        for unit, symbol in symbols:
            count, value = divmod(value, unit)
            result.append(symbol * count)
        print(''.join(result))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
