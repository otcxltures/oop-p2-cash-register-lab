#!/usr/bin/env python3
import io
import sys
import os

# Ensure the lib directory is importable as top-level package
proj_root = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(proj_root, 'lib'))

from cash_register import CashRegister

def run():
    cr = CashRegister()
    crd = CashRegister(20)

    assert cr.discount == 0
    assert crd.discount == 20

    cr.add_item('eggs', 0.98)
    assert abs(cr.total - 0.98) < 1e-9
    cr.total = 0

    cr.add_item('book', 5.00, 3)
    assert abs(cr.total - 15.0) < 1e-9
    cr.total = 0

    crd.add_item('macbook air', 1000)
    # capture output
    captured = io.StringIO()
    sys_stdout = sys.stdout
    sys.stdout = captured
    crd.apply_discount()
    sys.stdout = sys_stdout
    out = captured.getvalue()
    assert "After the discount, the total comes to $800." in out

    # void last transaction
    cr.add_item('apple', 0.99)
    cr.add_item('tomato', 1.76)
    cr.void_last_transaction()
    assert abs(cr.total - 0.99) < 1e-9

    print('Manual tests passed')

if __name__ == '__main__':
    run()
