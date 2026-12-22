from aai_coding.harness import _write_targets, last_request


def test_exhash_transfer():
    cmd = r"""file_exhash('tests/src.py', ('1|AA|', 't', 'dest.py:$'), ('1,2', 'p'))"""
    assert list(_write_targets(cmd)) == ['dest.py']
    assert list(_write_targets(cmd.replace("'t'", "'m'"))) == ['tests/src.py', 'dest.py']
    assert list(_write_targets(r"""file_exhash(('tests/src.py:1|AA|', 't', '$'))""")) == ['tests/src.py']
    assert not list(_write_targets(cmd[:-1]+', inplace=False)'))
    assert list(_write_targets(cmd[:-1]+', inplace=save)')) == ['dest.py']
    assert not list(_write_targets(r"""cell_exhash('n.ipynb', 'id', ('%', 'd'), inplace=False)"""))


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
