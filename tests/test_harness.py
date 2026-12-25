from aai_coding.harness import _kernel_warnings, _kernel_ops, last_request


def test_exhash_transfer():
    def targets(code): return _kernel_ops(code)[2]
    cmd = r"""file_exhash('tests/src.py', ('1|AA|', 't', 'dest.py:$'), ('1,2', 'p'))"""
    assert targets(cmd) == ['dest.py']
    assert targets(cmd.replace("'t'", "'m'")) == ['tests/src.py', 'dest.py']
    assert targets(r"""file_exhash(('tests/src.py:1|AA|', 't', '$'))""") == ['tests/src.py']
    assert not targets(cmd[:-1]+', inplace=False)')
    assert targets(cmd[:-1]+', inplace=save)') == ['dest.py']
    assert not targets(r"""cell_exhash('n.ipynb', 'id', ('%', 'd'), inplace=False)""")


def test_kernel_warnings():
    quoted = r"""create_file('notes.md', "create_file('tests/demo.py', p.read_text())") # os.walk('.')"""
    assert not list(_kernel_warnings(quoted))
    assert list(_kernel_warnings('p.read_text()'))
    assert list(_kernel_warnings("create_file('tests/demo.py', '...')"))
    assert not list(_kernel_warnings("%%writefile notes.md\np.read_text()"))


def test_last_request(tmp_path):
    p = tmp_path/'turn.jsonl'
    p.write_text(r'''{"type":"assistant","message":{"content":[{"type":"text","text":"Which?"},{"type":"text","text":"Left or right?"}]}}
{"type":"assistant","message":{"content":[{"type":"tool_use"},{"type":"text","text":" "}]}}
{"type":"attachment","attachment":{"type":"queued_command","prompt":"Left"}}
{"type":"user","isMeta":true,"message":{"content":"notice"}}
{"type":"assistant","message":{"content":"Ok"}}
{"type":''')
    quote = last_request(p)
    assert '"Left"' in quote and 'Which? Left or right?' in quote and 'Ok' not in quote
