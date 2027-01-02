import re, openpyxl
from openpyxl.utils import column_index_from_string as CI, get_column_letter as L

class Err(str):
    pass

ERRS = ('#REF!', '#N/A', '#VALUE!', '#DIV/0!', '#NAME?', '#NUM!', '#NULL!')

TOK = re.compile(r"""
  (?P<ws>\s+)
 |(?P<err>(?:(?:'(?:[^']|'')+'|[A-Za-z_\u0080-\uffff][A-Za-z0-9_.\u0080-\uffff]*)!)?\#(?:REF!|N/A|VALUE!|DIV/0!|NAME\?|NUM!|NULL!))
 |(?P<str>"(?:[^"]|"")*")
 |(?P<num>(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)
 |(?P<ref>(?:(?:'(?:[^']|'')+'|[A-Za-z_\u0080-\uffff][A-Za-z0-9_.\u0080-\uffff]*)!)?\$?[A-Za-z]{1,3}\$?\d+(?![A-Za-z0-9_(])|\[\d+\][^!]*!\$?[A-Z]+\$?\d+)
 |(?P<name>[A-Za-z_][A-Za-z0-9_.]*)
 |(?P<ext>\[\d+\])
 |(?P<op><=|>=|<>|[-+*/^&=<>(),:%!])
""", re.X)

def tokenize(f):
    out=[]; i=0
    while i < len(f):
        m = TOK.match(f, i)
        if not m:
            raise ValueError('tok fail at %r in %r' % (f[i:i+20], f))
        i = m.end()
        if m.lastgroup == 'ws': continue
        out.append((m.lastgroup, m.group()))
    return out

class Engine:
    def __init__(self, path):
        self.wf = openpyxl.load_workbook(path, data_only=False)
        self.wv = openpyxl.load_workbook(path, data_only=True)
        self.names = {s.lower(): s for s in self.wf.sheetnames}
        self.cache = {}
        self.stack = set()
        self.external_used = []
        self.failures = []

    def sheet(self, name):
        if name is None: return None
        n = name
        if n.startswith("'") and n.endswith("'"):
            n = n[1:-1].replace("''", "'")
        return self.names.get(n.lower(), n)

    def raw(self, sheet, col, row):
        return self.wf[sheet].cell(row, col).value

    def cell(self, sheet, col, row):
        key = (sheet, col, row)
        if key in self.cache: return self.cache[key]
        if key in self.stack:
            return Err('#CIRC!')
        f = self.raw(sheet, col, row)
        if isinstance(f, str) and f.startswith('='):
            self.stack.add(key)
            saved = (getattr(self, 'toks', None), getattr(self, 'pos', None), getattr(self, 'cur_sheet', None))
            try:
                v = self.eval_formula(f, sheet)
            except Exception as e:
                self.failures.append((sheet, L(col)+str(row), f[:120], repr(e)[:100]))
                v = self.wv[sheet].cell(row, col).value
            finally:
                self.stack.discard(key)
                self.toks, self.pos, self.cur_sheet = saved
        elif type(f).__name__ == 'ArrayFormula':
            v = self.wv[sheet].cell(row, col).value
        else:
            v = f
            if isinstance(v, str) and v in ERRS: v = Err(v)
        self.cache[key] = v
        return v

    # ---------- parser
    def eval_formula(self, f, sheet):
        self.toks = tokenize(f[1:])
        self.pos = 0
        self.cur_sheet = sheet
        v = self.scalar(self.p_cmp())
        if self.pos != len(self.toks):
            raise ValueError('trailing tokens %r' % (self.toks[self.pos:],))
        return v

    def peek(self):
        return self.toks[self.pos] if self.pos < len(self.toks) else (None, None)
    def take(self):
        t = self.toks[self.pos]; self.pos += 1; return t
    def accept(self, val):
        if self.peek()[1] == val:
            self.pos += 1; return True
        return False

    def p_cmp(self):
        v = self.p_concat()
        while self.peek()[1] in ('=', '<>', '<', '>', '<=', '>='):
            op = self.take()[1]; r = self.p_concat()
            v = self.cmp(op, v, r)
        return v
    def p_concat(self):
        v = self.p_add()
        while self.peek()[1] == '&':
            self.take(); r = self.p_add()
            if isinstance(v, Err): continue
            if isinstance(r, Err):
                v = r; continue
            v = self.tos(v) + self.tos(r)
        return v
    def p_add(self):
        v = self.p_mul()
        while self.peek()[1] in ('+', '-'):
            op = self.take()[1]; r = self.p_mul()
            v = self.arith(op, v, r)
        return v
    def p_mul(self):
        v = self.p_pow()
        while self.peek()[1] in ('*', '/'):
            op = self.take()[1]; r = self.p_pow()
            v = self.arith(op, v, r)
        return v
    def p_pow(self):
        v = self.p_unary()
        while self.peek()[1] == '^':
            self.take(); r = self.p_unary()
            v = self.arith('^', v, r)
        return v
    def p_unary(self):
        t = self.peek()
        if t[1] in ('+', '-'):
            self.take(); v = self.scalar(self.p_unary())
            if isinstance(v, Err): return v
            if t[1] == '+' and isinstance(v, str) and not isinstance(v, Err):
                return v
            n = self.tonum(v)
            if isinstance(n, Err): return n
            return -n if t[1] == '-' else n
        v = self.p_atom()
        while self.peek()[1] == '%':
            self.take()
            if not isinstance(v, Err): v = self.tonum(v) / 100
        return v

    def p_atom(self):
        kind, val = self.take()
        if kind == 'num':
            return float(val)
        if kind == 'str':
            return val[1:-1].replace('""', '"')
        if kind == 'err':
            return Err('#' + val.split('#', 1)[1])
        if kind == 'ext':
            # external workbook reference: [n]Sheet!A1 ; use cached value
            # consume rest
            raise _External()
        if val == '(':
            v = self.p_cmp(); self.accept(')')
            return v
        if kind == 'name':
            up = val.upper()
            if self.peek()[1] == '(':
                self.take()
                args = []
                if self.peek()[1] != ')':
                    args.append(self.p_arg())
                    while self.accept(','):
                        args.append(self.p_arg())
                self.accept(')')
                return self.call(up, args)
            if up == 'TRUE': return True
            if up == 'FALSE': return False
            raise ValueError('name ' + val)
        if kind == 'ref':
            ref = self.parse_ref(val)
            if self.peek()[1] == ':':
                self.take()
                k2, v2 = self.take()
                ref2 = self.parse_ref(v2, default_sheet=ref[0])
                return ('range', ref[0], ref[1], ref[2], ref2[1], ref2[2])
            return self.cell(*ref)
        raise ValueError('atom %r' % (val,))

    def p_arg(self):
        if self.peek()[1] in (',', ')'):
            return ('missing',)
        return self.p_cmp()

    def parse_ref(self, s, default_sheet=None):
        sheet = default_sheet or self.cur_sheet
        if '!' in s:
            sp, s = s.rsplit('!', 1)
            if sp.startswith('['):
                raise _External()
            sheet = self.sheet(sp)
        s = s.replace('$', '')
        m = re.match(r'([A-Za-z]{1,3})(\d+)$', s)
        return (sheet, CI(m.group(1).upper()), int(m.group(2)))

    # ---------- helpers
    @staticmethod
    def tos(v):
        if v is None: return ''
        if isinstance(v, bool): return 'TRUE' if v else 'FALSE'
        if isinstance(v, float):
            if v == int(v) and abs(v) < 1e15: return str(int(v))
            return repr(v)
        return str(v)
    @staticmethod
    def tonum(v):
        if v is None: return 0.0
        if isinstance(v, Err): return v
        if isinstance(v, bool): return 1.0 if v else 0.0
        if isinstance(v, (int, float)): return float(v)
        if isinstance(v, str):
            try: return float(v.replace(',', ''))
            except Exception: return Err('#VALUE!')
        return Err('#VALUE!')

    def arith(self, op, a, b):
        if isinstance(a, tuple) and a and a[0] == 'range': a = self.scalar(a)
        if isinstance(b, tuple) and b and b[0] == 'range': b = self.scalar(b)
        if isinstance(a, Err): return a
        if isinstance(b, Err): return b
        a = self.tonum(a); b = self.tonum(b)
        if isinstance(a, Err): return a
        if isinstance(b, Err): return b
        if op == '+': return a + b
        if op == '-': return a - b
        if op == '*': return a * b
        if op == '/':
            if b == 0: return Err('#DIV/0!')
            return a / b
        if op == '^':
            try: return a ** b
            except Exception: return Err('#NUM!')

    def cmp(self, op, a, b):
        if isinstance(a, Err): return a
        if isinstance(b, Err): return b
        if a is None: a = 0 if isinstance(b, (int, float)) else ''
        if b is None: b = 0 if isinstance(a, (int, float)) else ''
        if isinstance(a, str) and isinstance(b, str):
            a2, b2 = a.lower(), b.lower()
        elif isinstance(a, str) != isinstance(b, str):
            # number vs text: numbers < text in Excel; for equality never equal
            if op == '=': return False
            if op == '<>': return True
            a2, b2 = (0 if isinstance(a, str) else 1), (0 if isinstance(b, str) else 1)
        else:
            a2, b2 = float(a), float(b)
        return {'=': a2 == b2, '<>': a2 != b2, '<': a2 < b2, '>': a2 > b2, '<=': a2 <= b2, '>=': a2 >= b2}[op]

    def scalar(self, v):
        if isinstance(v, tuple) and v and v[0] == 'range':
            _, sh, c1, r1, c2, r2 = v
            return self.cell(sh, min(c1, c2), min(r1, r2))
        return v

    def cells_of(self, rng):
        _, sh, c1, r1, c2, r2 = rng
        c1, c2 = min(c1, c2), max(c1, c2); r1, r2 = min(r1, r2), max(r1, r2)
        out = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                out.append(self.cell(sh, c, r))
        return out

    def grid(self, rng):
        _, sh, c1, r1, c2, r2 = rng
        c1, c2 = min(c1, c2), max(c1, c2); r1, r2 = min(r1, r2), max(r1, r2)
        return [[self.cell(sh, c, r) for c in range(c1, c2 + 1)] for r in range(r1, r2 + 1)]

    def call(self, name, args):
        if name == 'IFERROR':
            try:
                v = self.scalar(args[0])
            except Exception:
                v = Err('#ERR')
            if isinstance(v, Err):
                return self.scalar(args[1]) if len(args) > 1 else None
            return v
        if name == 'IF':
            c = self.scalar(args[0])
            if isinstance(c, Err): return c
            if isinstance(c, str):
                c = c.upper() == 'TRUE'
            truth = bool(c) if c is not None else False
            if truth:
                return self.scalar(args[1]) if len(args) > 1 and args[1] != ('missing',) else 0
            return self.scalar(args[2]) if len(args) > 2 and args[2] != ('missing',) else False
        vals = args
        if name == 'SUM':
            tot = 0.0
            for a in vals:
                items = self.cells_of(a) if isinstance(a, tuple) and a and a[0] == 'range' else [a]
                for x in items:
                    if isinstance(x, Err): return x
                    if isinstance(x, (int, float)) and not isinstance(x, bool): tot += x
            return tot
        if name == 'SUMIF':
            rng = vals[0]; crit = self.scalar(vals[1])
            srng = vals[2] if len(vals) > 2 else rng
            rc = self.cells_of(rng); sc = self.cells_of(srng)
            tot = 0.0
            for x, y in zip(rc, sc):
                if self.match(x, crit):
                    if isinstance(y, Err): return y
                    if isinstance(y, (int, float)) and not isinstance(y, bool): tot += y
            return tot
        if name in ('HLOOKUP', 'VLOOKUP'):
            key = self.scalar(vals[0]); rng = vals[1]; idx = int(self.scalar(vals[2]))
            if isinstance(key, Err): return key
            g = self.grid(rng)
            if name == 'HLOOKUP':
                heads = g[0]
                for j, h in enumerate(heads):
                    if self.eq(h, key):
                        if idx - 1 >= len(g): return Err('#REF!')
                        return g[idx - 1][j]
                return Err('#N/A')
            else:
                for row in g:
                    if self.eq(row[0], key):
                        if idx - 1 >= len(row): return Err('#REF!')
                        return row[idx - 1]
                return Err('#N/A')
        if name == 'MID':
            s = self.tos(self.scalar(vals[0])); st = int(self.scalar(vals[1])); n = int(self.scalar(vals[2]))
            return s[st - 1: st - 1 + n]
        if name == 'ROUND':
            v = self.tonum(self.scalar(vals[0])); n = int(self.scalar(vals[1]))
            return round(v, n)
        if name == 'ABS':
            return abs(self.tonum(self.scalar(vals[0])))
        raise ValueError('func ' + name)

    @staticmethod
    def eq(a, b):
        if isinstance(a, str) and isinstance(b, str): return a.lower() == b.lower()
        if isinstance(a, (int, float)) and isinstance(b, (int, float)): return float(a) == float(b)
        if isinstance(a, (int, float)) and isinstance(b, str):
            try: return float(a) == float(b)
            except Exception: return False
        if isinstance(b, (int, float)) and isinstance(a, str):
            try: return float(a) == float(b)
            except Exception: return False
        if a is None and b in (0, ''): return True
        return a == b

    def match(self, x, crit):
        if isinstance(crit, str):
            m = re.match(r'^(<=|>=|<>|<|>|=)(.*)$', crit)
            if m:
                op, rest = m.groups()
                try: rest_v = float(rest)
                except Exception: rest_v = rest
                return bool(self.cmp(op, x, rest_v))
        return self.eq(x, crit)

class _External(Exception):
    pass
