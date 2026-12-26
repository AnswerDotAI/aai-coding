from aai_coding.harness import (
    NO_SHELL_PYTHON, NO_STDERR_MERGE, NO_TRUNCATE, NO_UV_RUN, _kernel_ops, _kernel_warnings, bash_guard_msg, last_request)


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
    assert list(_kernel_warnings('%%exhash "my app/tests/example.py" % c'))
    assert list(_kernel_warnings('%%writefile -- tests/example.py'))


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


def test_bash_guard():
    for cmd in ("ck <<'PY'\npython -c 1\nuv run pytest\n2>&1 | head -5\nPY", "echo 'python -c 1'", "command -v python ws-sync",
        "echo hi >&2", "head -5 README.md", "cd foo && head -5 README.md | grep bar", "pytest -q | head -20",
        "pytest -q | head -n -5", "pytest -q | tail -n +5", "ls **/*.py(.) | head -n -5", "uv sync", "uvx ruff check", "pytest -q"):
        assert bash_guard_msg(cmd) is None, cmd
    for cmd in ("python -c '1'", "/venv/bin/python3.13 - <<'PY'\n1\nPY", "FOO=1 python -m pytest", "time python3 f.py",
        "echo $(python -c 1)", "python3 -c 1 | head -5"):
        assert bash_guard_msg(cmd) == NO_SHELL_PYTHON, cmd
    for cmd in ("uv run pytest", "uv --directory /tmp run python -c 1", "uv -q -C d run x"): assert bash_guard_msg(cmd) == NO_UV_RUN, cmd
    for cmd in ("pytest -q 2>&1", "pytest -q |& cat", "pytest -q |& head -5"): assert bash_guard_msg(cmd) == NO_STDERR_MERGE, cmd
    for cmd in ("pytest -q | head", "pytest -q | tail -n 10", "pytest -q | head -5 -", "pytest -q | head -n +5"): assert bash_guard_msg(cmd) == NO_TRUNCATE, cmd
