from fastcore.utils import *
if os.environ.get('CLAUDE_CODE_SESSION_ID'):
    os.environ.setdefault('EXHASH_JOURNAL', f"/tmp/exhash-journal/{os.environ['CLAUDE_CODE_SESSION_ID']}")
    os.environ.setdefault('EXHASH_AUTHOR', os.environ.get('JUPYGATE_AGENT', 'main'))
elif os.environ.get('JUPYGATE_LAUNCHER') == 'mcp':
    os.environ.setdefault('EXHASH_JOURNAL', '/tmp/exhash-journal/mcp')
    os.environ.setdefault('EXHASH_AUTHOR', os.environ.get('JUPYGATE_AGENT') or os.environ['JUPYGATE_KERNEL_ID'])
# chkstyle: off
from pyskills import list_pyskills, doc, xdir, info_md
from fastcore.editskill import *
from aidialog.dlgskill import *
from exhash.skill import *
from rgapi.skill import *
import pyskills.skill as pysk, fastcore.editskill as edsk
import aidialog.dlgskill as dsk, exhash.skill as exh, rgapi.skill as rgsk
try:
    from aai_coding import BOOT_CALLS
    import clikernel.skill as clik, aai_pyskills.coding_patterns as acp
    print('Kernel imports are loaded, including rg/fd/ls from rgapi. Run any of these not in full in context (parallel separate cells):\n' + '\n'.join(BOOT_CALLS))
except ModuleNotFoundError: print('No local aai-coding packages on this host.')
# chkstyle: on
