"""DC starting point for designs with transparent latches (opt-in: 'latch_twin: true' in the design YAML).

At rest the latches (dlxtp cells) are open, and an open latch is a buffer. ngspice finds the DC solution of the circuit with buffers in 20 to 30 s, but with
latches it often finds none (tested at ss -40 C 3.0 V, 2026-12-29). So the deck is solved once with buffers, and all node voltages go into the real deck as
.nodeset. A .nodeset is only the first guess: ngspice releases it and solves the real circuit, so it cannot change the result.
Code sweeps (.dc) use the separate netlist 'dc_netlist' from the YAML: the same analog circuit and truth table without the timing cells. Every solver
iteration moves the logic about one gate forward, so the long delay lines would cost 20 s per code. REAL_LATCH=1 sweeps the real circuit instead."""
import os, re, subprocess

LATCH = re.compile(r'(?im)^(x\S+ \S+) \S+( .* \S+__)dlxtp_\d+[ \t]*$')                # D GATE supplies Q dlxtp -> A supplies X buf


def netlist(text):
    """the netlist with every latch replaced by a buffer"""
    return LATCH.sub(r'\1\2buf_1', text)


def add_guess(d, path, timeout=1200):
    """path: the finished deck. Adds the guess to it; leaves it alone when the design has no 'latch_twin' or no solution is found."""
    if not d.cfg.get('latch_twin'):
        return False
    w = os.path.dirname(path); L = open(path).read().split('\n'); k = L.index('.control'); inc = '.include %s' % d.netlist
    assert inc in L, 'deck does not include %s' % d.netlist
    open(os.path.join(w, 'twin.spice'), 'w').write(netlist(open(d.netlist).read()))
    dc = next((x.split() for x in L if x.startswith('.dc Vcode')), None)
    if dc and d.cfg.get('dc_netlist') and not os.environ.get('REAL_LATCH'):
        L[L.index(inc)] = '.include %s' % d._abs(d.cfg['dc_netlist'])
        open(path, 'w').write('\n'.join(['* DC sweep with dc_netlist (no timing cells), see bench/dacbench/twin.py'] + L[1:]))
        return True
    P = ['.include twin.spice' if x == inc else 'Vcode code 0 %s' % dc[2] if dc and x.startswith('Vcode ') else x for x in L[:k]
         if not re.match(r'\.(dc|tran|noise|save|option (reltol|abstol|vntol))\b', x)]
    open(os.path.join(w, 'twin_deck.spice'), 'w').write('\n'.join(P + ['.control', 'op', 'wrnodev guess.ic', '.endc', '.end']) + '\n')
    ic = os.path.join(w, 'guess.ic')
    try:
        subprocess.run(['ngspice', '-b', 'twin_deck.spice'], cwd=w, capture_output=True, timeout=timeout)
        s = open(ic).read()
    except (OSError, subprocess.TimeoutExpired):
        return False
    open(ic, 'w').write(re.sub(r'(?m)^\.ic\b', '.nodeset', s))
    open(path, 'w').write('\n'.join(L[:k] + ['.include guess.ic'] + L[k:]))
    return True
